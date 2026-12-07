import json
import sqlite3
import numpy as np
import pytest
from qiskit.quantum_info import Statevector
from engine import circuit, generate
from server import create_app

def test_exact_probabilities():
    state=Statevector.from_instruction(circuit().remove_final_measurements(inplace=False))
    assert np.allclose(state.probabilities(),np.full(8,.125))

@pytest.mark.parametrize('method',['classical','quantum'])
def test_reproducible(method):
    a=generate(method,100,651)
    assert a==generate(method,100,651)
    assert len(a)==100 and set(a)==set(range(8))

@pytest.mark.parametrize('n',[True,0,-1,100001,1.5])
def test_invalid_count(n):
    with pytest.raises(ValueError): generate('quantum',n,1)

def test_api_persistence_and_replay(tmp_path):
    path=tmp_path/'test.sqlite'
    c=create_app(path).test_client()
    assert c.get('/api/health').status_code==200
    assert c.get('/server.py').status_code==404
    sid=c.post('/api/session').json['id']
    assert c.post('/api/draw',json={'session_id':sid,'machine':'A','n':True,'request_id':'x'}).status_code==400
    body=dict(session_id=sid,machine='A',n=20,request_id='test')
    r=c.post('/api/draw',json=body)
    assert r.status_code==200 and len(r.json['values'])==20
    assert 'method' not in r.json
    replay=c.post('/api/draw',json=body)
    assert replay.json['values']==r.json['values'] and replay.json['replayed']
    assert c.post('/api/draw',json={**body,'n':21}).status_code==409
    assignment=c.post('/api/reveal',json={'session_id':sid}).json['assignment']
    assert set(assignment.values())=={'classical','quantum'}
    restarted=create_app(path).test_client()
    assert restarted.post('/api/draw',json=body).json['values']==r.json['values']
    db=sqlite3.connect(path)
    method,seed,values=db.execute('SELECT method,seed,values_json FROM draws').fetchone()
    assert generate(method,20,seed)==json.loads(values)
    assert db.execute('SELECT count(*) FROM draws').fetchone()[0]==1

def test_invalid_requests(tmp_path):
    c=create_app(tmp_path/'db').test_client()
    for data in [None,[],{}, {'session_id':'missing','machine':'A','n':1,'request_id':'r'}]:
        assert c.post('/api/draw',json=data).status_code in (400,404)
    assert c.post('/api/reveal',json=[]).status_code==400
