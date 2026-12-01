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
def step(n,S,O,M,j,h,cap):
 # All disjoint gates not meeting O commute with it and cancel.
 M=[m for m in M if m&S]
 H=h^(((1<<n)-1) if j&1 else 0)
 X=[(F,m^F) for m in M if (F:=m&H).bit_count()==1]
 C=[(F,m^F) for m in M if (F:=m&H).bit_count()==2]
 assert len(X)+len(C)==len(M)
 def mon(x):
  for a,b in X:
   if x&b==b:x^=a
  return x
 def p(x):
  z=mon(x);y,s=O[z&S];return mon(y|(z&~S)),s
 def active(x):return sum(a for a,b in C if x&b==b)
 S2=S
 for v in M:S2|=v
 def check(anchor,A):
  p0,s0=p(anchor);B=active(p0);tbase=p0&~B;b=p0&B
  if A.bit_count()!=B.bit_count():return ('size',anchor,A,p0,B)
  ub=[a for a,b0 in C if a&A];vb=[a for a,b0 in C if a&B]
  q0=qform(b,vb)^s0;piv=[];ell=0
  for e in ids(A):
   y,s=p(anchor|e)
   if y&~B!=tbase:return ('split',anchor,A,p0,B,e)
   piv.append((e,y^p0))
   if qform(y&B,vb)^s^q0:ell|=e
  for u in sub(A):
   y,s=p(anchor|u)
   if y&~B!=tbase:return ('split',anchor,A,p0,B,u)
   z=0
   for e,f in piv:
    if e&u:z^=f
   if (y^p0)!=z:return ('nonaffine_map',anchor,A,p0,B,u)
   if (qform(u,ub)^qform(y&B,vb)^s^q0)!=par(ell&u):return ('nonaffine_sign',anchor,A,p0,B,u)
  return (anchor,A,tbase,B,b,ub,vb,q0,ell,piv)
 # In a wide causal cone do not allocate a whole matrix or full map: test small local anchors first.
 if S2.bit_count()>cap:
  cand={0,S2}
  for a in ids(S2):
   cand.add(a);cand.add(S2^a)
   for b in ids(S2^a):cand.add(a|b)
  for x in sorted(cand):
   A=active(x);q=check(x&~A,A)
   if isinstance(q[0],str):return 'fail',q
  return 'cap',S2.bit_count()
 P={}
 for x in sub(S2):
  A=active(x)
  if x&A:continue
  q=check(x,A)
  if isinstance(q[0],str):return 'fail',q
  a,A,ba,B,b,ub,vb,c,ell,ps=q
  mapY={}
  for y in sub(B):
   Z=jmaps(y,vb);tag=sum(i for i,v in ps if par(Z&v))
   assert tag not in mapY
   mapY[tag]=y
  for v in sub(A):
   y=mapY[ell^jmaps(v,ub)]
   f=c^qform(v,ub)^qform(y,vb)^par(jmaps(y,vb)&b)
   P[x|v]=(ba|y,f)
 assert len(P)==1<<S2.bit_count()
 return 'pass',(S2,P)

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

