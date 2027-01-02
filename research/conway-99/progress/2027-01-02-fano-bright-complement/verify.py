from fractions import Fraction as F
from itertools import combinations
from collections import Counter
N=7
A=[[int(i//N!=j//N and ((max(i,j)-N-min(i,j))%N in (0,1,2,4)))for j in range(14)]for i in range(14)]
sig=[1]*7+[-1]*7
assert all(sum(r)==4 for r in A)
assert all(sum(x*y for x,y in zip(A[i],A[j]))==2 for s in (range(7),range(7,14))for i,j in combinations(s,2))
# Check polynomial identities modulo t²=2 in the U subspace without square roots.
def mul(a,b):return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def add(*v):return tuple(map(sum,zip(*v)))
def sm(x,v):return tuple(x*g for g in v)
c=(10,-1);q=mul((0,1),c);e=(-1,-1)
assert add((63,0),sm(-21,e),sm(-9,c),sm(-3,q))==(0,0)
assert add((112,0),sm(28,e),sm(-8,c),sm(2,q))==(0,0)
for j,e,c,q,l in [(70,9,20,80,42),(0,-1,0,0,12)]:
 assert 63-21*e+12*j-9*c-3*q-7*l==112+28*e-j-8*c+2*q-7*l==0
assert [(63-21*e,112+28*e)for e in (-4,3)]==[(147,0),(0,196)]
assert 9-12-14-4*16+3*27==0 and 16+27==43
ct=Counter()
for p in combinations(range(7),2):
 for m in combinations(range(7,14),2):
  x=[(i in p)-(i in m)for i in range(14)];edges=sum(A[i][j]for i in p for j in m)
  if edges!=3:continue
  cost=3*sum(z*z for z in x)+sum(x[i]*x[j]*A[i][j]for i in range(14)for j in range(14))+F(2*sum(xi*si for xi,si in zip(x,sig))**2,14)
  ct[cost]+=1
assert ct=={F(58,7):168} and 16-F(58,7)-F(14,3)==F(64,21)
print('PASS. Bright ranks 16/27; all 168 mixed P4 masks on Fano give residual 64/21.')
