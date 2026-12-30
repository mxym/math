from pathlib import Path
from tempfile import TemporaryDirectory
import base64,gzip,hashlib,json,runpy,subprocess,sys,os
P=Path(__file__).resolve().parent
def data(s):
 return json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob(s+'-*.b64')))))
def main(PH,D,W,T):
 b=W/'14-to16.tsv';assert hashlib.sha256(b.read_bytes()).hexdigest()=='4bf4e87a0e75e748d3ac31c21ac4592d43ac7fab9eb5e186c0481a3dfd66a0e7';ss=b.read_text().splitlines();assert len(ss)==len(set(ss))==1666
 fd=W/'left-16.json';assert hashlib.sha256(fd.read_bytes()).hexdigest()=='5cd40e03c83e07369acbb4ca945ffe1f42a8f985587f507defca822d0e901672';direct={q for q,m in json.loads(fd.read_text())}
 assert len(set(ss)&direct)==1
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',PH/'station.cpp','-o',T/'station'],check=True)
 R=subprocess.run([T/'station','16'],input=b.read_bytes(),capture_output=True,check=True);log=R.stderr.decode().splitlines();assert log[-1]=='low-rank 0 interval 287 preserved 1379'
 mm=dict(zip([l[5:]for l in log[:-1]],R.stdout.decode().splitlines(),strict=True));assert len(mm)==1379
 wt=data('basic');assert len(wt)==1666;check=runpy.run_path(str(PH/'verify.py'))['check'];z=[];left=[]
 for s,w in zip(ss,wt):
  if s not in mm:assert w=='interval'
  elif w is None:left.append(s)
  else:z.append(check(s,mm[s],w,16))
 assert len(z)==1364 and len(left)==15 and sum(a for a,k in z)==32199
 print('PASS 1666 -> 1379 -> 15, 1364 integer prices, terms 32199; min gap',min(k for a,k in z),flush=True)
 zz=data('last');assert set(zz)==set(left);orb=runpy.run_path(str(D/'orbit.py'));props=runpy.run_path(str(D/'projection.py'))['props'];base=runpy.run_path(str(D/'verify.py'))
 costs=[];modes=[]
 for s in left:
  w=zz[s];modes.append(w[0])
  if w[0]=='direct':
   assert s in direct;continue
  hi,lo=map(int,s.split());G=orb['loadgraph'](hi<<64|lo,mm[s],16,props);H,B,L,U,*_=G;A=base['groups'](H,B,L,U,w[1]);mc=base['components'](B,A)
  if w[0]=='all':costs.append(orb['check'](G,None,w[2],mc));continue
  assert w[0]=='cover';t=w[2];i,j=[u for u in range(16)if t>>u&1];assert H[i][j]<0
  covered=set()
  for k,src in w[3]:
   assert mc[k]not in covered;covered.add(mc[k]);costs.append(orb['check'](G,k,src,base['components'](B,A,k)))
  assert set(mc[k]for k,b in enumerate(B)if b&t==t)<=covered
 assert modes.count('direct')==1 and modes.count('all')==13 and modes.count('cover')==1 and len(costs)==40
 print('PASS terminal Schur: 13 unrooted and 27 rooted, terms',sum(x[0]for x in costs),'min gap',min(x[1]for x in costs),'; one identical direct diagram by cited direct theorem.')
 print('PASS J>=16 forces total original-native centered real dimension >=14.')
if __name__=='__main__':
 with TemporaryDirectory()as t:main(*[Path(z).resolve()for z in sys.argv[1:4]],Path(t))