def pi(x):
 a=(x>>6)&1;b=(x>>14)&1
 u=((x>>16)&1)^(a&((x>>9)&1));v=((x>>12)&1)^(((x>>11)&1)&b)
 g=((x>>10)&1)^(u&v);z=g&((x&1)^(((x>>1)&1)&((x>>15)&1)))
 return x^512^(z<<11)^((z&b)<<12)^(a<<16)^(g<<17)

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
def small_checks():
 from random import Random
 r=Random(2026120105);n=6;mask=(1<<n)-1;T=[7,56];h=27;h2=0
 # Each forward C is a flat XOR block for this h. Build exact positive and negative
 # input monomials independently, including arbitrary permutations within size-16 blocks.
 for k in range(64):
  h=[27,18,11][k%3];j=(k>>2)&1;F=h^(mask if j else 0)
  fo=[g&F for g in T];M0=[(f,g^f) for f,g in zip(fo,T) if f.bit_count()==1]
  Cd=[(f,g^f) for f,g in zip(fo,T) if f.bit_count()==2]
  def mx(x):
   for a,b in M0:
    if x&b==b:x^=a
   return x
  def ff(x):return sum(a for a,b in Cd if x&b==b)
  def Q(x):return sum(x&a==a for a,b in Cd)&1
  A={}
  for x in range(64):
   F0=ff(x)
   if x&F0:continue
   ord=list(sub(F0));b0=list(ids(F0));f=r.choice(ord)
   if k%4==0:
    p=ord[:];r.shuffle(p)
    for u,v in zip(ord,p):A[x|u]=(x|v,r.randrange(2))
   else:
    L=r.choice(ord);c=r.randrange(2)
    # A coordinate permutation plus translation is affine within each block.
    b1=b0[:];r.shuffle(b1)
    for u in ord:
     v=f^sum(b for a,b in zip(b0,b1) if u&a)
     A[x|u]=(x|v,c^par(L&u)^Q(u)^Q(v))
  A0={}
  for x in range(64):
   z,s=A[mx(x)];A0[x]=mx(z),s
  if k%4==3:
   x0=r.randrange(64);x1=r.randrange(64)
   A0[x0],A0[x1]=A0[x1],A0[x0]
  z,O=step(n,mask,A0,T,j,h,6)
  ref=brute_word(n,mask,A0,T,j,h)
  assert (z=='pass')==(ref is not None)
  if ref is not None:assert O[1]==ref
 print("64 exact six-wire controls versus independent local K D K",flush=True)

def pre(n,d,T,cap=10,maxb=4):
 hset=[h for h in range(1<<n) if all(0<(g&h)<g for bank in T for g in bank)]
 Ns=Counter();reasons=Counter();cache={};scope=1<<(n//2);S=[scope];witness={}
 for k in range(maxb):
  for g in T[(d-1-k)%3]:
   if g&S[-1]:scope|=g
  S.append(scope)
 for h in hset:
  su,obs=primitive(n,n//2,h)
  for k in range(maxb):
   key=(k,h&S[k+1]);r=cache.get(key);j=d-1-k
   if r is None:r=step(n,su,obs,T[j%3],j,h,cap);cache[key]=r
   z,out=r
   if z=='cap' and out<=n-2:
    z,out=step(n,su,obs,T[j%3],j,h,n-2);cache[key]=(z,out)
   if z!='pass':
    Ns[k+1,z]+=1
    reasons[k+1,z,out[0] if z=='fail' else out]+=1
    if k+1==4:witness[h]=out
    break
   su,obs=out
   if k+1==3 and n==18:
    assert h in (53186,53194)
    assert su.bit_count()==15
    assert all(y==pi(x) and not s and (y^x)&(1<<9) for x,(y,s) in obs.items())
    assert all(pi(pi(x))==x for x in obs)
  else:Ns[maxb,'allpass']+=1
 return len(hset),dict(Ns),witness

def verify():
 import sys
 from fractions import Fraction as F
 assert __debug__
 small_checks()
 for n,d in [(15,16),(18,10)]:
  M=original_tables(n);h,N,W=pre(n,d,M)
  assert h=={15:428,18:1544}[n]
  q={15:[41,306,81,0],18:[182,1104,256,2]}[n]
  assert N=={(i+1,'fail'):v for i,v in enumerate(q) if v}
  assert set(W)==({53186,53194} if n==18 else set())
  print(n,d,'proper charts',h,'first failing bank from the readout',q,'final witnesses',W,flush=True)
  if n==18 and '--full-reference' in sys.argv:
   b=direct_original(n,d,M);assert b==F(42647995605099,1<<48)
   print('independent full original-frame integer Walsh',b,flush=True)
if __name__=='__main__':verify()
