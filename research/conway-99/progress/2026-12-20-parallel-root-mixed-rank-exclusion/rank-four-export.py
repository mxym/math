import os
from itertools import combinations,product,permutations,combinations_with_replacement
from collections import Counter
from functools import lru_cache
import numpy as np
def rr(n,r):
 for piv in combinations(range(n),r):
  free=[(i,j) for i,a in enumerate(piv) for j in range(a+1,n) if j not in piv]
  for u in range(1<<len(free)):
   rows=[1<<v for v in piv]
   for b,(i,j) in enumerate(free):
    if u>>b&1:rows[i]|=1<<j
   yield tuple(rows)
def crref(ww):
 ws=list(ww);k=0
 for i in range(8):
  h=next((h for h in range(k,len(ws)) if ws[h]>>i&1),None)
  if h is None:continue
  ws[k],ws[h]=ws[h],ws[k]
  for j in range(len(ws)):
   if j!=k and ws[j]>>i&1:ws[j]^=ws[k]
  k+=1
 return tuple(ws[:k])
def coord(f):
 x=[f>>(2*k)&3 for k in range(4)];x.append(x[0]^x[1]^x[2]^x[3]);return x
def fore(p):
 return [sum(coord(f)[p[k]]<<(2*k) for k in range(4)) for f in range(256)]
def gmats(r):
 p=[fore(c) for c in permutations(range(5))]
 universe=set(rr(8,r));res=[]
 while universe:
  t=min(universe) if False else universe.pop()
  orb={crref([s[x] for x in t]) for s in p}
  canon=min(orb);universe.difference_update(orb)
  words=[]
  o=[coord(y) for y in canon]
  for k in range(5):
   a=sum(((o[h][k]&1)>0)<<h for h in range(r));b=sum(((o[h][k]&2)>0)<<h for h in range(r))
   words.append((a,b,a^b))
  res.append((canon,tuple(words)))
 return sorted(res)
