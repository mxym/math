from collections import Counter
def bit(G):return sum(1<<i for i in G)
def ids(x):
 while x:
  a=x&-x;yield a;x^=a
def sub(x):
 s=x
 while True:
  yield s
  if not s:return
  s=(s-1)&x
def par(x):return x.bit_count()&1
def jmaps(x,pairs):
 z=0
 for p in pairs:
  a=x&p
  if a and a!=p:z|=p^a
  elif a:z|=a
 return z
def qform(x,P):return sum((x&p)==p for p in P)&1
def primitive(n,t,h):
 b=1<<t
 return b,{x:(x^b,0) if h&b else (x,bool(x&b)) for x in (0,b)}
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
  if len(M)==3:return [[bit(g) for g in T] for T in M]
 raise ValueError("no fixture")

def shape(n,S,O,M,j,h,cap=15):
 M=[g for g in M if g&S]
 H=h^(((1<<n)-1) if j&1 else 0)
 F=[(g& H,g&~H) for g in M]
 TO=[(f,b) for f,b in F if f.bit_count()==1]
 C=[(f,b) for f,b in F if f.bit_count()==2]
 R=[f for f,b in F if f.bit_count()==3]
 D=[b for f,b in F if not f]
 S2=S
 for g in M:S2|=g
 RF=sum(R)
 def mon(x):
  sg=sum(x&g==g for g in D)&1
  for a,b in TO:
   if x&b==b:x^=a
  return x,sg
 def p(x):
  z,s0=mon(x);y,s1=O[z&S];w,s2=mon(y|(z&~S))
  return w,s0^s1^s2
 def flat(x):return sum(a for a,b in C if x&b==b)
 def block(ba,A):
  p0,sg0=p(ba);B=flat(p0);bb=p0&~(B|RF)
  if A.bit_count()!=B.bit_count():return ('block_size',ba,A,p0,B)
  pa=[f for f,b in C if f&A];pb=[f for f,b in C if f&B]
  base=None;Rmap={}
  for r in sub(RF):
   q,s0=p(ba|r);r1=q&RF;b=q&B
   if q&~(B|RF)!=bb:return ('block_split',ba,A,r,q)
   Rmap[r]=r1
   rgb=par(r^r1)
   c=s0^rgb^qform(b,pb);piv=[];ell=0
   for e in ids(A):
    w,s=p(ba|r|e)
    if w&~(B|RF)!=bb:return ('block_split',ba,A,r|e,w)
    if w&RF!=r1:return ('sublayer_split',ba,A,r|e,w)
    piv.append((e,(w^q)&B))
    if s^rgb^qform(w&B,pb)^c:ell|=e
   for x in sub(A):
    w,s=p(ba|r|x)
    if w&~(B|RF)!=bb:return ('block_split',ba,A,r|x,w)
    if w&RF!=r1:return ('sublayer_split',ba,A,r|x,w)
    delta=0
    for e,f in piv:
     if e&x:delta^=f
    if (w^q)&B!=delta:return ('flat_map',ba,A,r|x,w)
    if s^rgb^qform(x,pa)^qform(w&B,pb)^c!=par(ell&x):
     return ('flat_sign',ba,A,r|x,w)
   # First form the new flat permutation: same one is required for every r.
   ytag={}
   for y in sub(B):
    Jy=jmaps(y,pb);tag=sum(e for e,f in piv if par(Jy&f))
    ytag[tag]=y
   assert len(ytag)==1<<A.bit_count()
   look={}
   for x in sub(A):
    y=ytag[ell^jmaps(x,pa)]
    look[x]=(y,c^qform(x,pa)^qform(y,pb)^par(jmaps(y,pb)&b))
   if base is None:base=look
   elif base!=look:return ('sublayer_sign_or_map',ba,A,r,q)
  assert len(set(Rmap.values()))==len(Rmap)
  for r,rr in Rmap.items():
   for g in R:
    for d in sub(g):
     if not d:continue
     t=Rmap[r^d]^rr
     if not any(t and not t&~g1 for g1 in R):return ('R_distance',ba,A,r,r^d,rr,Rmap[r^d])
  return bb,base,Rmap
 def visit(x):
  A=flat(x);ba=x&~(A|RF);return ba,A
 if S2.bit_count()>cap:
  cand={0,S2};cand.update(ids(S2));cand.update(S2^v for v in ids(S2))
  for a in ids(S2):
   for b in ids(S2^a):cand.add(a|b);cand.add(S2^a^b)
  A=set(map(visit,cand))
  for ba,free in sorted(A):
   q=block(ba,free)
   if isinstance(q[0],str):return 'fail',q
  return 'cap',S2.bit_count()
 ans={}
 for x in sub(S2):
  A=flat(x)
  if x&(A|RF):continue
  q=block(x,A)
  if isinstance(q[0],str):return 'fail',q
  b,Cc,Rm=q
  for r,t in Rm.items():
   for y,(u,s) in Cc.items():ans[x|r|y]=(b|t|u,s^par(r^t))
 assert len(ans)==1<<S2.bit_count()
 return 'pass',trim(S2,ans)
