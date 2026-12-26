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
def g0():
 R=sectors(10); seq=sorted(R);D=defaultdict(int);mask=(1<<len(seq))-1
 for i,n in enumerate(seq):
  for v in R[n]:D[v]|=1<<i
 T=set()
 for N,ef in enumerateboards():
  hist=Counter()
  for f,d in ef.items():
   i,j=f;hist[F(37,12)-F(47,45)-7*d]+=2-int(j in N[i])-int(i//4==j//4)-len(N[i]&N[j])
  T.add(tuple(sorted(hist.items())))
 T=sorted(T);out=Counter();surv=[]
 from functools import lru_cache
 @lru_cache(None)
 def bit(x,y,z):return D.get((F(37,12)-x-y-z)/7,0)
 for i,j,k in cwr(range(len(T)),3):
  H=[T[i],T[j],T[k]];S=[[0]*len(t)for t in H]
  for a,(x,_) in enumerate(H[0]):
   for b,(y,_) in enumerate(H[1]):
    for c,(z,_)in enumerate(H[2]):
     s=bit(x,y,z);S[0][a]|=s;S[1][b]|=s;S[2][c]|=s
  keep=mask
  for L in S:
   for q in L:keep&=q
  out[keep.bit_count()]+=1
  if keep:surv.append(((i,j,k),[seq[q]for q in range(len(seq)) if keep>>q&1]))
 print('G0 family',len(surv),sum(len(ns)for _,ns in surv),out,[(B,len(L))for B,L in surv[:30]],flush=True)
 assert out=={0:650,4:22,8:4,12:4} and len(T)==15
 return T,surv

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

def run0():
 import json
 from pathlib import Path
 data=json.loads((Path(__file__).parent/'zero-prices.json').read_text());prices={(tuple(x),tuple(y)):v for x,y,v in data};assert len(data)==len(prices)==168
 checked=set(); total=0
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 T,S=g0();E=dict(make(10));outs=Counter();rest=[]
 for types,N in S:
  Q=[T[i] for i in types]; bins=[tuple(a for a,m in X)for X in Q]
  d={(a,b,c):(F(37,12)-x-y-z)/7 for a,x in enumerate(bins[0])for b,y in enumerate(bins[1])for c,z in enumerate(bins[2])}
  for n in N:
   I=[i for i in range(4) if n[i]];items=[(i,j)for i in I for j in I if i<=j]
   rhs=[m for X in Q for x,m in X]+[4*((14*n[i] if i==j else 0)+n[i]*K[i][j]*n[j])for i,j in items]
   cols=[tuple(int(t==p[s]) for s in range(3)for t in range(len(Q[s])))+tuple(y[i]*y[j]for i,j in items)for p,v in d.items() for y in E[n].get(v,[])]
   v=prices[types,n];assert len(v)==len(rhs)
   assert all(sum(i*j for i,j in zip(v,col))>=0 for col in cols) and sum(i*j for i,j in zip(v,rhs))<0
   checked.add((types,n)); total+=len(cols)
 assert len(T)==15 and len(S)==30 and sum(len(bs) for _,bs in S)==168 and len(checked)==168
 print('PASS real g=0 triangle price nine: 680 triples, 30 templates, 168 strictly separated cases;',total,'exact columns')
 return T,S,rest
if __name__=='__main__':run0()
