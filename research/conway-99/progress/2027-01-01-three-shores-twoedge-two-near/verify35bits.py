import base64,zlib,json,hashlib,subprocess,sys,tempfile,os
from pathlib import Path
import numpy as np
from itertools import combinations
HERE=Path(__file__).resolve().parent
def blob(name):
 count,n,sha=(HERE/f'{name}.manifest').read_text().split()
 v=b''.join(base64.b64decode((HERE/f'{name}-{i:02}.b64').read_bytes(),validate=False) for i in range(int(count)))
 assert len(v)==int(n) and hashlib.sha256(v).hexdigest()==sha;return json.loads(zlib.decompress(v))
def price(M,rec,base=0,tags=()):
 H,r,u=M;g,s,entries=rec;dy={s:base+i for i,s in enumerate(tags)};assert s>0
 y={}
 for k,z in entries:
  j=dy[k] if isinstance(k,str) else k
  assert 0<=j<len(r) and isinstance(z,int) and j not in y;y[j]=z
 assert all(int(z)>=0 for z in u)
 Y=np.array([y.get(j,0) for j in range(len(r))],dtype=np.int64);H=H.astype(np.int64)
 cap=(max(abs(int(v)) for v in H.data) if H.nnz else 0)*sum(abs(z) for z in y.values())
 mx=sum(int(x) for x in u)
 assert cap*max(1,mx)<2**61 and sum(abs(int(r[k])*z) for k,z in y.items())<2**61
 gap=int(Y@r-np.maximum(0,H.T@Y)@u);assert gap>=g>0,(gap,g);return gap
def basework(build=True):
 from gframes import graph,canon
 import m28,m35
 if build:
  subprocess.run([sys.executable,'-IB',str(HERE/'orbits.py')],check=True)
  for f,c in [('general.cpp','gen'),('left.cpp','left'),('right.cpp','right')]:
   subprocess.run(['g++','-O3','-std=c++17',str(HERE/f),'-o',c],check=True)
  with open('g2.rows','w') as a:rr=subprocess.run(['./gen','0','330','2'],stdout=a,stderr=subprocess.PIPE,text=True,check=True)
  assert rr.stderr.split()==['e=2','RANGE','0','330:','415800','19742','788193','15700','15606']
  fs=canon(2);Path('canon2.txt').write_text(''.join(' '.join(map(str,f))+'\n' for f in fs))
 else:fs=[tuple(map(int,l.split())) for l in Path('canon2.txt').read_text().splitlines()]
 assert len(fs)==2600
 x=blob('d28');R=[];count=0
 for i,f in enumerate(fs):
  H=graph(f);d=H[21:,21:].sum(axis=1);r=H[21:, [j for j in range(21) if 1<=j%7<=4]].sum(1); 
  if max(d)>1 or min(r[d==1])!=2:continue
  count+=1
  if str(i) in x:price(m28.get(f),x.pop(str(i)))
  else:R.append((i,*f))
 assert not x and count==517 and len(R)==35
 print('LOW TIPS',count,'strict first-stage',count-len(R),'survivors',len(R),flush=True)
 if build:
  with open('r2-35.list','w') as wr:subprocess.run(['./left','show'],input=''.join(' '.join(map(str,line))+'\n' for line in R),stdout=wr,text=True,check=True)
 x=blob('d35');k=0;direct=0;strict=0;sol=[]
 for i,j,H in m35.read():
  k+=1;w,ab=m35.get(H);t=f'{i}-{j}'
  if w is None:direct+=1;x.pop(t,None)
  elif t in x:
   b,ts=ab;price(w,x.pop(t),b,ts);strict+=1
  else:sol.append((i,j,H))
  if k%100==0:print('35 boards',k,direct,strict,flush=True)
 assert (direct,strict)==(245,354) and not x and k==600 and [(i,j) for i,j,H in sol]==[(1257,0)]
 print('35 survivors',len(sol),'direct',direct,'dual',strict,flush=True)
 return sol[0][2]

