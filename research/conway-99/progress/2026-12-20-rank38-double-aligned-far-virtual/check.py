"""Replay all 224 virtual blocks; raises on missing, unvisited or successful branches.
Expected adjacent files: virtual.py, virtual-stars.js, virtual-data.json, virtual-receipt.json.
Requires Python 3 + numpy and Node.js, no solver, network, or randomness.
"""
import os,sys,json,subprocess,collections
from pathlib import Path
D=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
load=lambda x:json.loads((D/x).read_text())
data=load('virtual-data.json');logs=load('virtual-receipt.json')
catalogue={a+'#'+str(i)for a,(_,hs)in data['catalogue'] for i in range(len(hs))}
assert len(catalogue)==46 and len(data['done'])==14 and len(data['keep'])==32
assert not(set(data['keep'])&set(data['done'])) and set(data['keep'])|set(data['done'])==catalogue
cmd=lambda mode,*k:[sys.executable,str(D/'virtual.py'),mode,*k]
js=['node','--expose-gc',str(D/'virtual-stars.js')]
def direct(c,stdin=None):
 return subprocess.run(c,input=stdin,text=True,stdout=subprocess.PIPE,check=True,env=env).stdout.splitlines()
def piped(k):
 with subprocess.Popen(cmd('inputs',k),stdout=subprocess.PIPE,env=env)as p:
  o=subprocess.run(js,stdin=p.stdout,stdout=subprocess.PIPE,text=True,check=True,env=env).stdout.splitlines()
  assert p.wait()==0
  return o
def parse_high(ls):
 out={}
 for l in ls:
  t,n,h,g,d=l.split(maxsplit=4);assert t=='VSTAR'
  key=(n+'#'+h,int(g));x=json.loads(d);assert key not in out
  if x[0]=='openResidual':assert x[1] in (34,35,36);r=x[1]
  else:assert x[0]==37 and x[-1] is False;r=x[0]
  out[key]=r
 return out
def parse_mid(ls):
 out={}
 for l in ls:
  t,n,h,g,ray,nr,done,all_p,ct=l.split();k=n+'#'+h,int(g)
  assert t=='VPL' and done==all_p and ct.split('/')[-2:]==['0','0']
  if k not in out:out[k]=(int(nr),set())
  count,ids=out[k];i=int(ray);assert count==int(nr)and i not in ids;ids.add(i)
 assert all(ids==set(range(n))for n,ids in out.values())
 return out
def parse_ex(ls):
 out={}
 for l in ls:
  if not l.startswith('F34ST '):continue
  t,m,vec,x,n,rest=l.split(' ',5);assert rest.endswith('] 0')
  k=int(m),vec;assert k not in out;out[k]=(int(x),int(n),rest)
 assert collections.Counter(m for m,v in out)=={1:4,2:57}
 return out
def compare(a,b):
 from collections import Counter
 assert Counter(a)==Counter(b)
high=parse_high(logs['high']);mid=parse_mid(logs['middle']);ex=parse_ex(logs['split'])
assert set(high)=={(k,i)for k in data['keep']for i in range(7)}
assert collections.Counter(high.values())=={37:107,36:96,35:20,34:1}
assert set(mid)=={k for k,v in high.items() if v in (35,36)}
assert [k for k,v in high.items()if v==34]==[('35_51#7',2)]
assert sum(n for n,ids in mid.values())==366
if '--receipt-only' not in sys.argv:
 inp=''.join(json.dumps(x)+'\n' for x in data['controls'])
 out=direct(js,inp);assert len(out)==4 and all(l.split()[-1]=='0/0/0/1/0'for l in out)
 for k in data['keep']:
  hi=direct(cmd('high',k));compare(hi,[l for l in logs['high']if '#'.join(l.split()[1:3])==k])
  mi=piped(k);compare(mi,[l for l in logs['middle']if '#'.join(l.split()[1:3])==k])
  print('replayed',k,flush=True)
 res=direct(cmd('exceptional','35_51#7'));assert parse_ex(res)==ex
print('PASS: 32 rays, 224 common pairings; ranks 37/36/35/34 = 107/96/20/1; 366 sectors plus 4 lines and 57 planes.')
