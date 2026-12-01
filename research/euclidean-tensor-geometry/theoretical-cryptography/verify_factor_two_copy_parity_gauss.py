def mk(g):return sum(1<<i for i in g)
def ids(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def sub(m):
 u=m
 while True:
  yield u
  if not u:return
  u=(u-1)&m
def pa(x):return x.bit_count()&1

def echelon(eq):
 b={}
 for a,r in eq:
  while a:
   j=a.bit_length()-1
   q=b.get(j)
   if q is None:b[j]=(a,r);break
   a^=q[0];r^=q[1]
  else:
   if r:return None
 return b

def gauss_free(v,lin,quad):
 adj=[0]*v;L=0;s=0
 def linadd(a,c):
  nonlocal L,s
  L^=a;s^=c
 def mul(a,c,b,d):
  nonlocal L,s
  s^=c&d;L^=(a&b)^(b if c else 0)^(a if d else 0)
  for i in ids(a):
   u=b&~(1<<i);adj[i]^=u
   for j in ids(u):adj[j]^=1<<i
 for z,c in lin:linadd(z,c)
 for (z,c),(w,d) in quad:mul(z,c,w,d)
 fac=0
 while L or any(adj):
  i=next((i for i,b in enumerate(adj) if b),None)
  if i is None:return 0
  j=next(ids(adj[i]));q,r=1<<i,1<<j
  a,b=adj[i]&~r,adj[j]&~q
  c,d=bool(L&q),bool(L&r)
  for k in ids(a):adj[k]^=q
  for k in ids(b):adj[k]^=r
  adj[i]=adj[j]=0;L&=~(q|r);mul(a,c,b,d);fac+=1
 return (-1 if s else 1)<<(v-fac)
def gauss_box(B,dim,lin,quad):
 # Pull back the equations in low-to-high variable order. Each value is (q,const).
 C=[];k=0
 for i in range(dim):
  if i in B:
   a,r=B[i];z=0
   for j in ids(a^(1<<i)):
    p,b=C[j];z^=p;r^=b
   C.append((z,r))
  else:C.append((1<<k,0));k+=1
 def pull(w):
  a,c=w;z=0
  for j in ids(a):
   q,b=C[j];z^=q;c^=b
  return z,c
 return gauss_free(k,[pull(z) for z in lin],[(pull(z),pull(w)) for z,w in quad])

def original_tables(n):
 from random import Random
 from itertools import combinations
 rng=Random(2026113000+n)
 for j in range(200000):
  edges=set();M=[]
  for k in range(3):
   a=list(range(n));rng.shuffle(a);T=[tuple(a[i:i+3]) for i in range(0,n,3)]
   P={tuple(sorted(z)) for g in T for z in combinations(g,2)}
   if P&edges:break
   edges|=P;M.append(T)
  if len(M)==3:return [[mk(g) for g in T] for T in M]
 raise ValueError("no fixture")
def gauss_family(n,d,M,known,force_ones=()):
 # Whole difference trajectory, with no adjacent unknown banks.
 from fractions import Fraction as F
 miss=[j for j in range(d) if j not in known]
 W={j:n*k for k,j in enumerate(miss)}
 assert all(j-1 not in W and j+1 not in W for j in W)
 assert known[-1]==known[d]==0 and known[d-1]==1<<(n//2)
 def x(j,k):
  if j in W:return (1<<(W[j]+k),0)
  return 0,(known[j]>>k)&1
 def xor(a,b):return a[0]^b[0],a[1]^b[1]
 def theta(j,k):return xor(x(j-1,k),x(j+1,k))
 phase=[x(0,k) for k in range(n)]+[(0,1)]
 quad=[];E=[(1<<(W[j]+i),1) for j,i in force_ones]
 selectors=[];expo=0
 for j in range(d):
  for g in M[j%3]:
   if j not in W:
    a=known[j]&g;t=(0,0)
    if not a:E.extend(theta(j,k) for k in ids(g));continue
    for k in ids(a):t=xor(t,theta(j,k))
    E.append(t);expo+=1
    i,h=ids(g^(a&-a))
    u,v=theta(j,i),theta(j,h)
    phase.extend([u,v]);quad.append((u,v))
   else:
    h=(known[j-1]^known[j+1])&g;expo+=1
    if h:E.append((h<<W[j],0));phase.append((0,1))
    if not any(ii==j and (1<<k)&g for ii,k in force_ones):
     selectors.append((g<<W[j],bool(h)))
 assert len(selectors)<=12, "budget before Gaussian calls"
 B=echelon(E)
 if B is None:return (F(0),0,0,len(selectors),expo,0)
 tot=aff=non=0;base=gauss_box(B,len(W)*n,phase,quad)
 for u in range(1<<len(selectors)):
  pins=sg=0
  for j in ids(u):
   a,b=selectors[j];pins|=a;sg^=b
  T=echelon(E+[(1<<k,0) for k in ids(pins)])
  if T is None:continue
  a=gauss_box(T,len(W)*n,phase,quad);aff+=1;non+=bool(a)
  tot+=(-a if sg else a)
 return F(tot,1<<expo),aff,non,len(selectors),expo,base

def path_box(n,d,M,p,j,a,tail):
 # An explicit raw-support witness: repeat a on p-parity banks through j.
 known={k:z for k,z in enumerate(tail,j)}
 known[-1]=0
 assert known[j]==a and known[d]==0 and known[d-1]==1<<(n//2)
 for k in range(p,j,2):known[k]=a
 W={k:n*h for h,k in enumerate(sorted(set(range(d))-known.keys()))}
 forced=[]
 for k in range(p,j+1,2):assert all(g&a for g in M[k%3])
 if p:
  for g in M[0]:
   v=a&g
   if v:
    z=next(ids(g))
    if 1<<z==v:z=next(ids(g^(1<<z)))
    forced.append((0,z))
 E=[(1<<(W[k]+w),1) for k,w in forced]
 def x(k,w):
  if k in W:return 1<<(W[k]+w),0
  return 0,(known[k]>>w)&1
 for k in range(d):
  for g in M[k%3]:
   if k in W:
    h=(known[k-1]^known[k+1])&g
    if h:
     assert any(i==k and (1<<w)&g for i,w in forced)
     E.append((h<<W[k],0))
   else:
    v=known[k]&g;row,val=0,0
    for w in ids(v or g):
     r,s=x(k-1,w);i,h=x(k+1,w)
     if not v:E.append((r^i,s^h))
     else:row^=r^i;val^=s^h
    if v:E.append((row,val))
 B=echelon(E);assert B is not None
 return known,forced,n*len(W)-len(B)

def raw_wal(v,n):
 for i in range(n):
  h=1<<i
  for j in range(0,len(v),2*h):
   for k in range(j,j+h):
    a,b=v[k],v[k+h];v[k],v[k+h]=a+b,a-b
def direct_original(n,d,M):
 from fractions import Fraction as F
 x=[1]*(1<<n);t=1<<(n//2)
 for j in range(d):
  x=[(-v if sum(i&g==g for g in M[j%3])&1 else v) for i,v in enumerate(x)]
  if j+1<d:raw_wal(x,n)
 return F(sum(v*x[i^t] for i,v in enumerate(x)),1<<(n*d))
def direct_delta_walk(n,d,M,p):
 # Independent path enumeration with local derivative built from explicit cubic signs,
 # before using the telescoping sign; only small test dimensions.
 from fractions import Fraction as F
 from collections import defaultdict
 a=defaultdict(F);t=1<<(n//2)
 W={}
 # Local patterns x,delta,theta are labelled 0..7.
 for delta in range(8):
  for h in range(8):
   W[delta,h]=F(sum((-1)**(int(i==7)^int((i^delta)==7)^pa(i&h)) for i in range(8)),8)
   expect= (int(h==0) if delta==0 else
        0 if pa(delta&h) else F(1,2) if not h else F(1 if pa(h) else -1,2))
   assert W[delta,h]==expect
 def walk(j,q,w,weight):
  # w fixed at j; q immediately after j. Build preceding difference.
  z=[0]*len(M[0]);m=M[j%3]
  def branch(i,r,coeff):
   if i==len(m):
    if j==0:
     if r==0:
      x=tuple(z0 for k,z0 in enumerate(zpath) if k%2==p)
      a[x]+=coeff
    else:
     zpath[j-1]=r
     walk(j-1,w,r,coeff)
    return
   g=m[i];wires=list(ids(g));v=mk(k for k,l in enumerate(wires) if w>>l&1)
   for c in sub(g):
    h=mk(k for k,l in enumerate(wires) if (c^q)>>l&1)
    f=W[v,h]
    if f:branch(i+1,r|c,coeff*f)
  branch(0,0,-weight if pa(q&w) else weight)
 zpath=[0]*d;zpath[-1]=t
 walk(d-1,0,t,F(1))
 return a
def check_small():
 from random import Random
 from fractions import Fraction as F
 rng=Random(2026120104)
 # Test general constrained Gaussian algebra against explicit Boolean tables.
 for _ in range(120):
  n=rng.randrange(0,10);D=1<<n
  E=[(rng.randrange(D),rng.randrange(2)) for k in range(rng.randrange(n+2))]
  lin=[(rng.randrange(D),rng.randrange(2)) for k in range(rng.randrange(8))]
  q=[((rng.randrange(D),rng.randrange(2)),(rng.randrange(D),rng.randrange(2))) for k in range(rng.randrange(8))]
  def t(e,x):return e[1]^pa(x&e[0])
  ref=sum((-1)**((sum(t(e,x) for e in lin)+sum(t(a,x)*t(b,x) for a,b in q))&1)
   for x in range(D) if all(not t(e,x) for e in E))
  B=echelon(E)
  assert (0 if B is None else gauss_box(B,n,lin,q))==ref
 hits=0
 for _ in range(18):
  n=rng.choice([3,6]);d=rng.choice([2,3,4]);M=[]
  for j in range(3):
   a=list(range(n));rng.shuffle(a);M.append([mk(a[i:i+3]) for i in range(0,n,3)])
  for p in (0,1):
   data=direct_delta_walk(n,d,M,p)
   ref=direct_original(n,d,M)
   assert sum(data.values())==ref
   for labels,value in data.items():
    known=dict(zip(range(p,d,2),labels));known.update({-1:0,d:0,d-1:1<<(n//2)})
    z=gauss_family(n,d,M,known)[0]
    assert z==value
    hits+=1
 print("120 independent GF(2) tabulations, 36 small signed-walk enumerations,",hits,"exact parity-fixed scalar comparisons",flush=True)
CASES={
 (18,10):[(0,4,260826,[260826,80792,220738,72193,132096,512,0],19),
          (1,5,208439,[208439,187458,72193,132096,512,0],25)],
 (15,16):[(0,10,7999,[7999,17626,3186,16513,2048,128,0],46),
          (1,11,27230,[27230,7270,16513,2052,128,0],51)],
}
def verify():
 assert __debug__
 check_small()
 from fractions import Fraction as F
 expect={0:(F(589,1<<44),684,289,12,47,0),1:(F(69,1<<41),568,12,12,47,0)}
 for (n,d),cases in CASES.items():
  M=original_tables(n)
  for p,j,a,tail,r in cases:
   known,forced,w=path_box(n,d,M,p,j,a,tail)
   assert w==r and w>n
   print("actual raw",n,d,"varies parity",1-p,"affine dimension",w,flush=True)
   if n==18:
    ans=gauss_family(n,d,M,known,forced);assert ans==expect[p]
    print("restricted signed contribution and Gauss cell metrics",ans,flush=True)
if __name__=="__main__":verify()
