"""All arithmetic is integer; no imports outside Python's standard library."""
from itertools import permutations,product
from math import prod, comb
from collections import Counter
K=((1,2,0,-2),(2,1,2,0),(0,2,1,2),(-2,0,2,1))
def det(A):
 n=len(A);return sum((-1)**sum(p[i]>p[j]for i in range(n)for j in range(i+1,n))*prod(A[i][p[i]]for i in range(n))for p in permutations(range(n)))
def adj(A):
 n=len(A);return [[(-1)**(i+j)*det([[A[l][h]for h in range(n)if h!=i]for l in range(n)if l!=j])for j in range(n)]for i in range(n)]
def compositions(p):
 for a in range(p+1):
  for b in range(p-a+1):
   for c in range(p-a-b+1):yield(a,b,c,p-a-b-c)
nc=0;ns=0;dets=[]
for p in range(1,15):
 for n in compositions(p):
  M=[[14*(i==j)+K[i][j]*n[j]for j in range(4)]for i in range(4)];d=det(M);assert d>0
  if p==14:dets.append(d);continue
  if p!=13:continue
  nc+=1;L=adj(M);J=[[sum(L[i][k]*K[k][j] for k in range(4))for j in range(4)]for i in range(4)]
  assert all(J[i][j]==J[j][i]for i in range(4)for j in range(4))
  for y in product(*(range(-v,v+1,2)for v in n)):
   ns+=1
   assert 15*sum(y[i]*J[i][j]*y[j]for i in range(4)for j in range(4))!=13*d
assert nc==560 and len(dets)==680 and min(dets)==42140 and ns==comb(20,7)
# Stand-alone validation of both possible lifts of three two-point label fibers.
for parity in [0,1]:
 A=[set()for _ in range(6)]
 def edge(i,j):A[i].add(j);A[j].add(i)
 for i in [0,2,4]:edge(i,i+1)
 for t in range(2):edge(t,2+t);edge(2+t,4+t);edge(t,4+(t^parity))
 t=sum(sum(len(A[i]&A[j])for j in A[i])for i in range(6))//6
 assert (t,max(len(a&b)for i,a in enumerate(A)for b in A[i+1:]))==[(2,2),(0,3)][parity]
print('PASS triangle neighborhood nullity, prism/grid inverse, 14-pair Gram and 13-pair constant-projector obstruction:',nc,ns,min(dets))
