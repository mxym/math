"""Gate-only preflight for fixed mixed-multiplicity Clifford conditioning.
No original frozen state or physical endpoint is simulated.
"""
from itertools import combinations
from collections import defaultdict,Counter

EXPECTED = {
 18: ((4146,10853),(389058,1190624),(105229,357228),(166785,440466)),
 15: ((1076,2508),(45796,137696),(13708,41546),(21764,50714)),
}

def bit(T):return sum(1<<r for r in T)
def covers(M,n):
 X=[bit(g) for T in M for g in T]
 for k in range(n//3,n//3+3):
  V=[s for T in combinations(range(n),k) if all((s:=bit(T))&g for g in X)]
  if V:return V
 raise Exception()
def fwht(F):
 for q in range(len(F).bit_length()-1):
  h=1<<q
  for j in range(0,len(F),2*h):
   for i in range(j,j+h):
    a,b=F[i],F[i+h];F[i],F[i+h]=a+b,a-b
def prep(M,n,S,tally=True):
 C=sorted(i for i in range(n) if S>>i&1)
 sid={w:i for i,w in enumerate(C)};k=len(C);N=1<<k
 rows=[]
 for T in M[:2]:
  h1=[];h2=[]
  for g in T:
   a=bit(sid[x] for x in g if x in sid);e=bit(x for x in g if x not in sid)
   (h1 if a.bit_count()==1 else h2).append((a,e))
  assert len(h2)==1 and h2[0][0].bit_count()==2
  rows.append((h1,h2[0]))
 (U,(u,P)),(V,(v,Q))=rows
 nclass=0;support=0;numout=Counter();rec=[]
 for m in range(N):
  if m&u not in (0,u):continue # all selected sign controls + representative for double-product class
  p0=(m&u)==u
  q=0
  for a,e in U:
   if m&a:q|=e
  fix=P if p0 else 0
  need=0
  for a,e in V:
   if e&(q|fix)==e and (e&q):need|=a
  f=bool(Q&q);z=bool(Q&fix)
  table={}
  for c in range(N):
   d=(c&need, f and (c&v==v))
   if d not in table:table[d]=[0]*N
   if p0:w=(-1)**((m&c).bit_count()&1)
   else:w=(-1)**((m&c).bit_count()&1)*(3 if not (c&u) else (-1 if c&u==u else 1))
   if z and c&v==v:w=-w
   table[d][c]=w
  nclass+=len(table)
  for (choice,df),W in table.items():
   fwht(W);alive=sum(bool(a) for a in W);assert alive
   support+=alive;numout[alive]+=1
   edges=[e for a,e in U if m&a]+[e for a,e in V if choice&a and e&q==e]
   lin=bit((e&q).bit_length()-1 for a,e in V if choice&a and e&q!=e)
   lin|=Q if df else 0
   assert len(set(edges))==len(edges)
   rec.append((q,fix,edges,lin,W))
 return C,rec,(nclass,support,tuple(sorted(numout.items())))


def from_original_seed(n):
 # Unchanged actual fixture, copied here to keep the checker stdlib-only.
 from random import Random
 rng=Random(2026113000+n)
 for _ in range(200000):
  seen=set();out=[]
  for _ in range(3):
   p=list(range(n));rng.shuffle(p);G=[tuple(p[i:i+3]) for i in range(0,n,3)]
   e={tuple(sorted(x)) for t in G for x in combinations(t,2)}
   if e&seen:break
   seen|=e;out.append(G)
  if len(out)==3:return out
 raise ValueError("fixture")
def brute_small(M,n,S):
 # Independent exact exterior Walsh and conditional Clifford vectors, never used for n > 9.
 k=S.bit_count();E=((1<<n)-1)^S;W=1<<k;D=1<<(n-k)
 bus=[bit(i for j,i in enumerate(indices(S)) if v>>j&1) for v in range(W)]
 ext=[bit(i for j,i in enumerate(indices(E)) if v>>j&1) for v in range(D)]
 banks=[[bit(g) for g in M[j%3]] for j in range(4)]
 def signs(j,c):
  return [(-1)**(sum((u|bus[c])&g==g for g in banks[j])&1) for u in ext]
 def wal(A):
  return [sum(x*((-1)**((j&i).bit_count()&1)) for i,x in enumerate(A)) for j in range(len(A))]
 def tag(A):
  s=1 if next(v for v in A if v)>0 else -1
  return tuple(s*v for v in A),s
 A=defaultdict(lambda:[0]*W)
 for c0 in range(W):
  u=wal(signs(0,c0))
  for c1 in range(W):
   v,s=tag([a*b for a,b in zip(u,signs(1,c1))])
   A[v][c1]+=s*(-1)**((c0&c1).bit_count()&1)
 T=defaultdict(lambda:[0]*W)
 for v,w in A.items():
  u=wal(v)
  for c2,z in enumerate(wal(w)):
   if not z:continue
   q,s=tag([a*b for a,b in zip(u,signs(2,c2))])
   # No collision even when the exterior tableau is computed by direct vectors.
   assert T[q][c2]==0
   T[q][c2]=s*z
 point=classes=poss=0;hist=Counter()
 for v,w in T.items():
  s=sum(bool(z) for z in w);b=wal(w)
  h=sum(bool(z) for z in b);needed=(W+s-1)//s
  assert h>=needed
  prov=defaultdict(int);seen=set();u=wal(v)
  for c3,z in enumerate(b):
   key,_=tag([x*y for x,y in zip(u,signs(3,c3))]);prov[key]+=1
   if z:seen.add(key)
  q=0;m=0;lst=sorted(prov.values(),reverse=True)
  while q<needed:q+=lst[m];m+=1
  assert len(seen)>=m
  hist[len(prov),m]+=1;point+=needed;classes+=m;poss+=len(prov)
 return len(T),point,classes,poss,hist
def test_small():
 from random import Random
 rng=Random(2026120103)
 B=[[(0,1,2),(3,4,5),(6,7,8)],[(0,3,6),(1,4,7),(2,5,8)],[(0,4,8),(1,5,6),(2,3,7)]]
 for _ in range(24):
  p=list(range(9));rng.shuffle(p)
  M=[[tuple(p[i] for i in g) for g in G] for G in B]
  rng.shuffle(M)
  cand=[s for t in combinations(range(9),4) if all((s:=bit(t))&bit(g) for G in M for g in G)]
  S=rng.choice(cand)
  assert response_stats(S,M,9)==brute_small(M,9,S)
 print("24 independent bounded-width physical Clifford and Walsh checks",flush=True)

def indices(m):
 while m:
  v=m&-m;yield v.bit_length()-1;m^=v
def enum_ext_launch(n,M,S):
 C,rec,stats=prep(M,n,S);bus={u:j for j,u in enumerate(C)}
 ext=[x for x in range(n) if not S>>x&1];L=(1<<n)-1;k=len(C);D=1<<k
 Q=[]
 for g in M[2]:
  cm=bit(bus[i] for i in g if i in bus)
  em=bit(i for i in g if i not in bus);Q.append((cm,em))
 C2=[]
 for c in range(D):
  es=[];ln=0
  for a,e in Q:
   if c&a==a:
    if e.bit_count()==2:es.append(e)
    elif e:ln|=e
  C2.append((es,ln))
 return rec,stats,ext,C2
def after_third_bank(S,M,n):
 rec,stats,ext,C2=enum_ext_launch(n,M,S)
 k=S.bit_count();D=1<<k;All=(1<<n)-1;A=defaultdict(int); support=set()
 mul=lambda x,y: x^y^((((x&All)&(y>>n)).bit_count()&1)<<(2*n))
 for free,fixed,E,l,W in rec:
  ngh=[0]*n
  for t in E:
   for i in indices(t):ngh[i]^=t^(1<<i)
  primitive=[(ngh[i],1<<i,(l>>i)&1) if free>>i&1 else (1<<i,0,(fixed>>i)&1) for i in ext]
  for c,w in enumerate(W):
   if not w:continue
   P,ln=C2[c];B={}
   for xx,zz,h in primitive:
    z=zz;hh=h^((xx&ln).bit_count()&1)
    for e in P:
     s=e&xx
     if s==e:hh^=1
     elif s:z^=e^s
    v=z|(xx<<n)|(hh<<(2*n))
    while v&((1<<(2*n))-1):
     d=(v&((1<<(2*n))-1)).bit_length()-1
     if d in B:v=mul(v,B[d])
     else:B[d]=v;break
   for a in sorted(B):
    for b in B:
     if b>a and B[b]>>a&1:B[b]=mul(B[b],B[a])
   key=tuple(B[i] for i in sorted(B))
   A[key]+=1
 U=sum((D+s-1)//s for s in A.values())
 return len(A),U,Counter(A.values()),A

def support_space(T,n,S):
 # Only X-elimination, to make the pure Z subgroup visible after H.
 All=(1<<n)-1;grp={};constraints={}
 for r in T:
  oldz=r&All;oldx=(r>>n)&All;sig=(r>>(2*n))^((oldx&oldz).bit_count()&1)
  x,z=oldz,oldx
  while x:
   d=x.bit_length()-1
   if d not in grp:grp[d]=(x,z,sig);break
   a,b,c=grp[d];sig^=c^((z&a).bit_count()&1);x^=a;z^=b
  if x:continue
  while z:
   d=(z&-z).bit_length()-1
   if d not in constraints:constraints[d]=(z,sig);break
   a,b=constraints[d];z^=a;sig^=b
  if not z:assert not sig
 def lift(w,withsign):
  for d,(z,h) in sorted(constraints.items(),reverse=True):
   if (((z&w).bit_count()&1)^(h if withsign else 0)):w^=1<<d
  return w
 ret=lift(0,1),[lift(1<<d,0) for d in range(n) if d not in constraints and not S>>d&1]
 return ret
def response_stats(S,M,n):
 nstates,lower,hist,A=after_third_bank(S,M,n)
 e=[bit(i for i in g if not S>>i&1) for g in M[0]]
 # Restrict each monomial Q on the affine support, modulo constants.
 dbl=next(j for j,b in enumerate(e) if b.bit_count()==1)
 # The activation bits are independent because the bank is a perfect matching.
 R=Counter();total_min=0;near_cap=0
 for T,s in A.items():
  off,basis=support_space(T,n,S)
  ss=[basis[i]^b for j,b in enumerate(basis) for i in range(j)]
  B={};p=[]
  for f in e:
   c=int(off&f==f)
   v=[int((off^x)&f==f)^c for x in basis]
   q=0;u=0
   for j,b in enumerate(basis):
    for i in range(j):
     q|=(int((off^ss[u])&f==f)^c^v[j]^v[i])<<u;u+=1
   p.append(q|(bit(i for i,b in enumerate(v) if b)<<u))
  K=len(M[0])+1;C=Counter()
  for z in range(1<<len(p)):
   w=0
   for i,u in enumerate(p):
    if z>>i&1:w^=u
   C[w]+=1 if z>>(dbl)&1 else 3
  assert sum(C.values())==1<<K
  top=sorted(C.values(),reverse=True);max_coverage=0;l=0
  needed=((1<<K)+s-1)//s
  while max_coverage<needed:
   max_coverage+=top[l];l+=1
  total_min+=l;near_cap+=len(C); R[(len(C),l)]+=1
 return nstates,lower,total_min,near_cap,R


def verify():
 assert __debug__, "Do not disable assertions"
 test_small()
 for n in (18,15):
  M=from_original_seed(n);V=covers(M,n);k=V[0].bit_count();R=[]
  assert len(V)==33 and k==n//3+1
  for s in V:
   a,b,c,d,_=response_stats(s,M,n)
   R.append((a,b,c,d,s))
  extrema=tuple((min(t[j] for t in R),max(t[j] for t in R)) for j in range(4))
  print(n,k,len(V),extrema,flush=True)
  assert extrema==EXPECTED[n]
  assert extrema[1][0]>1<<n and extrema[2][0]>1<<(n-2)
if __name__=="__main__":verify()