def ss(r):
 u=1<<r;return [(c%u,c//u,(c%u)^(c//u)) for c in range(u*u)]
def Nall(r):
 words=np.array(ss(r),dtype=np.int16);B=np.array([[(a&b).bit_count()%2 for b in range(1<<r)] for a in range(1<<r)],dtype=np.int8)
 D=B[words[:,None,:,None],words[None,:,None,:]]
 z=D.sum((2,3))==4;i=D.sum(3)==0;j=D.sum(2)==0
 D+=2*(z[:,:,None,None]&i[:,:,:,None]&j[:,:,None,:])
 return D
def allowed5(t,D,r):
 ids=[w[0]+(w[1]<<r) for w in t]
 fixed=D[:,ids].sum(axis=1)
 ww=np.array([[2 if i==j else 4 for j in range(3)] for i in range(3)])
 return list(np.where(((fixed<=ww)&(fixed%2==0)).all(axis=(1,2)))[0])
def report4():
 r=4;D=Nall(r);ts=gmats(r);lens=Counter(len(allowed5(t,D,r)) for c,t in ts)
 print('RREF',len(ts),'allowed size',sorted(lens.items()),flush=True)
 print('4-loop bound',sum(n*x*(x+1)*(x+2)*(x+3)//24 for x,n in lens.items()),flush=True)
def initial(ts,D,r,verbose=False):
 R=1<<r;ws=ss(r);W=(lambda i,j:2 if i==j else 4)
 masks=[sum(1<<c for c in range(1,R) if not ((c&x).bit_count()%2 or (c&y).bit_count()%2)) for x,y,_ in ws]
 H=sum(16<<(5*i) for i in range(45)); bias=sum((15-W((i%9)//3,i%3))<<(5*i) for i in range(45))
 pp=Counter()
 for ti,(canon,t) in enumerate(ts):
  fixed=[w[0]+(w[1]<<r) for w in t]; tab=D[:,fixed,:,:];aw=sorted(map(int,allowed5(t,D,r)))
  costs={u:sum(int(v)<<(5*i) for i,v in enumerate(tab[u].reshape(-1))) for u in aw}
  bins=[[] for _ in range(R*R)]
  for i,y in enumerate(aw):
   for x in aw[:i+1]:
    kk=costs[x]+costs[y]
    if (kk+bias)&H:continue
    bins[x^y].append((y,x,kk,masks[x]&masks[y]))
  for ai,a in enumerate(aw):
   for bi in range(ai,len(aw)):
    b=aw[bi];ab=costs[a]+costs[b];tm=masks[a]&masks[b]
    if (ab+bias)&H:continue
    for c in aw[bi:]:
     score=ab+costs[c]+bias
     if score&H:continue
     mask=tm&masks[c]
     for y,x,kk,hyp in bins[a^b^c]:
      if y>a:break
      if mask&hyp or (score+kk)&H:continue
      yield ti,tuple(sorted((y,x,a,b,c))),tuple(fixed)
  if verbose and (ti+1)%250==0:print('targets',ti+1,flush=True)
def count4():
 import time
 ts=gmats(4);D=Nall(4);q=Counter();d=0
 for it,(i,u,v) in enumerate(initial(ts,D,4,True)):
  q[i]+=1;d+=1
 print('rank4 initial',d,'surviving target types',len(q),'max',q.most_common(3),flush=True)
# Exact arithmetic: all products forming the small matrices below are bounded well inside int64.
# Determinants and congruence then use Python's unlimited integers.
from math import gcd
U=np.kron(np.eye(5,dtype=np.int64),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
def positive_definite(R):
 a=R.tolist();d=1
 while a:
  z=a[0][0]
  if z<=0:return False
  a=[[(z*a[i][j]-a[i][0]*a[0][j])//d for j in range(1,len(a))] for i in range(1,len(a))]
  d=z
 return True
def inertia(R):
 a=R.tolist();out=[0,0,0]
 while a:
  n=len(a)
  i=next((i for i in range(n) if a[i][i]),None)
  if i is None:
   pair=next(((i,j) for i in range(n) for j in range(i) if a[i][j]),None)
   if pair is None:out[1]+=n;break
   i,j=pair
   for k in range(n):a[i][k]+=a[j][k]
   for k in range(n):a[k][i]+=a[k][j]
  z=a[i][i];out[2 if z>0 else 0]+=1;ri=[k for k in range(n) if k!=i]
  a=[[abs(z)*a[k][l]-(1 if z>0 else -1)*a[k][i]*a[l][i] for l in ri] for k in ri]
  g=gcd(*(v for row in a for v in row))
  if g>1:a=[[v//g for v in row] for row in a]
 return tuple(out)
def pairaccept(N,k1,k2):
 gram=(N.T@U).T@(N.T@U)
 if not positive_definite(36*U.T@U-gram):return False
 lo,zero,hi=inertia(gram-4*U.T@U)
 return hi<=k1+k2 and lo<=min(k1,k2)
def dirleak(N):
 dirs=[set() for _ in range(5)]
 for a,b,t in product(range(5),range(5),range(3)):
  rows=tuple(s for s in range(3) if N[a,b,s,t]%2)
  if rows:dirs[a].add(rows)
 return sum(min(2,len(z)) for z in dirs)-min(2,len(set.union(*dirs)))
# An exact local test on one concrete 15-by-15 integer color-count matrix N.
# Rows/cols are in prism-major, global hue-minor order.
from itertools import product
from math import gcd
def spanbasis(columns):
 B={}
 for col in columns:
  v=list(map(int,col))
  for p,u in sorted(B.items()):
   if v[p]:
    left=u[p];right=v[p]
    v=[left*x-right*y for x,y in zip(v,u)]
    d=gcd(*v)
    if d>1:v=[x//d for x in v]
  p=next((p for p,x in enumerate(v) if x),None)
  if p is not None:
   d=gcd(*v);B[p]=[x//d for x in v]
 return list(B.values())
def leakcols(N):
 n=N.tolist() if hasattr(N,'tolist') else N
 cols=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   ss=[h for h in range(3) if n[3*a+h][3*b+t]%2]
   assert len(ss) in (0,2)
   if ss:hits.append((a,*ss))
  if not hits:continue
  for rest in product([1,-1],repeat=len(hits)-1):
   v=[0]*15
   for (a,x,y),z in zip(hits,[1,*rest]):v[3*a+x]=z;v[3*a+y]=-z
   if not any(sum(v[g::3]) for g in range(3)):cols.append(v)
 return spanbasis(cols)
def transpose(x):return list(map(list,zip(*x)))
def mult(x,v):return [sum(a*b for a,b in zip(row,v)) for row in x]
def protected_test(N):
 n=N.tolist() if hasattr(N,'tolist') else N;m=transpose(n)
 complement=[[int(i//3==j) for i in range(15)] for j in range(5)]+[[int(i%3==j) for i in range(15)] for j in range(3)]
 A=spanbasis(complement+leakcols(n));B=spanbasis(complement+leakcols(m))
 while True:
  C=spanbasis(A+[mult(n,z) for z in B]);D=spanbasis(B+[mult(m,z) for z in A])
  if (len(C),len(D))==(len(A),len(B)):break
  A,B=C,D
 I=[[int(i==j) for i in range(15)] for j in range(15)]
 for O,x,y in [(A,n,m),(B,m,n)]:
  pow2=[[a-4*b for a,b in zip(mult(x,mult(y,col)),col)] for col in I]
  if len(spanbasis(O+pow2))>len(O):return False,(15-len(A),15-len(B))
 return True,(15-len(A),15-len(B))
permwords=[sum(1<<(3*(3*h+p[h])) for h in range(3)) for p in permutations(range(3))]
permrows=[tuple(2 if j==p[i] else 0 for i,j in product(range(3),repeat=2)) for p in permutations(range(3))]
@lru_cache(None)
def permitted(cap):
 acc=0
 for j,x in enumerate(permwords):
  if all((m:=(cap>>(3*k))&7)>0 for k in range(9) if x>>(3*k)&1):acc|=1<<j
 return acc
@lru_cache(None)
def permopts(m):return tuple(j for j in range(6) if m>>j&1)
def gfills(u,v,D,callback,retall=False):
 W=[2 if a==b else 4 for a,b in product(range(3),repeat=2)]
 N=D[np.array(u)[:,None],np.array(v)[None,:],:,:]
 unknown=[(i,j) for i,j in product(range(5),repeat=2) if not N[i,j].any()]
 if unknown:
  w=np.array(W).reshape(3,3)
  R=(w-N.sum(axis=1))//2;C=(w-N.sum(axis=0))//2
  assert R.min()>=0 and C.min()>=0
  rr=[sum(int(t)<<(3*i) for i,t in enumerate(x.flatten())) for x in R]
  cc=[sum(int(t)<<(3*i) for i,t in enumerate(x.flatten())) for x in C]
 def rec(unk):
  if not unk:
   return callback(N)
  h=None;m=127
  for x in unk:
   i,j=x;vv=permitted(rr[i])&permitted(cc[j])
   if not vv:return False
   if vv.bit_count()<m.bit_count():h=x;m=vv
  i,j=h;ll=tuple(z for z in unk if z!=h)
  for p in permopts(m):
   N[i,j]=np.reshape(permrows[p],(3,3));rr[i]-=permwords[p];cc[j]-=permwords[p]
   got=rec(ll)
   rr[i]+=permwords[p];cc[j]+=permwords[p]
   if got and not retall:return True
  return False
 return rec(unknown)
def eval4(start=0,stop=2202):
 import time
 ts=gmats(4);D=Nall(4);rows=[];tot=Counter();stamp=time.time()
 for tid,u,v in initial(ts[start:stop],D,4,True):
  realid=tid+start;tot[0]+=1
  stats=[False,False,False]
  def visit(N):
   if not stats[0]:stats[0]=True;tot[1]+=1
   M=N.transpose(0,2,1,3).reshape(15,15).astype(np.int64)
   dd=M.T@U; g=dd.T@dd;tot[3]+=1
   if not positive_definite(36*U.T@U-g):return False
   if not stats[1]:stats[1]=True;tot[2]+=1
   lo,zero,hi=inertia(g-4*U.T@U)
   # Reconstruct the parity cells rather than depending on current fill of zero entries.
   k1=dirleak(N);k2=dirleak(N.transpose(1,0,3,2))
   if hi>k1+k2 or lo>min(k1,k2):return False
   if not stats[2]:stats[2]=True;tot[4]+=1
   ok,d=protected_test(M)
   if ok:
    tot[5]+=1;rows.append((realid,u,v,tuple(tuple(int(x) for x in row) for row in M)))
    print('live',realid,u,v,'protected dimensions',d,flush=True)
    return True
   return False
  gfills(u,v,D,visit)
 print('r4[',start,stop,']',dict(tot),'survivors',len(rows),'secs',time.time()-stamp,flush=True)
 return rows
def tdual(r):
 R=1<<r; pp=[]
 W=ss(r)
 for pi in permutations(range(3)):
  rw=[]
  for f in range(256):
   o=coord(f);q=[]
   for x in o:
    a=x&1;b=x>>1;v=[a,b,a^b];q.append(v[pi[0]]+2*v[pi[1]])
   rw.append(q)
  for p in permutations(range(5)):
   pp.append((pi,tuple(sum(rw[f][p[k]]<<(2*k) for k in range(4)) for f in range(256))))
 universe=set(rr(8,r));res=[]
 while universe:
  g=universe.pop();orb={crref([s[x] for x in g]) for pi,s in pp};canon=min(orb)
  universe.difference_update(orb)
  pos={0:0}
  for h,y in enumerate(canon):
   pos.update({z^y:n^(1<<h) for z,n in list(pos.items())})
  words=[];o=[coord(y) for y in canon]
  for k in range(5):
   a=sum(((o[h][k]&1)>0)<<h for h in range(r));b=sum(((o[h][k]&2)>0)<<h for h in range(r));words.append((a,b,a^b))
  maps=set()
  for pi,s in pp:
   if not all(s[y] in pos for y in canon):continue
   cc=[pos[s[y]] for y in canon];inv=[0]
   for T in cc:inv.extend([x^T for x in inv])
   trans=tuple(inv[w[pi[0]]]+R*inv[w[pi[1]]] for w in W)
   if trans!=tuple(range(R*R)):maps.add(trans)
  res.append((canon,tuple(words),list(maps),len(orb)))
 return sorted(res,key=lambda v:v[0])
def dualcount(r):
 M=tdual(r);print('physical color target types',len(M),'full target check',sum(m[3] for m in M),'stabilizer',Counter(len(m[2])+1 for m in M),flush=True)
 D=Nall(r);q=Counter();new=Counter()
 for tid,u,v in initial([(m[0],m[1]) for m in M],D,r,True):
  q[tid]+=1
  if any(tuple(sorted(s[x] for x in u))<u for s in M[tid][2]):continue
  new[tid]+=1
 print('canonical candidate',sum(new.values()),'max',new.most_common(2),'raw',sum(q.values()),flush=True)
Rcontrast=np.kron(np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),dtype=np.int64)]),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
Mt=Rcontrast.T@Rcontrast
def allcols(n):
 col=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   xs=[h for h in range(3) if n[3*a+h,3*b+t]%2]
   if xs:hits.append((a,*xs))
  if not hits:continue
  ss=[]
  for tt in product([1,-1],repeat=len(hits)-1):
   v=np.zeros(15,dtype=np.int64)
   for (a,x,y),s in zip(hits,(1,*tt)):v[3*a+x]=s;v[3*a+y]=-s
   if not np.any(v.reshape(5,3).sum(0)):ss.append(Rcontrast.T@v)
  if not ss:return None
  col.append(np.array(ss,dtype=np.int64))
 return col
def envelope(n,itertrack=False):
 A=allcols(n);B=allcols(n.T)
 if A is None or B is None:return False,'column',None
 ex=lambda A:sum((v.T@v for v in A),np.zeros((8,8),dtype=np.int64))
 av=ex(A);bv=ex(B)
 xs=(n.T@Rcontrast).T@(n.T@Rcontrast)
 ys=(n@Rcontrast).T@(n@Rcontrast)
 k=2*Rcontrast.T@n@Rcontrast
 for lo,hi,sgn in [(1,3,1),(-4,-2,1),(-1,1,1),(-2,-1,1),(-4,3,-1)]:
  off=-(lo+hi)*k
  Q=sgn*np.block([[xs+4*lo*hi*Mt,off],[off.T,ys+4*lo*hi*Mt]])
  en=np.zeros_like(Q)
  if sgn==1:
   en[:8,:8]=av;en[8:,8:]=bv
  else:
   # Sum of a single forced column on the lower side, ignoring other terms.
   en[:8,:8]=-sum((v.T@v for v in A if len(v)==1),np.zeros((8,8),dtype=np.int64))
   en[8:,8:]=-sum((v.T@v for v in B if len(v)==1),np.zeros((8,8),dtype=np.int64))
  h=Q+en
  if os.environ.get('RANK4_EXACT')=='1':
   if inertia(h)[0]>0:return False,(lo,hi),()
   continue
  vals,vec=np.linalg.eigh(h)
  if vals[0]<-1e-7:
   for d in [1,2,3,5,8,16,32,64,128,256,1024]:
    w=np.rint(d*vec[:,0]).astype(np.int64)
    if w@h@w<0:
     return False,(lo,hi),tuple(map(int,w))
   if inertia(h)[0]>0:return False,(lo,hi),()
 return True,'no violation',None
def sample(nmax):
 ts=gmats(4); D=Nall(4); stats=Counter();i=0
 for tid,u,v in initial(ts[:1],D,4):
  def visit(N):
   n=N.transpose(0,2,1,3).reshape(15,15).astype(np.int64)
   if not positive_definite(36*U.T@U-(n.T@U).T@(n.T@U)):return False
   a,reason,wit=envelope(n);stats[str(reason)]+=1
   return True
  if gfills(u,v,D,visit):
   i+=1
   if i>=nmax:break
 print('envelope',stats,flush=True)
def export4(start=0,stop=462):
 import base64,zlib,json,sys
 cs=tdual(4);ts=[(m[0],m[1]) for m in cs];D=Nall(4);result=[];tally=Counter()
 for ix,u,v in initial(ts[start:stop],D,4):
  k=ix+start
  if any(tuple(sorted(p[t] for t in u))<u for p in cs[k][2]):continue
  tally['input']+=1;pair=False
  def cb(N):
   nonlocal pair
   tally['fill']+=1;n=N.transpose(0,2,1,3).reshape(15,15).astype(np.int64)
   g=(n.T@U).T@(n.T@U)
   if not positive_definite(36*U.T@U-g):return False
   lo,zero,hi=inertia(g-4*U.T@U);k1=dirleak(N);k2=dirleak(N.transpose(1,0,3,2))
   if hi>k1+k2 or lo>min(k1,k2):return False
   tally['strict']+=1
   ok,why,wit=envelope(n)
   if not ok:return False
   ok,dim=protected_test(n)
   if not ok:return False
   tally['emitted']+=1
   # Canonical byte block. All rows/cols are prisms in the indicated source/target order.
   # Save only permutations for parity-zero cells; the others are fixed by u,v.
   dst=[]
   for a,b in product(range(5),repeat=2):
    if not np.any(N[a,b]%2):
     p=tuple(int(c) for c in N[a,b].argmax(axis=1));dst.append(tuple(permutations(range(3))).index(p))
   result.append([k,u,v,dst])
   pair=True;return False
  gfills(u,v,D,cb,True)
  if pair:tally['input emitted']+=1
 raw=json.dumps(result,separators=(',',':')).encode()
 print('CENSUS',dict(tally),len(raw),flush=True)
 print('DATA',base64.b64encode(zlib.compress(raw,9)).decode(),flush=True)

if __name__=='__main__':
 import sys
 export4(*map(int,sys.argv[1:]))
