import sys,types,os,time
os.environ['OPENBLAS_NUM_THREADS']='1'
def add(name,code):
 m=types.ModuleType(name);sys.modules[name]=m;exec(code,m.__dict__);return m
import common as c,frames as f,rays as r
import numpy as np
R=list(c.labels)
def action(h):
 g=[2*h+(t%2) if t//2==6 else 12+(t%2)if t//2==h else t for t in range(14)]
 return [0]+[1+g[t]for t in range(14)]+[c.labels[tuple(sorted((g[i],g[j])))]for i,j in R]
def dH(h):
 return np.array([-2]+[2 if t//2==h else 0 for t in range(14)]+[-int(i//2==h or j//2==h)for i,j in R],dtype=np.int64)
def chart(state):
 C,G,dom,col=state;Q=np.array([[27*(i==j)+1-9*(G[i]>>j&1)for j in range(len(C))]for i in range(len(C))],dtype=np.int64);L,M=r.ei(Q);ls=L**2;cache=[]
 for e,ol in dom.items():
  inc=np.array(ol,dtype=np.uint64);qc=1-9*np.array([inc>>np.uint64(j)&np.uint64(1)for j in range(len(C))],dtype=np.int64).T
  be=28*ls-((qc@M)*qc).sum(axis=1);cache.append((e,qc,be))
 return C,L,M,cache
def rr(state,h,host):
 C,L,M,cache=host;assert abs(M).max()<100000000;ls=L**2;p,n,y,z,pr,v=[np.array(q,dtype=np.int64)for q in state[3]];w0=2*v-dH(6);ws=r.ws[:,action(h)].astype(np.int64)
 a=(ws@(pr+4*p)==0);ii= np.flatnonzero(a)
 va=(ws[ii]+dH(h))//2;vb=(dH(h)-ws[ii])//2
 for x in (v,dH(6)-v,y,z):
  for vx in (va,vb):
   dif=x[None,:]-vx;n2=(dif*dif).sum(axis=1);u=abs(dif).max(axis=1)
   ii0=(n2>=14)&~(((n2==18)|(n2==26))&(u<=1))
   a[ii[~ii0]]=0
 ii=np.flatnonzero(a);sc=ws[ii,:][:,C];a=sc@M;b=72*ls-63*(a*sc).sum(axis=1);assert abs(a).max(initial=0)<1000000000 and abs(b).max(initial=0)<1000000000;ok=b>=0
 for e,qc,be in cache:
  ind=np.flatnonzero(ok)
  if len(ind)==0:break
  g=ls*ws[ii[ind],e,None]-a[ind]@qc.T
  assert abs(g).max(initial=0)<300000000 and abs(be).max(initial=0)<2000000000
  ok[ind]&=((b[ind,None]*be[None,:]>=63*g**2)&(be[None,:]>=0)).any(axis=1)
 return list(map(int,ii[ok]))

import json,base64,zlib
lo,hi=map(int,sys.argv[1:3]);skip=set([3,4,5,6,7,8,9,10,11,18,19,20,21,22,23,24,25,26,27,28,29,39,40,42,43,44,54,55,56,57,58,59,69,70,72,73,74,105,106,107,114,115,116,188,189,190,191,231,232,233,234,235,236,237,238,239,240,241,242,273,274,275,282,283,284,289,309,310,311,312,313,314,318,319,320,333,334,335,345,346,347,348,349,350,354,355,356,358,359,360,361,362,381,382,383,385,386,387,388,389,390,391,392,396,397,398,408,409,410,414,415,416,423,424,425,432,433,434,438,439,440,441,442,443,447,448,449,453,454,455,462,463,464,480,481,482,483,484,485,488,498,499,500,510,511,512,522,523,524,597,598,599,612,613,614]);batch=[]
for i,(tid,di,q)in enumerate(c.diagrams()):
 if not lo<=i<hi or i in skip:continue
 st=c.seed(q);host=chart(st);batch.append([i,[rr(st,h,host)for h in range(6)]])
 if len(batch)>=6:
  print('PACK',base64.b85encode(zlib.compress(json.dumps(batch,separators=(',',':')).encode(),9)).decode(),flush=True);batch=[]
if batch:print('PACK',base64.b85encode(zlib.compress(json.dumps(batch,separators=(',',':')).encode(),9)).decode(),flush=True)
print('DONE',lo,hi,flush=True)
