"""Actual HTTP round trips. Run while server.py is running."""
import json,time,uuid,urllib.request
from pathlib import Path

def post(base,path,body):
    data=json.dumps(body).encode()
    req=urllib.request.Request(base+'/api/'+path,data=data,headers={'Content-Type':'application/json'})
    start=time.perf_counter()
    with urllib.request.urlopen(req,timeout=30) as r:
        result=json.load(r);status=r.status
    return result,{'endpoint':'POST /api/'+path,'status':status,'request_bytes':len(data),'roundtrip_ms':round((time.perf_counter()-start)*1000,3)}

def run(base,out):
    session,event=post(base,'session',{});events=[event]
    for m in 'AB':
        body={'session_id':session['id'],'machine':m,'n':10000,'request_id':str(uuid.uuid4())}
        result,event=post(base,'draw',body);event.update(machine=m,draw_count=len(result['values']),server_ms=result['server_ms']);events.append(event)
        replay,re=post(base,'draw',body);assert replay['replayed'] and replay['values']==result['values'];re['identical_replay']=True;events.append(re)
    reveal,event=post(base,'reveal',{'session_id':session['id']});events.append(event)
    report={'transport':'HTTP over loopback TCP; no remote-device or WAN measurement','base_url':base,'events':events,'assignment':reveal['assignment']}
    Path(out).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--base',default='http://127.0.0.1:8000');p.add_argument('--out',default='results/network.json');a=p.parse_args();run(a.base,a.out)
