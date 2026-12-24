import numpy as np, itertools,time,sys
from collections import Counter
t0=time.time()
X=np.array([v for v in itertools.product(range(7),repeat=5)if next((i for i in v if i),0)in (1,2,3) and (sum(i*i for i in v[:4])+3*v[4]**2)%7==1],dtype=np.int16)
C=np.array([1,1,1,1,3],dtype=np.int16)
P=(X*C)@X.T%7
def bits(vals):return int.from_bytes(np.packbits(vals,bitorder='little').tobytes(),'little')
B={k:[bits(row)for row in (np.isin(P,k))]for k in [(2,5),(3,4),(2,3,4,5)]}
print('SIZE',len(X),flush=True)
from collections import Counter
goal=18; out=Counter(); step=0
Y=np.array([0,23,-3,-1,1,3,0],dtype=np.int64)[P]
top=Counter();best=Counter()
# NumPy proposes spectral witnesses only. All acceptances below use integer inequalities.
from fractions import Fraction as F
MS=32768;MS2=MS*MS
def upper(G,eig,V,k,rho):
 # G <= a/128 I + B+B+^t/(128 MS^2) + delta/(128 MS^2) I
 a=round(128*float(eig[-k]));D=128*eig-a
 B=np.rint(MS*V*np.sqrt(np.maximum(D,0))[None,:]).astype(np.int64)
 C=np.rint(MS*V*np.sqrt(np.maximum(-D,0))[None,:]).astype(np.int64)
 assert max(np.max(abs(B)),np.max(abs(C)))<10_000_000 and len(G)<=24
 R=(128*G-a*np.eye(len(G),dtype=np.int64))*MS2-(B@B.T-C@C.T)
 delta=int(np.abs(R).sum(axis=1).max());b2=int((B*B).sum())
 return F(k*(a*MS2+delta)+b2,128*MS2) < 2*rho*goal
def diag(G,eig,V):
 a,b=eig[-1],eig[-2];u=abs(V[:,-1]);ds=np.ceil(512*(b+(a-b)*u*sum(u)+.045)).astype(np.int64)
 assert 0<min(ds)<=max(ds)<1_000_000
 if sum(F(512,int(d))for d in ds)<=F(50,123):return False
 H=np.diag(ds)-512*G
 vals,Z=np.linalg.eigh(H);shift=float(vals[0])/2
 if shift<=0:return False
 C=np.rint(MS*Z*np.sqrt(np.maximum(vals-shift,0))).astype(np.int64);assert np.max(abs(C))<10_000_000
 R=H*MS2-C@C.T
 return min(2*np.diag(R)-np.abs(R).sum(axis=1))>=0
def leaf(ids):
 global step
 G=Y[np.ix_(ids,ids)];eig,V=np.linalg.eigh(G);n=len(G)
 if eig[-4:].sum()<2*3.76*goal and upper(G,eig,V,4,F(94,25)):k='four'
 elif eig[-1]<2*1.23*goal and upper(G,eig,V,1,F(123,100)):k='one'
 elif n==goal and diag(G,eig,V):k='diag'
 else:k='open'
 if k=='open'and out[k]<2:print('OPEN',n,ids,eig,flush=True)
 out[k]+=1;top[n]+=1;step+=1
def color(U,need):
 k=0
 while U:
  k+=1
  if k>=need:return True
  q=U
  while q:
   b=q&-q;U^=b;q^=b;q&=~rows[b.bit_length()-1]
 return False
def BK(so,U,X):
 need=goal-len(so)
 if U.bit_count()<need:return
 if not U:
  if not X:leaf(so)
  return
 if not color(U,need):return
 bestidx=max((j.bit_length()-1 for j in bitslist(U|X)),key=lambda j:(U&rows[j]).bit_count())
 P=U&~rows[bestidx]
 while P:
  b=P&-P;P^=b;j=b.bit_length()-1
  BK(so+[j],U&rows[j],X&rows[j]);U^=b;X|=b
def bitslist(a):
 while a:
  b=a&-a;yield b;a^=b
def enum(so,U):BK(so,U,0)
def canon_signed(t):
 return 1 if t in (2,3) else -1
rows=B[(2,3,4,5)];u=0;seen={};tot=0
for keys in [(2,5),(3,4)]:
 v=next(j for j in range(len(X))if P[u,j]in keys);sv=canon_signed(P[u,v])
 span={tuple((a*X[u]+b*sv*X[v])%7):(a,b)for a in range(7)for b in range(7)}
 ids=[k for k in range(len(X))if P[u,k]in (2,3,4,5)and P[v,k]in (2,3,4,5)]
 for k in ids:
  sk=canon_signed(P[u,k]);key=(P[u,v]*sv%7,P[u,k]*sk%7,P[v,k]*sk*sv%7,span.get(tuple(sk*X[k]%7),None))
  if key in seen:continue
  seen[key]=k;enum([u,v,k],rows[u]&rows[v]&rows[k]);print(key,step,time.time()-t0,flush=True)
print('ALL',step,dict(out),dict(top),dict(best));assert len(X)==1176 and len(seen)==17 and dict(top)=={18:51604,24:574} and step==52178 and out['open']==0
