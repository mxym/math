from pathlib import Path
from collections import Counter
from itertools import product,combinations,permutations
import hashlib,importlib.util,sys,json
here=Path(__file__).resolve().parent
k23=here.parent/'2026-12-31-fano-global-no-k23';k24=here.parent/'2026-12-31-fano-global-no-k24';arg=sys.argv[1:]
P=k23/'verify.py';assert hashlib.sha256(P.read_bytes()).hexdigest()=='5504a5bcda4e5449136bda0e57086eeed0fc500839091d78d6b5ee830cd3901d'
sys.argv=[str(P),str(k24)];t=importlib.util.spec_from_file_location('v',P);v=importlib.util.module_from_spec(t);t.loader.exec_module(v)
def domain(tag):
 j,k=map(int,tag);can={};n=b=0
 for o in v.traces(j,2):
  if abs(o[-1][0])!=k:continue
  n+=1;_,mm,C=v.graphs(o);b+=len(mm)
  if not mm:continue
  key,orient=v.maps(o)
  for m in mm:
   s=(key,v.code(m,orient));can.setdefault(s,(o,m))
 print('domain',tag,n,b,len(can),flush=True)
 if tag=='11':assert(n,b,len(can))==(120,1072,543)
 if tag=='12':assert(n,b,len(can))==(266,2146,596)
 if tag=='22':assert n==29 and len(can)==1192
 return list(can.values())
def field(o):
 aa,bb,w,d,j,_=o;f=v.div(j)[0];rr=v.base.rootcls;xx=[x for x in range(1,15)if x not in f]
 F=[int(x>7)for x in range(1,15)]+[2 if x in d else 3 for x in xx];H=[int(x>7)if x in f else 2 if x in w else 3 for x in range(1,15)]+[int(x>7)for x in xx]
 return [F,H]+[[rr(v.sq[a],x)for x in range(1,15)]+[rr(v.sq[b],x,1 if v.sq[a]&f else -1)for x in xx]for a,b in zip(aa,bb)]
def cert(rr,n):
 import numpy as np
 from scipy.optimize import linprog
 from scipy.sparse import csr_matrix,vstack,hstack
 s=(n+7)//8;r=len(rr);data=b''.join(a.to_bytes(s,'little')for a,k in rr)
 A=csr_matrix(np.unpackbits(np.frombuffer(data,np.uint8).reshape(r,s),axis=1,bitorder='little')[:,:n].astype('float64'))
 b=np.array([k for a,k in rr],dtype=np.int64)
 z=linprog(np.zeros(n),A_eq=A,b_eq=b,method='highs',options={'time_limit':10})
 if z.status!=2:return ['open',z.status]
 C=vstack([A.T,csr_matrix(-b)],format='csr');D=hstack([-C,C],format='csr')
 z=linprog(np.ones(2*r),A_ub=D,b_ub=np.r_[np.zeros(n),-1],method='highs',options={'time_limit':20})
 if z.status:return ['open-dual',z.status]
 y=z.x[:r]-z.x[r:]
 for sc in (1,2,5,10,50,100,500,2000,10000,100000,1000000,10000000):
  x=np.rint(y*sc).astype(np.int64);x[0]-=int((x@A).min());g=int(-x@b)
  if g>0:
   p=[g,[(int(k),int(x[k]))for k in np.flatnonzero(x)]]
   v.price(rr,n,p);return ['price',p]
 return ['round']
def check(tag,obj,m,mode,notes):
 C=field(obj);tab=list(v.cats(obj,C));assert tab;out=[];total=terms=0;gap=None
 for i,M in enumerate(tab):
  X=v.raw(m,C,obj[-2],M);n=len(X);rr=list(v.lines(m,C,X,M));e=v.elim(rr,None,n);total+=n
  if e is None:
   z=cert(rr,n)if mode=='make'else notes[i]
   if z[0]=='price':
    g,t=v.price(rr,n,z[1]);terms+=t;gap=g if gap is None else min(gap,g)
   else:assert mode=='make',('open',tag,obj,i,z)
  else:z=[e]
  out.append(z)
 return out,total,terms,gap
def run(mode,tag,lo=0,hi=10**10):
 f=here/f'ledger-{tag}.jsonl';c=Counter();costs=cols=0;gap=None
 cases=domain(tag)
 if mode=='cache':
  (here/f'cases-{tag}.jsonl').write_text(''.join(json.dumps([o,m],separators=(',',':'))+'\n'for o,m in cases));return
 old={i:s for i,s in map(json.loads,f.open())}if f.exists()else {}
 if mode=='verify':assert set(old)==set(range(len(cases)))
 for i,(o,m)in enumerate(cases):
  if i<lo or i>=hi or(mode=='make'and i in old):continue
  out,n,nn,g=check(tag,o,m,mode,old.get(i));cols+=n;costs+=nn;c.update(t[0]for t in out)
  if g is not None:gap=g if gap is None else min(gap,g)
  if mode=='make':
   with f.open('a')as ff:print(json.dumps([i,out],separators=(',',':')),file=ff)
  else:assert out==old[i]
  if i%100==0:print('tick',i,c,flush=True)
 print(mode,tag,c,cols,costs,gap,flush=True)
if __name__=='__main__':run(arg[0],arg[1],*map(int,arg[2:]))