def trim(S,O):
 dep=0;W={x:(y^x,s) for x,(y,s) in O.items()}
 for d,s in W.values():dep|=d
 for a in ids(S&~dep):
  if any(W[x]!=W[x|a] for x in sub(S^a)):dep|=a
 if dep==S:return S,O
 return dep,{x:O[x] for x in sub(dep)}

def brute_word(n,S,O,M,j,h):
 # Independent exact integer K D K, built as literal Walsh sums in every gate.
 N=1<<n;D=M[:];v=[[] for _ in D]
 F=h^((N-1) if j&1 else 0)
 scale=1
 for t,g in enumerate(D):
  A=F&g
  T=[[] for _ in range(N)]
  for x in range(N):
   for d in sub(A):
    s=0
    for b in sub(A):
     s+=(-1)**(int((x^b)&g==g)^par((x^b)&d))
    if s:T[x].append((x^d,s))
  scale*=1<<A.bit_count();v[t]=T
 def ev(q):
  for T in v:
   V={}
   for x,c in q.items():
    for y,s in T[x]:V[y]=V.get(y,0)+c*s
   q={x:a for x,a in V.items() if a}
  return q
 ans={}
 for x in range(N):
  w=ev({x:1});V={}
  for z,c in w.items():
   y,s=O[z&S];V[y|(z&~S)]=c*(-1 if s else 1)
  Z=ev(V)
  if len(Z)!=1:return None
  y,s=next(iter(Z.items()));assert abs(s)==scale**2
  ans[x]=y,s<0
 return ans

