from core import *
from shadows import near,tchoice
import itertools, json, os, sys, numpy as np
from ctypes import CDLL,c_int,c_void_p,c_longlong
from itertools import permutations as per
PSET=list(perm(range(22,26)));masks=[1<<h|1<<i|1<<j for h in range(2)for i in range(2,6)for j in range(22,26)]
orders=[[16*h+4*i+r-22 for h,pp in enumerate(pair)for i,r in enumerate(pp)]for pair in product(PSET,repeat=2)]
def lift(nr,two):
 a=nr[:]+[0]*8;fm=(2,3,4,5)
 for k,pr in enumerate(two):
  for u,w in enumerate(pr):
   x=28+4*k+u
   for i in [k,fm[u],w]:edge(a,x,i)
 return a
def ff_inv(a):
 A=a.copy()%7;R=np.eye(len(A),dtype=int)
 for c in range(len(A)):
  idx=next(i for i in range(c,len(A))if A[i,c]);A[[c,idx]]=A[[idx,c]];R[[c,idx]]=R[[idx,c]]
  z=pow(int(A[c,c]),-1,7);A[c]=A[c]*z%7;R[c]=R[c]*z%7
  vals=A[:,c].copy();vals[c]=0;A=(A-vals[:,None]*A[c])%7;R=(R-vals[:,None]*R[c])%7
 return R
def mp(a,n):
 G=np.ones((37,37),dtype=np.int64)*7
 for i,row in enumerate(a):
  G[i,i]=196
  for j in pts(row):G[i,j]=-56
  G[i,-1]=G[-1,i]=63*((Pl>>i&1)-(n>>i&1))+14
 G[-1,-1]=190
 return G
def wit(G):
 vals,vec=np.linalg.eigh(G.astype(float))
 if vals[0]< -1e-7:
  for s in [4,16,64,256,1024,4096,16384,65536]:
   w=np.rint(vec[:,0]*s).astype(np.int64)
   if w@G@w<0:return w
 return None
def maps(nr,n):
 best=None;gs=[]
 for p in P:
  near=pts(nr[p]);zz=sorted(x for x in near if x not in H and not neg0>>x&1);omit=[i for i in near if (neg0>>i&1) and nr[i]&nr[p]&neg0]
  for h in per(H):
   for u in per(zz):
    for o in per(omit):
     z=h+u;v=z+tuple(pts(nr[i]&nr[p])[0]for i in z)+o
     assert len(v)==14 and len(set(v))==14
     key={p:30,**{i:j for j,i in enumerate(v)}}
     for i in range(28):
      if i not in key:
       a,b=sorted(key[w]for w in pts(nr[i]&nr[p]));key[i]=100+14*a+b
     sig=tuple(sorted((key[i],neg0>>i&1,n>>i&1,tuple(sorted(key[j]for j in pts(nr[i]))))for i in range(28)))
     if best is None or sig<best:best=sig;gs=[key]
     elif sig==best:gs.append(key)
 return best,gs
def exkey(oi,gs):
 return min(tuple(sorted(tuple(sorted(key[i]for i in pts(masks[o])))for o in orders[oi]))for key in gs)
def data(nr,n,d):
 refs=near(nr);ss=[tchoice(x,n,d)for x in refs]
 pool=[sorted(set(y for l in table for y in l))for table in ss]
 u=Ftc&~n; rows=[]
 allsets=[o for o in range(256)if (o&15).bit_count()<=2 and (o>>4).bit_count()<=2]
 for i,l in enumerate(pool[0]):
  for j,r in enumerate(pool[1]):
   m=l|r;nf=(m&u).bit_count()
   if any((nr[w]&m).bit_count()>2-(m>>w&1)for w in range(26)):continue
   if any((nr[w]&nr[v]).bit_count()>=2-(nr[w]>>v&1)for w,v in C(pts(m),2)):continue
   for o in allsets:
    if o.bit_count()==nf:rows.append((i,j,m,o))
 ss2=[[[p.index(y)for y in s]for s in subs]for p,subs in zip(pool,ss)]
 return ss2,pool,rows,np.asarray(rows)
def domains(rr,keep):
 reps={};ans={};hist=Counter()
 for idx,i in enumerate(keep):
  t,pm,n,d,k,*_=rr[i];nr=board(t,pm);can,gs=maps(nr,n)
  if can not in reps:reps[can]=i
  ddpos=sum(d[v]*(d[v]-1)//2 for w in V for v in w if not(n>>v&1))
  z=16-k;bbb=6*((z//6)*(z//6-1)//2)+z%6*(z//6)
  for o in range(576):
   a=lift(nr,[PSET[o//24],PSET[o%24]])
   zz=[1+(m&(Ftc&~n)).bit_count()for m in a[28:]]
   if ddpos+sum(z*(z-1)//2 for z in zz)+2*bbb+19>90:hist[k,'mom']+=1;continue
   G=mp(a,n);v=wit(G)
   if v is not None:
    assert int(v@G@v)<0
    hist[k,'gram']+=1;continue
   x=exkey(o,gs);key=(reps[can],x)
   if key not in ans:ans[key]=[i,o]
   hist[k,'remain']+=1
 print('36',dict(hist),'canonical',len(ans),'marked roots',len(reps),flush=True)
 assert len(ans)==2978 and len(reps)==34
 return list(ans.values())
