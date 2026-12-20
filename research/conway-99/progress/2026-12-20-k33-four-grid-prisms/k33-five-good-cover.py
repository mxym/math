"""Nonexistence of the five-good K3,3 contact cover, in SRG(99,14,1,2).
Python 3.10+, NumPy; no solver, randomization, time or node limit.
Run: OPENBLAS_NUM_THREADS=1 python3 k33-five-good-cover.py
Optionally pass start and stop to check a half-open interval of base representatives.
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

goods=[(0,0),(0,1),(0,2),(1,0),(1,1)];gi={g:6+i for i,g in enumerate(goods)}
ect=list((i,j) for i in range(5) for j in range(i) if goods[i][0]!=goods[j][0] and goods[i][1]!=goods[j][1]);assert len(ect)==4
def outer(t):
 a,b,c,d=t;U=((0,0,0),(0,a,b),(0,c,d))
 def ca():
  # apply restricted column swap and normalize gauge
  outs=[]
  for col in [(0,1,2),(1,0,2)]:
   new=tuple(mm[U[i][col[j]],ip[U[i][col[0]]]] for i,j in [(1,1),(1,2),(2,1),(2,2)])
   # row0 maps id to all so normalization as above
   for h in range(6):outs.append(tuple(mm[mm[h,x],ip[h]] for x in new))
  return min(outs)
 return ca()
fixbase=sorted({outer(t) for t in it.product(range(6),repeat=4) if core(t)[1].min()>=0})
def data(t):
 M=np.array(((0,0,0),(0,t[0],t[1]),(0,t[2],t[3])))
 base=np.zeros((33,33),dtype=np.uint8)
 def e(a,b):base[a,b]=base[b,a]=1
 for i in range(11):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i,j in it.product(range(3),repeat=2):
  for k,z in enumerate(P[M[i,j]]):
   e(3*i+k,9+3*j+z)
   if (i,j) in gi:
    g=3*gi[i,j]+k;e(3*i+k,g);e(9+3*j+z,g)
 Q=np.array(list(it.product(range(6),repeat=4)))
 W=np.broadcast_to(base,(len(Q),33,33)).copy()
 for j,(i,k) in enumerate(ect):
  v=np.asarray(P)[Q[:,j]]
  for a in range(3):
   # unknown edge i to k
   x=18+3*i+a;y=18+3*k+v[:,a]
   W[np.arange(len(Q)),x,y]=1;W[np.arange(len(Q)),y,x]=1
 K=12*np.eye(33,dtype=np.int8)+2-W.astype(np.int8)-(W@W).astype(np.int8)
 good=(K>=0).all(axis=(1,2))
 labels0=[p for p in it.combinations(range(18),2) if K[0,p[0],p[1]]>0]
 def groups(p):
  F={v//3 for v in p}
  return [gi[i,j] for i,j in goods if i not in F and j+3 not in F]
 groups0=[list(it.product(*(range(3*z,3*z+3) for z in groups(p)))) for p in labels0]
 return W,K,good,labels0,groups0

def columns(t):
 W,K,ok,lp,gr=data(t)
 words=[p+s for p,g in zip(lp,gr) for s in g]
 C=np.zeros((len(words),33),np.uint8)
 for i,w in enumerate(words):C[i,list(w)]=1
 pairs=[(i,i) for i in range(33)]+list(it.combinations(range(33),2))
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
def prepcols(ws,pairs):
 pid={p:i for i,p in enumerate(pairs)};L=[0]*len(pairs);dind=[];orig=[]
 for j,w in enumerate(ws):
  ss=[(i,i)for i in w]+list(it.combinations(w,2))
  rr=[pid[p] for p in ss]
  for _ in range(2 if len(w)==2 else 1):
   k=len(dind);dind.append(rr);orig.append(j)
   for i in rr:L[i]|=1<<k
 return L,dind,orig
def getbits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a^=b

def exact(L,di,og,allowed,r,cap):
 alive=sum(1<<k for k,j in enumerate(og) if allowed[j]
           and (k==0 or og[k-1]!=j or cap[j]>=2))
 nodes=0
 def rec(free,need):
  nonlocal nodes
  nodes+=1
  while True:
   force=ban=0;best=None;domain=None
   for i,h in enumerate(need):
    pool=free&L[i];z=pool.bit_count()
    if z<h or h<0:return False
    if h==0:ban|=pool
    elif z==h:force|=pool
    elif best is None or math.comb(z,h)<best:
     best=math.comb(z,h);domain=(pool,h)
   if force&ban:return False
   if force or ban:
    free&=~(force|ban)
    for j in getbits(force):
     for i in di[j]:need[i]-=1
    continue
   if domain is None:return True
   pool,h=domain
   for selected in it.combinations(getbits(pool),h):
    nxt=need.copy()
    for j in selected:
     for i in di[j]:nxt[i]-=1
    if rec(free&~pool,nxt):return True
   return False
 return rec(alive,list(map(int,r))),nodes
def check(t):
 K,ids,words,pairs,tar,can=columns(t);L,di,og=prepcols(words,pairs)
 yes=[];nodes=0
 for j in ids:
  cap=[int(K[j,w[0],w[1]]) if len(w)==2 else 1 for w in words]
  success,n=exact(L,di,og,can[j],tar[j],cap);nodes+=n
  if success:yes.append(int(j))
 return len(ids),yes,nodes
if __name__=='__main__':
 assert len(fixbase)==40
 bounds=list(map(int,sys.argv[1:])) or [0,len(fixbase)];lo,hi=bounds
 checked=nodes=feasible=0
 for k in range(lo,hi):
  n,ys,q=check(fixbase[k]);checked+=n;feasible+=len(ys);nodes+=q
  print(k,tuple(map(int,fixbase[k])),n,ys,q,flush=True)
 print('TOTAL',hi-lo,checked,feasible,nodes,flush=True)
