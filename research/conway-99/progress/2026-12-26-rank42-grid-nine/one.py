from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod
def det(A):
 if len(A)==0:return 1
 if len(A)==1:return A[0][0]
 return sum((-1)**j*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(len(A)))
def inv(A):
 S=[[F(a) for a in row]+[F(int(i==j)) for j in range(len(A))] for i,row in enumerate(A)]
 for i in range(len(S)):
  k=next(k for k in range(i,len(S)) if S[k][i]);S[i],S[k]=S[k],S[i]
  s=S[i][i];S[i]=[v/s for v in S[i]]
  for j in range(len(S)):
   if j!=i and S[j][i]:s=S[j][i];S[j]=[a-s*b for a,b in zip(S[j],S[i])]
 return [row[len(A):] for row in S]
def sectors(h):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 res=defaultdict(set)
 for a in range(h+1):
  for b in range(h+1-a):
   for c in range(h+1-a-b):
    n=(a,b,c,h-a-b-c)
    M=[[14*(i==j)+K[i][j]*n[j] for j in range(4)] for i in range(4)]
    J=inv(M); I=range(4)
    D=det(M)
    S=[[int(D*sum(J[i][k]*K[k][j] for k in I)) for j in I]for i in I]
    for y in product(*[range(-x,x+1,2) for x in n]):
     v=sum(y[i]*y[j]*S[i][j] for i in I for j in I)
     res[n].add(F(h*D-v,56*D))
 return res

