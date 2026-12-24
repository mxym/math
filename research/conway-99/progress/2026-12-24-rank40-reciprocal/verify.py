"""Exact rank-40 reciprocal kernels and the actual 026 relation graph."""
from itertools import product,combinations
from collections import Counter
V=list(product(range(7),repeat=4))
def D(x,y):return sum(a*b*d for a,b,d in zip(x,y,(1,1,1,3)))%7
def ir(a):return (a+3)%7-3
def rays(axis,norm):
 q=next(x for x in V if D(x,x)==axis%7)
 return [x for x in V if x<tuple(-j%7 for j in x)and D(x,x)==norm%7 and not D(q,x)]
def mul(a,b):return [[sum(x*y for x,y in zip(r,c))for c in zip(*b)]for r in a]
def kernel(s,norm,coeff,eigs,expected):
 x=rays(s,norm);m=len(x);assert m==28
 K=[[0 if i==j else coeff[abs(ir(D(u,v)))]*(1 if ir(D(u,v))>0 else -1) for j,v in enumerate(x)]for i,u in enumerate(x)]
 I=[[int(i==j)for j in range(m)]for i in range(m)];p=I
 for l in eigs:p=mul(p,[[K[i][j]-l*I[i][j]for j in range(m)]for i in range(m)])
 assert all(v==0 for r in p for v in r)
 p=I
 for d in range(len(eigs)):
  assert sum(p[i][i]for i in range(m))==sum(n*l**d for l,n in zip(eigs,expected));p=mul(p,K)
 print('kernel',s,eigs,expected)
kernel(20,13,(0,6,3,2),(-36,0,10,24),(7,7,6,8))
kernel(22,50,(0,-5,2,3),(-30,-3,18),(7,8,13))
# All actual 026 half-centers are distinct original projective directions.
x=rays(26,46);assert len(x)==21
P=[[abs(ir(D(a,b)))for b in x]for a in x]
assert all(Counter(P[i][j]for j in range(21)if i!=j)=={0:4,1:8,2:8}for i in range(21))
tr=[t for t in combinations(range(21),3)if not any(P[i][j]for i,j in combinations(t,2))]
ed={p for p in combinations(range(21),2)if P[p[0]][p[1]]==0}
assert len(tr)==14 and len(ed)==42
assert all(sum(i in t for t in tr)==2 for i in range(21))
assert all(sum(set(e)<=set(t)for t in tr)==1 for e in ed)
# 020: with no 016 or 026 no finite-zero contacts, so a clique in the nonzero graph.
x=rays(20,13);adj=[sum(1<<j for j,b in enumerate(x)if i!=j and D(a,b))for i,a in enumerate(x)]
def top(P,d=0):
 n=d
 while d+P.bit_count()>n:
  t=P&-P;P^=t;n=max(n,top(P&adj[t.bit_length()-1],d+1))
 return n
assert top((1<<len(x))-1)==12
print('PASS 26: 21 lines; 14 edge-disjoint triangles; 20: clique 12')