def checks():
 from random import Random
 r=Random(2026120106)
 n=6;N=1<<n;allmask=N-1;M=[7,56]
 for k in range(96):
  h=(0,3,7,11,27,31,63,58)[k%8];j=(k//8)&1
  F=h^(allmask if j else 0)
  parts=[(g&F,g&~F) for g in M]
  G4=[(u,v) for u,v in parts if u.bit_count()==2]
  G8=[u for u,v in parts if u.bit_count()==3]
  RF=sum(G8);RB=[list(sub(g)) for g in G8]
  RG=[r.sample(a,len(a)) for a in RB]
  def flat(x):return sum(u for u,v in G4 if x&v==v)
  def mon(x):
   s=0
   for u,v in parts:
    if not u:s^=(x&v)==v
    if u.bit_count()==1 and x&v==v:x^=u
   return x,s
  def Q(x):return sum((x&u)==u for u,v in G4)&1
  O={}
  for a in range(N):
   AF=flat(a)
   if a&(RF|AF):continue
   bb=list(ids(AF));b2=r.sample(bb,len(bb));co=r.choice(list(sub(AF)))
   L=r.choice(list(sub(AF)));ph=r.randrange(2)
   for s in sub(RF):
    t=sum(V[A.index(s&g)] for g,A,V in zip(G8,RB,RG))
    for x in sub(AF):
     y=co^sum(b for q,b in zip(bb,b2) if x&q)
     O[a|s|x]=a|t|y,ph^par(L&x)^Q(x)^Q(y)^par(s^t)
  if k%4==1:
   t=r.randrange(N);w,z=O[t];O[t]=w,z^1
  if k%4==2:
   p=r.randrange(N);q=r.randrange(N);O[p],O[q]=O[q],O[p]
  if k%4==3:
   P=r.sample(list(range(N)),N);O={x:(P[x],r.randrange(2)) for x in range(N)}
  I={}
  for x in range(N):
   y,s=mon(x);z,t=O[y];w,u=mon(z)
   I[x]=w,s^t^u
  val,obs=shape(n,allmask,I,M,j,h,6)
  exact=brute_word(n,allmask,I,M,j,h)
  assert (val=='pass')==(exact is not None)
  if exact is not None:
   s,p=obs
   assert all((p[x&s][0]|(x&~s),p[x&s][1])==q for x,q in exact.items())
 print("96 six-wire exact comparisons, including unguarded 3-F reflections",flush=True)

def pre(n=15,d=16,goal=1000,cap=12):
 T=original_tables(n);R=(1<<n)-1
 def touches(h,k):
  return sum(1<<((h^(R if j&1 else 0))&g).bit_count() for j in range(k) for g in T[j%3])
 def proper(h):return all(0<g&h<g for bank in T for g in bank)
 hs=[h for h in range(1<<n) if touches(h,d-3)<=goal]
 print('selected',len(hs),'nonproper',sum(not proper(h) for h in hs),flush=True)
 C=Counter();W=Counter();succ=[];cache={}
 S=[1<<(n//2)]
 for k in range(3):
  u=S[-1]
  for g in T[(d-1-k)%3]:
   if g&S[-1]:u|=g
  S.append(u)
 for h in hs:
  s,o=primitive(n,n//2,h)
  for k in range(3):
   j=d-1-k;key=(k,h&S[k+1])
   w=cache.get(key)
   if w is None:
    w=shape(n,s,o,T[j%3],j,h,cap);cache[key]=w
   z,out=w
   if z!='pass':
    C[k+1,z]+=1;W[k+1,z,out[0] if z=='fail' else out]+=1
    if z=='cap':succ.append((h,k,s,o,out,touches(h,d-3)))
    break
   s,o=out
  else:succ.append((h,3,s,o,None,touches(h,d-3)));C[3,'pass']+=1
 assert not succ
 return C,W

def exact_column(n,d,M,h,i,p=3):
 N=(1<<n)-1;q=1;A={i:1}
 suffix=[];S=1<<(n//2)
 for j in range(d-1,d-p-1,-1):
  U=[g for g in M[j%3] if g&S]
  suffix.append([(g,h^(N if j&1 else 0)) for g in U])
  for g in U:S|=g
 g0=[v for a in reversed(suffix) for v in a]
 def app(A,g,f):
  nonlocal q
  U=g&f;C=g^U;k=U.bit_count()
  if not k:return {x:-v if x&g==g else v for x,v in A.items()}
  if k==1:return {x^U if x&C==C else x:v for x,v in A.items()}
  den=1<<(k-1);q*=den
  masks=[(f,(-1 if not par(f) else 1)) for f in sub(U)]
  B={}
  for x,v in A.items():
   if x&C==C:
    for f,s in masks:
     y=x^f;t=(s+(0 if f else den))*v
     B[y]=B.get(y,0)+t
   else:B[x]=B.get(x,0)+den*v
  return {x:v for x,v in B.items() if v}
 for g,f in g0:A=app(A,g,f)
 t=1<<(n//2)
 if h&t:A={x^t:v for x,v in A.items()}
 else:A={x:-v if x&t else v for x,v in A.items()}
 for g,f in reversed(g0):A=app(A,g,f)
 assert sum(v*v for v in A.values())==q*q
 return A,q


def independent_columns():
 from random import Random
 r=Random(2026120107);n=6;N=1<<n;R=N-1;d=4;t=1<<(n//2)
 def wal(v,h):
  for p in ids(h):
   for b in range(0,N,2*p):
    for i in range(b,b+p):
     a,c=v[i],v[i+p];v[i],v[i+p]=a+c,a-c
 def phase(a,M):
  for i in range(N):
   if sum(i&g==g for g in M)&1:a[i]=-a[i]
 for _ in range(32):
  M=[]
  for j in range(3):
   x=list(range(n));r.shuffle(x);M.append([bit(x[:3]),bit(x[3:])])
  h=r.randrange(N);x0=r.randrange(N);a=[0]*N;a[x0]=1;q=h.bit_count()
  wal(a,h)
  for x in [1,2,3,-1,3,2,1]:
   if x<0:
    for i in range(N):
     if i&t:a[i]=-a[i]
    continue
   if x&1:wal(a,R)
   phase(a,M[x%3])
   if x&1:wal(a,R);q+=n
  wal(a,h)
  ans,den=exact_column(n,d,M,h,x0)
  assert all(a[i]*den==ans.get(i,0)<<q for i in range(N))
 print("32 independent exact terminal columns in the original alternating frame",flush=True)

def endpoint():
 n=15;d=16;M=original_tables(n);R=(1<<n)-1
 touches=lambda h,k:sum(1<<((h^(R if j&1 else 0))&g).bit_count() for j in range(k) for g in M[j%3])
 hs=[h for h in range(1<<n) if touches(h,d-3)<=205]
 C=Counter();open=[]
 for h in hs:
  for j,x in enumerate([0,R,h]):
   o,q=exact_column(n,d,M,h,x)
   if len(o)>1:C[j]+=1;break
  else:open.append(h)
 assert len(hs)==3139 and C==Counter({0:1346,1:1752,2:41}) and not open
 print('all 3139 cost-eligible masks fail endpoint-only, witnesses by input:',dict(sorted(C.items())),flush=True)

def verify():
 assert __debug__
 checks()
 independent_columns()
 C,W=pre()
 assert C==Counter({(1,'fail'):8192,(2,'fail'):18944,(3,'fail'):5632})
 print("all 32768 masks fail continuous closure at banks",dict(sorted(C.items())),flush=True)
 endpoint()
if __name__=="__main__":verify()
