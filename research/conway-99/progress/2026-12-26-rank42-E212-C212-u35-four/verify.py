from importlib.util import spec_from_file_location as sp,module_from_spec as mod
from pathlib import Path
import sys
P=Path(sys.argv[1])
def load(n,p):
 s=sp(n,p);m=mod(s);s.loader.exec_module(m);return m
m=load('prior',P/'verify.py'); r=load('rad',Path(sys.argv[2])/'verify.py')
import inspect
z=inspect.getsource(r.orient).replace('32**','64**');exec(z,r.__dict__)
def make35():
 raw=list(r.uns(35,[1,0,0,0,0,34]));U=[];seen=set()
 for f in raw:
  li=[0]*24
  for v,c in f:li[r.PR.index(v)]=c
  t=tuple(li)
  if t in seen:continue
  orb={r.rotindex(t,j)for j in r.rot};seen.update(orb);U.append(min(orb))
 print('unor',len(raw),len(U),flush=True);bb=r.orient(U,m.db()['scalar']);print('boardcount',len(bb),flush=True);return bb

import base64,zlib,json,numpy as np
from collections import Counter

def phy35(board,M,kappa=114):
 E,b,K,d,ne=M;V=np.array([[0,0]]+[[a,c]for a,c,j in board]);N=[0]+[j for a,c,j in board];n=len(N);D=[0,8,2,10,4,12,6];ep=np.array([D[int(x@x)%7] for x in V]);C=[0,-6,2,10,4,12,6]
 assert len(ep)>1 and sum(ep*N)==212
 W=V@V.T;lb=-(ep[:,None]+ep)//2
 sig=lb+(W-lb)%7;tau=lb-4+(W-lb+4)%7
 Q=E[n:n+n-1]
 L=np.sum(sig[K,1:].T*Q,axis=0);elig=np.sum(((sig[K,1:]-tau[K,1:])//7).T*Q,axis=0)
 h=(K>0);assert np.all((L[h]+4*ep[K[h]])%7==0);p=np.maximum(0,(L+4*ep[K])//7);p[~h]=0
 td=h*d;L=L*h;tt=np.maximum((p+1)//2,td-7)*h
 valid=(~h)|((elig>=p)&(2*tt<=td))
 # global sigma-sum discount per exceptional triangle (aliased actual sign triple)
 mx=0
 for i in range(1,n):
  for j in range(i,n):
   for l in range(j,n):
    if any(N[a]<x for a,x in __import__('collections').Counter([i,j,l]).items()):continue
    v=V[i]+V[j]+V[l];price=sig[i,j]+sig[j,l]+sig[l,i]+(ep[i]+ep[j]+ep[l]-C[int(v@v)%7])//2
    mx=max(mx,price)
 E1=np.vstack([E,3*td-2*tt,mx*td-L,td,-td,valid.astype(int)])
 b1=np.asarray([*b,6*kappa,4*212+2*mx*kappa,2*kappa,-238,99])
 return E1,b1,K,d,ne

ext=inspect.getsource(m.data).replace("def data(board,aug=False,cond=None):","def augmented(board,aug=True,cond=None):\n meta={}").replace("    if (tx,ty,scale0) in cond:","    meta[tx,ty,scale0]=(ylo,zlo,tot,tuple(yvs),y*y)\n    if (tx,ty,scale0) in cond:").replace("return E,r,K,d,meq","return E,r,K,d,meq,{z:(ylo[masks],zlo[masks],tot,ls,ys[masks])for z,(ylo,zlo,tot,ls,ys)in meta.items()}");exec(ext,m.__dict__)
def replay(M,price):
 E,b,K,d,ne=M;w=[0]*len(b)
 for j,p in price:
  assert 0<=j<len(w) and not w[j];w[j]=p
 assert min(w[ne:],default=0)>=0
 cap=max(int(abs(E).max()),int(abs(b).max()))*max(map(abs,w))*len(w)
 if cap<2**62:w=np.array(w,np.int64);assert np.max(w@E)<=0 and w@b>0
 else:
  z=np.array(w,object);assert np.max(z@E)<=0 and z@b>0
def hullverify():
 raw=(Path(sys.argv[3])/'verify.py').read_text().split("if __name__=='__main__':")[0]
 out=[]
 for t in range(6):
  s=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in range({114+t},120):')
  assert s!=raw
  dd={};exec(s,dd)
  for e,M,c,r0 in dd['both'](35,7,t,64):
   if dd['walkcut'](35,7,e,t,M,c):
    assert 26*e-1470<=M<=16*e-260 and 1520<=M<=12*e+208
    out.append((e,t,M,c))
 assert len(out)==2134
def verifytree(B,T):
 *rr,mt=m.augmented(B);E,b,K,d,ne=phy35(B,rr)
 v=d*(K>0);w=v*v;E=np.vstack([E,w-13*v,8*v-w,6*v-w,w]);b=np.r_[b,-1470,260,-208,1520]
 seen=set()
 def walk(ids,cond):
  k=repr(cond);assert k in T and k not in seen;seen.add(k);obj=T[k]
  if obj==0:assert set(K[ids])!=set(K);return
  if isinstance(obj,list):
   mm=np.vstack([E[:ne,ids],*[mt[t][-1][ids]for t,y in cond],E[ne:,ids]])
   bs=np.r_[b[:ne],[y for t,y in cond],b[ne:]].astype(np.int64)
   replay((mm,bs,None,None,ne+len(cond)),obj);return
  t=tuple(obj['t']);assert t in mt and t not in dict(cond);y,z,tot,ls,_=mt[t]
  for a in ls:walk(ids[(y[ids]<=a)&(z[ids]<=tot-a)],cond+[(t,a)])
 walk(np.arange(len(K)),[]);assert seen==set(T)
def dec(z):return json.loads(zlib.decompress(base64.b64decode(z)))
def expand(a):
 out={}
 for z in a:
  for k,v in dec(z).items():
   k=int(k);assert k not in out;out[k]=v
 return out
def main():
 rec=json.loads((Path(__file__).resolve().parent/'prices.json').read_text())
 a,b=[expand(rec[key]) for key in ('first','second')];trees={int(k):dec(v)for k,v in rec['trees'].items()}
 assert not(set(a)&set(b) or set(trees)&(set(a)|set(b)))
 hullverify();bb=make35();assert len(bb)==2046
 stats=Counter();remain=[]
 for i,B in enumerate(bb):
  if i in a:
   M=m.data(B,False)
   if a[i]==0:assert len(M)==2 and M[0]=='empty'
   else:replay(M,a[i])
   stats['basic']+=1
  elif i in b:
   k,p=b[i];M=m.data(B,True)
   if k=='empty':assert len(M)==2 and M[0]=='empty'
   elif k=='aug':replay(M,p)
   else:assert k=='physical35';replay(phy35(B,M),p)
   stats[k]+=1
  elif i in trees:verifytree(B,trees[i]);stats['tree']+=1
  else:remain.append(i)
 assert stats==dict(basic=1858,empty=39,aug=20,physical35=123,tree=2)
 assert remain==[1748,1961,1970,2027]
 print('PASS 2046 -> 188 ->129 -> 6 -> 4; strict counts',stats,remain)
if __name__=='__main__':main()
