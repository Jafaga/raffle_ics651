"""Single-process classroom HTTP server. Not a production raffle service."""
import json
import secrets
import sqlite3
import time
from pathlib import Path
from threading import Lock
from uuid import uuid4
from flask import Flask, jsonify, request, send_from_directory
from engine import generate

ROOT = Path(__file__).parent

def create_app(db_path=None):
    app = Flask(__name__, static_folder=None)
    app.config['MAX_CONTENT_LENGTH'] = 4096
    db = sqlite3.connect(str(db_path or ROOT / 'raffle.sqlite'), check_same_thread=False)
    db.executescript('''CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, assignment TEXT, revealed INTEGER DEFAULT 0);
    CREATE TABLE IF NOT EXISTS draws(request_id TEXT PRIMARY KEY, session_id TEXT, machine TEXT, n INTEGER, method TEXT, seed INTEGER, values_json TEXT, elapsed_ms REAL, created REAL);''')
    lock = Lock()

    @app.after_request
    def headers(response):
        response.headers['Cache-Control'] = 'no-store'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        return response

    @app.get('/')
    def home():
        return send_from_directory(ROOT, 'index.html')

    @app.get('/<name>')
    def static_file(name):
        if name not in {'app.js', 'style.css', 'random.js'}:
            return jsonify(error='Not found'), 404
        return send_from_directory(ROOT, name)

    @app.get('/api/health')
    def health():
        return jsonify(status='ok', quantum_source='Qiskit Aer software simulation; not physical QRNG')

    @app.post('/api/session')
    def session():
        sid = str(uuid4())
        assignment = dict(zip('AB', secrets.choice([['classical','quantum'], ['quantum','classical']])))
        with lock, db:
            db.execute('INSERT INTO sessions(id,assignment) VALUES(?,?)', (sid, json.dumps(assignment)))
        return jsonify(id=sid), 201

    @app.post('/api/draw')
    def draw():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error='JSON object required'), 400
        sid, machine, n, rid = (data.get(k) for k in ('session_id','machine','n','request_id'))
        if not isinstance(sid,str) or machine not in ('A','B') or type(n) is not int or not 1 <= n <= 100000 or not isinstance(rid,str) or not 1 <= len(rid) <= 80:
            return jsonify(error='Invalid draw request'), 400
        with lock:
            row = db.execute('SELECT assignment FROM sessions WHERE id=?', (sid,)).fetchone()
            if not row:
                return jsonify(error='Unknown session'), 404
            old = db.execute('SELECT session_id,machine,n,values_json,elapsed_ms FROM draws WHERE request_id=?', (rid,)).fetchone()
            if old:
                if old[:3] != (sid,machine,n):
                    return jsonify(error='Request ID conflict'), 409
                return jsonify(request_id=rid, values=json.loads(old[3]), server_ms=old[4], replayed=True)
            method = json.loads(row[0])[machine]
            seed = secrets.randbits(32)
            start = time.perf_counter()
            values = generate(method, n, seed)
            elapsed = (time.perf_counter()-start)*1000
            with db:
                db.execute('INSERT INTO draws VALUES(?,?,?,?,?,?,?,?,?)', (rid,sid,machine,n,method,seed,json.dumps(values),elapsed,time.time()))
        return jsonify(request_id=rid, values=values, server_ms=elapsed, replayed=False)

    @app.post('/api/reveal')
    def reveal():
        data = request.get_json(silent=True)
        if not isinstance(data,dict) or not isinstance(data.get('session_id'),str):
            return jsonify(error='Session ID required'), 400
        with lock, db:
            row = db.execute('SELECT assignment FROM sessions WHERE id=?',(data['session_id'],)).fetchone()
            if not row:
                return jsonify(error='Unknown session'),404
            db.execute('UPDATE sessions SET revealed=1 WHERE id=?',(data['session_id'],))
        return jsonify(assignment=json.loads(row[0]))
    return app

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--host',default='127.0.0.1')
    parser.add_argument('--port',type=int,default=8000)
    args=parser.parse_args()
    create_app().run(host=args.host,port=args.port,debug=False)
