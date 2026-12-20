from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from functools import lru_cache
import numpy as np,base64,zlib,json
PR=list(permutations(range(3)));P5=list(permutations(range(5)))
def rows4(ws,p):
 return tuple(sum(((ws[p[k]][h]>>j)&1)<<(2*k+h) for k in range(4) for h in range(2)) for j in range(4))
def rref4(a):
 w=list(a);k=0
 for b in range(8):
  z=next((h for h in range(k,4) if w[h]>>b&1),None)
  if z is None:continue
  w[k],w[z]=w[z],w[k]
  for i in range(4):
   if i!=k and w[i]>>b&1:w[i]^=w[k]
  k+=1
 return tuple(w)
@lru_cache(None)
def normwords(ws):
 best=300**5; out=[]
 for p in P5:
  rr=rref4(rows4(ws,p))
  k=sum(x<<(8*i) for i,x in enumerate(rr))
  if k>best:continue
  # The canonical column at each pivot is the unit vector. Read its physical name before the basis change.
  piv=[(x&-x).bit_length()-1 for x in rr]
  label=tuple(ws[p[a//2]][a%2] for a in piv)
  if k<best:best=k;out=[]
  out.append((p,label))
 return best,out
@lru_cache(None)
def nm(x,y):return sum(((s&t).bit_count()%2)<<(4*i+j) for i,s in enumerate(x) for j,t in enumerate(y))
def tt(m):return sum(((m>>(4*i+j))&1)<<(4*j+i) for i in range(4) for j in range(4))
def srowcode(ids,pi):
 return tuple(tuple((v%16,v//16,(v%16)^(v//16))[p] for p in pi) for v in ids)
def packcells(u,v,pmask):
 it=iter(pmask);out=[]
 ws=[(i%16,i//16,(i%16)^(i//16)) for i in u];ts=[(i%16,i//16,(i%16)^(i//16)) for i in v]
 for a,b in product(range(5),repeat=2):
  N=[[(h&t).bit_count()%2 for t in ts[b]] for h in ws[a]]
  ones=sum(map(sum,N))
  if not ones:
   p=PR[next(it)];N=[[2*int(p[s]==t) for t in range(3)] for s in range(3)]
  elif ones==4:
   h=next(h for h in range(3) if not any(N[h]));t=next(t for t in range(3) if not any(N[s][t] for s in range(3)))
   N[h][t]=2
  out.append(N)
 return np.array(out,dtype=np.int8).reshape(5,5,3,3).transpose(0,2,1,3).reshape(15,15)
def pairs4(data,needM=False,restrict=None):
 E=defaultdict(set);ct=0
 for tid,u,v,pms in data:
  n=packcells(u,v,pms) if needM else None
  seen=set()
  for pi in PR:
   tA,GA=normwords(srowcode(u,pi));tB,GB=normwords(srowcode(v,pi))
   if restrict is not None and not ((tA,tB) in restrict or (tB,tA) in restrict):continue
   for (p,la),(q,lb) in product(GA,GB):
    m=nm(la,lb)
    if not needM:
     E[tA,tB].add(m);E[tB,tA].add(tt(m));continue
    r=[3*k+h for k in p for h in pi];s=[3*k+h for k in q for h in pi]
    v0=n[np.ix_(r,s)]
    E[tA,tB,m].add(v0.tobytes());E[tB,tA,tt(m)].add(v0.T.tobytes())
 return E
@lru_cache(None)
def mapf(m,x):
 y=0
 for i in range(4):
  if x>>i&1:y^=(m>>(4*i))&15
 return y
@lru_cache(None)
def invcode(a):
 inv=[0]*16
 for x in range(16):inv[mapf(a,x)]=x
 return sum(inv[1<<i]<<(4*i) for i in range(4))
@lru_cache(None)
def compr(a,b):
 return sum(mapf(b,mapf(a,1<<j))<<(4*j) for j in range(4))
def tscore(a,b,c):
 k=compr(invcode(a),b)
 Ct=tt(c)
 v=compr(Ct,k)
 return v==tt(v)
def tri4(data):
 E=pairs4(data);nb=defaultdict(set)
 for a,b in E:nb[a].add(b)
 print('unoriented shape vertices and directed pairs',len(nb),len(E),'number binary couplings',sum(map(len,E.values())),flush=True)
 # Track the actual classes; repeated groups are allowed.
 tri=[]
 for a,b in E:
  if a>b:continue
  for c in nb[a]&nb[b]:
   if b>c:continue
   for m,n,l in product(E[a,b],E[a,c],E[b,c]):
    if tscore(m,n,l):tri.append((a,b,c,m,n,l))
 print('rank8 all rank4-edge triples',len(tri),'shape triples',len({t[:3] for t in tri}),flush=True)
 return tri
from math import gcd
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
Id=(1,2,4,8)
@lru_cache(None)
def shgroup(k):
 rr=[(k>>(8*i))&255 for i in range(4)]
 d=[coord_row(r) for r in rr];ws=[]
 for i in range(5):
  x=sum((v[i]&1)<<j for j,v in enumerate(d));y=sum((v[i]>>1)<<j for j,v in enumerate(d));ws.append((x,y,x^y))
 typ,l=normwords(tuple(ws));assert typ==k
 return sorted({z for p,z in l})
def coord_row(x):
 w=[(x>>(2*j))&3 for j in range(4)];return w+[w[0]^w[1]^w[2]^w[3]]
@lru_cache(None)
def leftact(m,a):return sum(mapf(m,v)<<(4*i) for i,v in enumerate(a))
@lru_cache(None)
def rightact(m,b):
 return sum(((mapf(m,1<<i)&v).bit_count()%2)<<(4*i+j) for i in range(4) for j,v in enumerate(b))
def gaugetri(data):
 E=pairs4(data);nb=defaultdict(set)
 for a,b in E:nb[a].add(b)
 main={};third={};after=0
 for (a,b),vals in E.items():
  if a>b:continue
  gs,hs=shgroup(a),shgroup(b);V=set(vals); rr=[]
  while V:
   m=min(V);rr.append(m)
   orb={rightact(leftact(m,g),h) for g,h in product(gs,hs)}
   assert orb<=vals;V-=orb
  main[a,b]=rr
  V=set(vals);qq=[]
  while V:
   m=min(V);qq.append(m);orb={rightact(m,h) for h in hs};assert orb<=vals;V-=orb
  third[a,b]=qq
 tri=[]
 for (a,b),M in main.items():
  for c in nb[a]&nb[b]:
   if b>c:continue
   for m,n,l in product(M,third[a,c],E[b,c]):
    after+=1
    if tscore(m,n,l):tri.append((a,b,c,m,n,l))
 print('gauge trials',after,'binary',len(tri),'shape triples',len({q[:3] for q in tri}),flush=True)
 return tri
R8=np.kron(np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),dtype=np.int64)]),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
G8=R8.T@R8;G24=np.kron(np.eye(3,dtype=np.int64),G8)
def trireal(x,y,z):
 H=np.block([[np.zeros((8,8),dtype=np.int64),x,y],[x.T,np.zeros((8,8),dtype=np.int64),z],[y.T,z.T,np.zeros((8,8),dtype=np.int64)]])
 for s,cap in [(1,6),(-1,8)]:
  A=cap*G24-s*H
  d,v=np.linalg.eigh(A)
  if d[0]<-1e-7:
   for n in (3,8,16,64,256,1024):
    w=np.rint(n*v[:,0]).astype(np.int64)
    if w@A@w<0:return False
   if inertia(A)[0]:return False
 return True
def qbinary(x,y,z):
 # Each n is the integer 15x15 physical hue matrix, already in common prism/hue coordinates.
 NN={}
 for (g,h),n in zip([(0,1),(0,2),(1,2)],(x,y,z)):
  ns=n.reshape(5,3,5,3).transpose(0,2,1,3).tolist()
  for i,j in product(range(5),repeat=2):
   A=5*g+i;B=5*h+j
   NN[A,B]=ns[i][j];NN[B,A]=list(map(list,zip(*ns[i][j])))
 # A physical target pair chooses its two source colors from the matrix. Pre-generate each orientation and contributions.
 seq={};aux={};nn=2
 for (c,a),N0 in NN.items():
  for h in range(3):
   d,e=sorted(s for s in range(3) for k in range(N0[h][s]))
   v=0
   if d!=e:v=nn;nn*=2
   seq[c,a,h]=(d,e,v)
 bas={}
 def eq(w):
  while w>1:
   p=w.bit_length()
   if p not in bas:bas[p]=w;return True
   w^=bas[p]
  return not w
 for c,h in product(range(15),range(3)):
  for j in range(3):
   if j==c//5:continue
   row=[int(h==s) for s in range(3)]
   for a in range(5*j,5*j+5):
    d,e,v=seq[c,a,h];row[d]^=1;row[d]^=v;row[e]^=v
   if not all(eq(r) for r in row):return False
 for a,b in combinations(range(15),2):
  t=[[int((a,b) in NN and NN[a,b][h][s]%2) for s in range(3)] for h in range(3)]
  for c in range(15):
   if c//5 in (a//5,b//5):continue
   for h in range(3):
    d,e,v=seq[c,a,h];f,g,w=seq[c,b,h]
    t[d][f]^=1;t[e][g]^=1
    if v and w:
     zz=v^w;t[d][f]^=zz;t[d][g]^=zz;t[e][f]^=zz;t[e][g]^=zz
  if not all(eq(r) for row in t for r in row):return False
 return True
def final4(data,allowed=None):
 tri=tri4(data) if allowed is None else allowed
 restrict={s for a,b,c,*_ in tri for s in [(a,b),(a,c),(b,c)]}
 counts=pairs4(data,needM=True,restrict=restrict)
 ctr=Counter();surv=[]
 def lift(v):return np.frombuffer(v,dtype=np.int8).reshape(15,15).astype(np.int64)
 @lru_cache(None)
 def con(v):return R8.T@lift(v)@R8
 for a,b,c,m,n,l in tri:
  for x,y,z in product(counts[a,b,m],counts[a,c,n],counts[b,c,l]):
   ctr['concrete']+=1
   if not trireal(con(x),con(y),con(z)):continue
   ctr['real range']+=1
   if not qbinary(lift(x),lift(y),lift(z)):continue
   ctr['physical parity']+=1;surv.append((a,b,c,m,n,l,x,y,z))
 print('full4',dict(ctr),flush=True)
 return surv
@lru_cache(None)
def oddpool(pack):
 n=np.frombuffer(pack,dtype=np.int8).reshape(15,15)
 H=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   row=[x for x in range(3) if n[3*a+x,3*b+t]%2]
   if row:hits.append((a,*row))
  if not hits:
   H.append([np.zeros(15,dtype=np.int8)]);continue
  vs=[]
  for s in product([-1,1],repeat=len(hits)-1):
   v=np.zeros(15,dtype=np.int8)
   for (a,x,y),e in zip(hits,(1,*s)):v[3*a+x]=e;v[3*a+y]=-e
   if not v.reshape(5,3).sum(axis=0).any():vs.append(v)
  H.append(vs)
 return H
def pathjoin(a,b,c,deep=True):
 # a=N_AB, b=N_AC, c=N_BC, via middle group B
 X=np.asarray(a,dtype=np.int16);Y=np.asarray(b,dtype=np.int16);Z=np.asarray(c,dtype=np.int16)
 target=(8-2*Y-X@Z).reshape(225)
 up=oddpool(np.asarray(a,dtype=np.int8).tobytes());vp=oddpool(np.asarray(c.T,dtype=np.int8).tobytes())
 domains=[]
 for uu,vv in zip(up,vp):
  if not uu or not vv:return False
  dd={}
  for u,v in product(uu,vv):
   p=np.outer(u,v).reshape(225);dd[p.tobytes()]=p;dd[(-p).tobytes()]=-p
  if len(dd)==1:target-=next(iter(dd.values()))
  else:domains.append(np.array(list(dd.values()),dtype=np.int16))
 def rec(ds,goal):
  if not ds:return not goal.any()
  lo=[v.min(axis=0) for v in ds]; hi=[v.max(axis=0) for v in ds]
  L=np.sum(lo,axis=0); H=np.sum(hi,axis=0)
  if (goal<L).any() or (goal>H).any():return False
  if not deep:return True
  remain=[]
  for id,v in enumerate(ds):
   L0=goal-H+hi[id]; H0=goal-L+lo[id]
   keep=((v>=L0)&(v<=H0)).all(axis=1)
   if not keep.any():return False
   remain.append(v[keep])
  ones=[i for i,d in enumerate(remain) if len(d)==1]
  if ones:
   ng=goal-sum((remain[i][0] for i in ones),np.zeros(225,dtype=np.int16))
   return rec([d for i,d in enumerate(remain) if i not in ones],ng)
  idx=min(range(len(remain)),key=lambda i:len(remain[i]));d=remain.pop(idx)
  return any(rec(remain,goal-rr) for rr in d)
 return rec(domains,target)
def pathprofiles(a,b,c,cap=None):
 # between a source group and a distant group, via the middle. Returns two endpoint Gram matrices in their own residual 8-bases, times four.
 X=np.asarray(a,dtype=np.int16);Y=np.asarray(b,dtype=np.int16);Z=np.asarray(c,dtype=np.int16)
 target=(8-2*Y-X@Z).reshape(225)
 up=oddpool(np.asarray(a,dtype=np.int8).tobytes());vp=oddpool(np.asarray(c.T,dtype=np.int8).tobytes())
 domains=[]
 for us,vs in zip(up,vp):
  dd={}
  for u,v,sgn in product(us,vs,(1,-1)):
   ru=(R8.T@u.astype(np.int64));rv=(R8.T@v.astype(np.int64))
   p=np.outer(u,v).reshape(225)*sgn
   ax=np.outer(ru,ru).astype(np.int16);ay=np.outer(rv,rv).astype(np.int16)
   dd[p.tobytes(),ax.tobytes(),ay.tobytes()]=(p,ax,ay)
  if not dd:return set()
  domains.append(list(dd.values()))
 zero=np.zeros((8,8),dtype=np.int16)
 def rec(ds,goal,ax,ay):
  if not ds:
   if not goal.any():yield(ax.tobytes(),ay.tobytes())
   return
  lo=[np.min([z[0] for z in v],axis=0) for v in ds];hi=[np.max([z[0] for z in v],axis=0) for v in ds]
  L=np.sum(lo,axis=0);H=np.sum(hi,axis=0)
  if (goal<L).any() or (goal>H).any():return
  remain=[]
  for idx,v in enumerate(ds):
   lower=goal-H+hi[idx];upper=goal-L+lo[idx];m=[r for r in v if ((r[0]>=lower)&(r[0]<=upper)).all()]
   if not m:return
   remain.append(m)
  singles=[i for i,w in enumerate(remain) if len(w)==1]
  if singles:
   gg=goal.copy();xx=ax.copy();yy=ay.copy()
   for i in singles:r=remain[i][0];gg-=r[0];xx+=r[1];yy+=r[2]
   yield from rec([d for i,d in enumerate(remain) if i not in singles],gg,xx,yy)
   return
  j=min(range(len(remain)),key=lambda j:len(remain[j]));d=remain.pop(j)
  for p,h1,h2 in d:yield from rec(remain,goal-p,ax+h1,ay+h2)
 out=set()
 for x in rec(domains,target,zero,zero):
  out.add(x)
  if cap and len(out)>=cap:return out
 return out
def triprof(x,y,z,cap=None):
 # B as middle yields (A,C); C yields (A,B); A yields (B,C)
 mB=pathprofiles(x,y,z,cap)
 mC=pathprofiles(y,x,z.T,cap)
 mA=pathprofiles(x.T,z,y,cap)
 def mt(n):
  n=n.T@R8;return n.T@n
 targets=[48*G8-mt(x)-mt(y),48*G8-mt(x.T)-mt(z),48*G8-mt(y.T)-mt(z.T)]
 print('star size',len(mA),len(mB),len(mC),[np.max(abs(v)) for v in targets],flush=True)
 def sub(t,b):return (t-np.frombuffer(b,dtype=np.int16).reshape(8,8)).astype(np.int16).tobytes()
 cg=defaultdict(set)
 for x1,x2 in mC:cg[x1].add(x2)
 ag=defaultdict(set)
 for x1,x2 in mA:ag[x1].add(x2)
 good=0
 for Av,Cv in mB:
  for Bv in cg[sub(targets[0],Av)]:
   if sub(targets[2],Cv) in ag[sub(targets[1],Bv)]:good+=1
 print('triple',good,flush=True);return good

if __name__=='__main__':
 import sys
 data=[]
 for name in sys.argv[1:]:
  with open(name) as q:data+=json.load(q)
 assert len(data)==1948
 T=gaugetri(data);seq=final4(data,T)
 for row in seq:
  a,b,c,m,n,l,x,y,z=row
  u,v,w=(np.frombuffer(s,dtype=np.int8).reshape(15,15).astype(int) for s in (x,y,z))
  print('concrete',a,b,c,m,n,l,'paths',pathjoin(u,v,w),pathjoin(u.T,w,v),pathjoin(v,u,w.T),flush=True)