def adjugate(B):
 n=len(B);M=[r[:]+[int(i==j)for j in range(n)] for i,r in enumerate(B)]
 prev=1
 for k in range(n):
  pivot=M[k][k];assert pivot>0
  for i in range(n):
   if i==k:continue
   c=M[i][k];M[i]=[(pivot*v-c*w)//prev for v,w in zip(M[i],M[k])]
  prev=pivot
 D=M[0][0];S=[row[n:] for row in M]
 assert D>0 and all(M[i][i]==D for i in range(n))
 return S,D
def graphs18():
 def mates(U):
  if not U:yield {};return
  a=U[0]
  for b in U[1:]:
   for f in mates([x for x in U if x not in [a,b]]):yield {a:b,b:a,**f}
 M=sorted({tuple(p[i] for i in range(6)) for p in mates(list(range(6)))})
 P=M[0];S=list(permutations(range(6)));I=tuple(range(6))
 def compose(f,g):return tuple(f[x] for x in g)
 def invperm(f):return tuple(f.index(i) for i in I)
 def conj(g,f):return compose(g,compose(f,invperm(g)))
 Z=[g for g in S if conj(g,P)==P];named=[]
 for q in M:
  for r in M:
   if (q,r)!=min((conj(g,q),conj(g,r)) for g in Z):continue
   z=[g for g in Z if conj(g,q)==q and conj(g,r)==r]
   pi=set(S)
   while pi:
    f=min(pi);orb={conj(g,f) for g in z};pi-=orb;named.append((q,r,f,len(orb)*len(Z)//len(z)))
 assert sum(p[-1] for p in named)==162000
 assert len(named)==3802
 def blocks(q,r,f):
  N=[set() for i in range(18)]
  for i in I:
   for a,b in [(i,P[i]),(i+6,6+q[i]),(12+i,12+r[i]),(i,6+i),(6+i,12+i),(12+i,f[i])]:
    N[a].add(b);N[b].add(a)
  return N
 def conn(g):
  F=[0];S={0}
  while F:i=F.pop();t=g[i]-S;S|=t;F+=list(t)
  return len(S)==len(g)
 
 for q,r,f,orb in named:
  G=blocks(q,r,f)
  if not conn(G):continue
  m={(i,j):2-int(j in G[i])-len(G[i]&G[j])-int(i//6==j//6) for i,j in combinations(range(18),2)}
  if min(m.values())>=0:yield G,m,(q,r,f)
def energies18(G,m):
 S,d=adjugate([[3*(i==j)-int(j in G[i])for j in range(17)]for i in range(17)])
 S=[row+[0] for row in S]+[[0]*18];t=[sum(row) for row in S];T=sum(t);e={}
 for i,j,k in combinations(range(18),3):
  if not m[i,j] or not m[i,k] or not m[j,k]:continue
  U=36*(S[i][i]+S[j][j]+S[k][k]+2*(S[i][j]+S[i][k]+S[j][k]))-12*(t[i]+t[j]+t[k])+T
  e[i,j,k]=F(23,70)-F(U,252*d)
 return e

def enumerateboards():
 # Gauge two matchings to identity. Quotient item by simultaneous permutation of the four subscripts.
 m=4; I=range(m)
 mats=[(1,0,3,2),(2,3,0,1),(3,2,1,0)]
 seen=set();bt=Counter()
 for u,v,w in product(mats,repeat=3):
  for pi in permutations(I):
   X=(u,v,w,pi)
   if X in seen:continue
   for s in permutations(I):
    sinv=[s.index(i) for i in I]
    seen.add(tuple(tuple(s[t[sinv[i]]] for i in I) for t in X))
   N=[set()for i in range(12)]
   for i in I:
    for a,b in ((i,u[i]),(4+i,4+v[i]),(8+i,8+w[i]),(i,4+i),(i,8+i),(4+i,8+pi[i])):N[a].add(b);N[b].add(a)
   S={0}; old=0
   while len(S)>old:old=len(S);S|=set.union(*(N[i] for i in S))
   if len(S)!=12:continue
   if any(len(N[i]&N[j])+int(i//4==j//4)>2-int(j in N[i]) for i,j in combinations(range(12),2)):continue
   # Rational Laplacian pseudoinverse = (L+J/12)^-1 - J/12
   X=inv([[3*(i==j)-int(j in N[i])+F(1,12) for j in range(12)]for i in range(12)])
   energy={}
   for i,j in combinations(range(12),2):
    if len(N[i]&N[j])+int(i//4==j//4)+1>2-int(j in N[i]): continue
    e=X[i][i]+X[j][j]+2*X[i][j]-F(4,12)
    diag=(F(37,12)-F(47,45)-e)/7
    energy[i,j]=diag
   yield N,energy


from itertools import combinations_with_replacement as cwr

def k3g1():
 R=sectors(10); ns=sorted(R); mask=(1<<len(ns))-1;D=defaultdict(int)
 for q,n in enumerate(ns):
  for v in R[n]:D[v]|=1<<q
 T=set()
 for N,ef in enumerateboards():
  H=Counter()
  for (i,j),d in ef.items():H[F(37,12)-F(47,45)-7*d]+=2-int(j in N[i])-int(i//4==j//4)-len(N[i]&N[j])
  T.add(tuple(sorted(H.items())))
 T=sorted(T); es=sorted({v for h in T for v,_ in h});VV=defaultdict(dict)
 for i,x in enumerate(es):
  a=(F(47,90)-x)/7
  for d,M in D.items(): VV[d-a][i]=M
 totals=Counter();rest=[];count=0
 for G,m,typ in graphs18():
  count+=1;ef=energies18(G,m);P=defaultdict(list)
  for triple,v in ef.items():
   if v in VV:P[v].append(triple)
  Q={k for k,c in m.items()if c}
  if not Q<=set(p for ts in P.values() for t in ts for p in combinations(t,2)): totals[0]+=15;continue
  for idx,h in enumerate(T):
   H=[es.index(v) for v,c in h]; X=defaultdict(int);Y=defaultdict(int)
   for v,ts in P.items():
    bit=0
    for i in H:
     ss=VV[v].get(i,0);Y[i]|=ss;bit|=ss
    if bit:
     for t in ts:
      for p in combinations(t,2):X[p]|=bit
   k=mask
   for p in Q:k&=X[p]
   for i in H:k&=Y[i]
   totals[k.bit_count()]+=1
   if k:rest.append((idx,typ,[ns[i]for i in range(len(ns)) if k>>i&1]))
 print('g1',count,totals,'boards',len(rest),'pops',sum(len(L)for a,b,L in rest),flush=True)
 assert count==2413 and totals=={0:36191,4:1,20:3}
 return T,rest

def make(h):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]; I=range(4)
 for a in range(h+1):
  for b in range(h+1-a):
   for c in range(h+1-a-b):
    n=(a,b,c,h-a-b-c);D=det([[14*(i==j)+K[i][j]*n[j] for j in I]for i in I])
    J=inv([[14*(i==j)+K[i][j]*n[j] for j in I] for i in I])
    M=[[int(D*sum(J[i][k]*K[k][j]for k in I)) for j in I]for i in I]
    E=defaultdict(list)
    for y in product(*[range(-x,x+1,2) for x in n]):
     if next((q for q in y if q),1)<0:continue
     v=sum(y[i]*y[j]*M[i][j] for i in I for j in I)
     E[F(h*D-v,56*D)].append(y)
    yield n,E

def actual1():
 import json
 from pathlib import Path
 data=json.loads((Path(__file__).parent/'one-prices.json').read_text());P={(h,tuple(map(tuple,t)),tuple(n)):v for h,t,n,v in data};assert len(P)==len(data)==64
 from math import lcm,gcd
 from functools import reduce
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 total=0;checked=set(); T,S=k3g1();R=dict(make(10));surv=[];frozen=[]
 obj={typ:(G,m)for G,m,typ in graphs18()if typ in {t for a,t,bs in S}}
 for hid,typ,ns in S:
  H=T[hid]; G,m=obj[typ];ef=energies18(G,m);ps=sorted(p for p,c in m.items()if c)
  for n in ns:
   I=[i for i in range(4)if n[i]];ij=[(i,j)for i in I for j in I if i<=j]
   rhs=[mx for x,mx in H]+[m[p] for p in ps]+[4*((14*n[i]if i==j else 0)+K[i][j]*n[i]*n[j])for i,j in ij];cols=[]
   for a,(x,c)in enumerate(H):
    for t,d in ef.items():
     for y in R[n].get(d+(F(47,90)-x)/7,[]):
      cols.append([int(i==a)for i in range(len(H))]+[int(i in t and j in t)for i,j in ps]+[y[i]*y[j]for i,j in ij])
   price=P[hid,typ,n]
   assert len(price)==len(rhs) and all(sum(a*b for a,b in zip(price,col))>=0 for col in cols) and sum(a*b for a,b in zip(price,rhs))<0
   checked.add((hid,typ,n));total+=len(cols)
 assert len(checked)==64
 print('PASS physical one-grid triangle price nine;',total,'strict integer columns in 64 survivors')
if __name__=='__main__':actual1()
