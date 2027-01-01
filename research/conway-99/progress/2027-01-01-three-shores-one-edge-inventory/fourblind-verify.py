"""All ranks; independently regenerate the positive four-hit blind test.
For an unfinished table or an unknown search outcome this verifier never reports PASS."""
from pathlib import Path
import argparse,tempfile,os,hashlib,sys,subprocess,json
from concurrent.futures import ThreadPoolExecutor
H=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1);p.add_argument('--edges',type=int,choices=[1],default=1);p.add_argument('--record',type=Path);opt=p.parse_args()
U=opt.upstream.resolve();e=opt.edges;assert opt.jobs>0
if opt.record:opt.record=opt.record.resolve();opt.record.mkdir(exist_ok=True,parents=True)
srcsha={1:'93fd4451fef648c7e4add6d619e32649291f7ef64953b9511ef3da3f442e310d',0:'c75ff8c14eb9d617db2de8011a270e3c6a602b823f7b0edc4f363d4717b28c67'}
sha=lambda x:hashlib.sha256(x).hexdigest()
def run(cmd,inp=None,fo=None):
 with open(inp or os.devnull,'rb') as f,open(fo or os.devnull,'wb') as g:return subprocess.run(list(map(str,cmd)),stdin=f,stdout=g,stderr=subprocess.PIPE,check=True).stderr
with tempfile.TemporaryDirectory() as td:
 os.chdir(td);run([sys.executable,'-IB',U/'orbits.py'])
 for b,s in [('general',U),('flexblindhist',H),('fouranchor',H)]:run(['g++','-O3','-std=c++17',s/(b+'.cpp'),'-o',b])
 run(['./general','0','330',str(e)],fo=f'g{e}.rows');sys.path.insert(0,str(U))
 from gframes import canon
 fs=canon(e);assert len(fs)==(5642 if e else 3270);Path(f'canon{e}.txt').write_text(''.join(' '.join(map(str,x))+'\n' for x in fs))
 code="import sys,runpy;sys.path.insert(0,sys.argv[1]);s=sys.argv.pop(2);sys.argv=[s,sys.argv[2]];runpy.run_path(s,run_name='__main__')"
 run([sys.executable,'-IB','-c',code,U,H/'fourblind-boards.py',str(e)],fo='tables');data=Path('tables').read_bytes();assert sha(data)==srcsha[e];rows=data.splitlines(True);assert len(rows)==(1929 if e else 6535)
 bank=[json.loads(l) for l in (H/f'reg{e}.jsonl').read_bytes().splitlines()]
 assert [r[0] for r in bank]==list(range(0,len(rows),4))
 def go(rec):
  i,di,ds,nodes,ncore,deep,opened,od,tail=rec
  d=Path(f'b{i}');d.mkdir()
  X=d/'src';K=d/'core';O=d/'open';raw=b''.join(rows[i:i+4]);assert sha(raw)==di;X.write_bytes(raw);S=run(['./flexblindhist','show'],X,K)
  assert sha(S)==ds;arr=[list(map(int,r.split())) for r in S.splitlines()];assert [x[:2] for x in arr]==[list(map(int,b.split(None,2)[:2])) for b in raw.splitlines()]
  assert sum(q[-2] for q in arr)==nodes and sum(q[-1] for q in arr)==ncore
  z=run(['./fouranchor','2500'],K,O).split();assert z.pop(0)==b'END';a=list(map(int,z));assert a[:3]==[ncore,opened,deep] and a[-2]+a[-1]==opened and sha(O.read_bytes())==od
  if opened:
   tailfile=d/'tail';z=run(['./fouranchor','65000'],O,tailfile).split();assert z[0]==b'END';v=list(map(int,z[1:]));assert v[:3]==[opened,0,tail] and v[-2:]==[0,0] and tailfile.stat().st_size==0;tailfile.unlink()
  else:assert O.stat().st_size==tail==0
  out=[i,len(arr),nodes,ncore,deep,opened,tail];print('shard',*out,flush=True)
  if opt.record:
   fn=opt.record/f'{e}-{i:05d}.json';t=fn.with_suffix('.tmp');t.write_text(json.dumps([rec,out])+'\n');t.replace(fn)
  X.unlink();K.unlink();O.unlink();d.rmdir();return out
 with ThreadPoolExecutor(opt.jobs) as ex:out=list(ex.map(go,bank))
 s=[sum(q) for q in zip(*out)][1:];assert s[0]==len(rows);print('END',e,s,'0 true extensions; 0 unresolved',flush=True)

