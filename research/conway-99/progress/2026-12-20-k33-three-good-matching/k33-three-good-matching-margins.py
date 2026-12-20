"""Exact three-good matching chart replay. Python 3.10+ and NumPy.
Usage: python3 k33-three-good-matching-margins.py MASK [START STOP TABLE_CAP]
"""
import numpy as np, itertools as it, math, sys
P=list(it.permutations(range(3)));I=P[0]
def inv(p):return tuple(p.index(j) for j in range(3))
def mul(a,b):return tuple(a[b[i]] for i in range(3))
ip=[P.index(inv(a)) for a in P];mm=np.array([[P.index(mul(a,b)) for b in P] for a in P])
def core(t):
 W=np.zeros((18,18),int);U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 def e(i,j):W[i,j]=W[j,i]=1
 for i in range(6):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i in range(3):
  for j in range(3):
   for a in range(3):e(3*i+a,9+3*j+P[U[i][j]][a])
 K=12*np.eye(18,dtype=int)+2-W-W@W
 return W,K

MASK=int(sys.argv[1]);goods=[(i,j) for i,j in it.product(range(3),repeat=2) if MASK>>(3*i+j)&1]
gi={g:6+i for i,g in enumerate(goods)};sz=3*(6+len(goods))
ect=[(i,j) for i in range(len(goods)) for j in range(i) if goods[i][0]!=goods[j][0] and goods[i][1]!=goods[j][1]]
absE=[frozenset(set(range(3))-{i}) for i in range(3)]+[frozenset(set(range(3,6))-{3+i}) for i in range(3)]+[frozenset((i,3+j))for i,j in goods]
grids=[p for p in it.combinations(range(6,len(absE)),3) if len(set().union(*(absE[i] for i in p)))==6]
def outer(t):
 U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 outs=[]
 for trans in (False,True):
  V=tuple(tuple(ip[U[j][i]] for j in range(3)) for i in range(3)) if trans else U
  for r,c in it.product(P,repeat=2):
   ff={(c[j],r[i]) if trans else (r[i],c[j]) for i,j in goods}
   if ff!=set(goods):continue
   a=tuple(mm[mm[mm[ip[V[r[0]][c[j]]],V[r[i]][c[j]]],ip[V[r[i]][c[0]]]],V[r[0]][c[0]]] for i,j in ((1,1),(1,2),(2,1),(2,2)))
   outs.append(min(tuple(mm[mm[h,x],ip[h]] for x in a) for h in range(6)))
 return min(outs)
