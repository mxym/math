"""Exact direct Schur complement of the labelled 39-point six-prism shell.
Self-contained Python 3, standard library. Checks 5760 possible exterior words
against one fixed word; signed-prism relabelings are transitive on fixed words.
"""
from fractions import Fraction as F
from itertools import combinations, product
def near():
 G=[[0]*39 for _ in range(39)]
 def add(i,j):G[i][j]=G[j][i]=1
 for i,j in combinations(range(3),2):add(i,j)
 for c in range(3):
  for j in range(12):
   v=3+12*c+j;add(c,v);add(v,3+12*((c+1)%3)+j)
   if not j%2:add(v,v+1)
 return G
def flag(A):
 t=[r[:] for r in A];n=len(t);p=[];d=1
 for i in range(n):
  k=t[i][i];assert k>=0
  if k==0:
   assert not any(t[i][i+1:]);continue
  for j in range(i+1,n):
   for l in range(j,n):
    a=t[j][l]*k-t[j][i]*t[i][l];assert a%d==0;t[j][l]=t[l][j]=a//d
  d=k;p.append(i)
 return p
def solve(A,b):
 n=len(A);t=[[F(q) for q in row]+[F(v)] for row,v in zip(A,b)]
 for i in range(n):
  assert t[i][i];pivot=t[i][i];t[i]=[x/pivot for x in t[i]]
  for j in range(n):
   if j!=i and t[j][i]:v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],t[i])]
 return [q[-1] for q in t]
def sites(w):return {3+12*(v//2)+2*i+v%2 for i,v in enumerate(w)}
x=[0,0,2,2,4,4];X=sites(x);A=near()
for sign,diag,e,one,scale,den,r in [('negative',27,-9,1,60,9,31),('positive',44,11,-2,40,11,36)]:
 G=[[diag*(i==j)+e*A[i][j]+one for j in range(39)] for i in range(39)]
 p=flag(G);assert len(p)==r;alpha=solve([[G[i][j] for j in p] for i in p],[one+e*(i in X) for i in p])
 # A site pairing is determined on all 39 old rows, not just the pivots.
 for j in range(39):assert sum(v*G[i][j] for i,v in zip(p,alpha))==one+e*(j in X)
 a=sum(alpha)*one;dct={i:v*e for i,v in zip(p,alpha)};count=0
 for col in product(range(3),repeat=6):
  if any(col.count(k)!=2 for k in range(3)):continue
  for bits in product(range(2),repeat=6):
   y=tuple(2*k+s for k,s in zip(col,bits));Y=sites(y);b=a+sum(dct.get(i,0) for i in Y)
   ds=[(-1)**((v^t)&1) for v,t in zip(x,y)];same=[v//2==t//2 for v,t in zip(x,y)];D=sum(ds);E=sum(same);T=sum(u*v for u,v in zip(ds,same));count+=1
   for f,delta in [(0,0),(1,0)]+([(0,1)] if y==tuple(x) else []):
    score=180*delta-60*f+25-3*D-10*E-6*T if sign=='negative' else 160*delta+40*f+2+2*D-5*E-10*T
    assert scale*(diag*delta+e*f+one-b)==den*score
 assert count==5760;print(sign,'old rank',r,'exact ordered row types',count,'including both adjacency choices and diagonal')