fixbase=sorted({outer(t) for t in it.product(range(6),repeat=4) if core(t)[1].min()>=0})
def data(t):
 M=np.array(((0,0,0),(0,t[0],t[1]),(0,t[2],t[3])))
 base=np.zeros((sz,sz),dtype=np.uint8)
 def e(a,b):base[a,b]=base[b,a]=1
 for i in range(sz//3):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i,j in it.product(range(3),repeat=2):
  for k,z in enumerate(P[M[i,j]]):
   e(3*i+k,9+3*j+z)
   if (i,j) in gi:
    g=3*gi[i,j]+k;e(3*i+k,g);e(9+3*j+z,g)
 Q=np.array(list(it.product(range(6),repeat=len(ect))))
 W=np.broadcast_to(base,(len(Q),sz,sz)).copy()
 for j,(i,k) in enumerate(ect):
  v=np.asarray(P)[Q[:,j]]
  for a in range(3):
   # unknown edge i to k
   x=18+3*i+a;y=18+3*k+v[:,a]
   W[np.arange(len(Q)),x,y]=1;W[np.arange(len(Q)),y,x]=1
 K=12*np.eye(sz,dtype=np.int8)+2-W.astype(np.int8)-(W@W).astype(np.int8)
 good=(K>=0).all(axis=(1,2))
 for fiber in grids:
  ix=[3*i+j for i in fiber for j in range(3)]
  V=W[:,ix][:,:,ix];good&=np.all((V@V+V)==(2+2*np.eye(9,dtype=np.uint8))[None,:,:],axis=(1,2))
 labels0=[p for p in it.combinations(range(18),2) if K[0,p[0],p[1]]>0]
 def groups(p):
  F={v//3 for v in p}
  return [gi[i,j] for i,j in goods if i not in F and j+3 not in F]
 groups0=[list(it.product(*(range(3*z,3*z+3) for z in groups(p)))) for p in labels0]
 return W,K,good,labels0,groups0

def columns(t):
 W,K,ok,lp,gr=data(t)
 words=[p+s for p,g in zip(lp,gr) for s in g]
 words=[w for w in words if all(sum(x//3 in l for x in w)==1 for l in grids)]
 C=np.zeros((len(words),sz),np.uint8)
 for i,w in enumerate(words):C[i,list(w)]=1
 pairs=[(i,i) for i in range(sz)]+list(it.combinations(range(sz),2))
 pid={p:i for i,p in enumerate(pairs)}
 target=K[:,[i for i,j in pairs],[j for i,j in pairs]]
 can=np.broadcast_to(ok[:,None],(len(W),len(words))).copy()
 for j,w in enumerate(words):
  idx=[pid[p] for p in it.combinations(w,2)]
  can[:,j]&=(target[:,idx]>0).all(axis=1)
 ids=np.where(ok)[0]
 for ix in range(0,len(ids),32):
  js=ids[ix:ix+32];can[js]&=(W[js]@C.T+C.T[None,:,:]<=2).all(axis=1)
 return K,ids,words,pairs,target,can

from functools import lru_cache
from collections import Counter
# A layer is fixed by the color-fiber i of the unique cap contact: the other two sites belong to rows j,k of the three disjoint good grids.
def groups(t):
 return sorted(goods)
def layer(W,K,h,limit=1):
 i,j=goods[h];X=[x for x in range(3)if x!=i];Y=[y for y in range(3)if y!=j]
 pair=[(r,c)for r,c in goods if r!=i];assert len(pair)==2
 (a,b),(d,e)=pair
 U=list(range(3*a,3*a+3))+list(range(3*(3+b),3*(3+b)+3));V=list(range(3*d,3*d+3))+list(range(3*(3+e),3*(3+e)+3));H=list(range(3*(6+h),3*(7+h)))
 lu=len(U);cols=[tuple(int(K[x,z])for z in H)for x in U];rhs=tuple(int(K[y,z])for y in V for z in H)
 from itertools import product
 # Enumerate each row's color-edge choices, with prescribed counts against V and cap H independently.
 opts=[];wmat=[]
 for ix,x in enumerate(U):
  ds=[int(K[x,y])for y in V];vv=[];wopts=[]
  for y,n in zip(V,ds):
   cs=[k for k,z in enumerate(H) if K[x,z] and K[y,z] and max((int(W[r,x])+int(W[r,y])+int(W[r,z])+int(r in (x,y,z)))for r in range(len(W)))<=2]
   wopts.append(list(it.combinations(cs,n)))
  for cc in product(*wopts):
   if tuple(sum(h in z for z in cc)for h in range(3))!=cols[ix]:continue
   dd=tuple(3*j+h for j,z in enumerate(cc)for h in z);vv.append(dd)
  if not vv:return 0
  opts.append(vv)
 ix=sorted(range(6),key=lambda r:len(opts[r]));opts=[opts[r]for r in ix]
 @lru_cache(None)
 def rec(row,rem):
  if row==len(opts):return int(not any(rem))
  total=0
  for o in opts[row]:
   if min((rem[j]for j in o),default=1)==0:continue
   nxt=list(rem)
   for j in o:nxt[j]-=1
   total+=rec(row+1,tuple(nxt))
   if total>=limit:return limit
  return total
 return rec(0,rhs)
def census(lo,hi,limit):
 st=Counter();examples=[]
 for k,t in enumerate(fixbase[lo:hi],lo):
  w,K,ok,pp,gg=data(t);ids=np.flatnonzero(ok);ct=Counter()
  for p in ids:
   r=[layer(w[p],K[p],h,limit)for h in range(3)];ct['internal']+=1;ct[sum(q>0 for q in r)]+=1
   if all(r):examples.append((k,int(p),r));ct['contacts']+=1;print('B',k,int(p),*r,int(np.prod(r,dtype=object)),flush=True)
  st+=ct;print(k,dict(ct),examples[-1:] if ct['contacts']else '',flush=True)
 print('end',len(fixbase),dict(st),examples[:12],flush=True)
if __name__=='__main__':census(*map(int,sys.argv[2:]))
