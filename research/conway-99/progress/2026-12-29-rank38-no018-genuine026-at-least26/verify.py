"""Exact six-source rectangles. No input/enumeration table is trusted."""
from itertools import combinations,product
from collections import Counter
from math import comb
if not __debug__:raise RuntimeError('assertions required')
values=(-4,-2,-1,1,2,4)
assert {tuple(sorted(t))for t in product(values,repeat=3)if sum(t)==10}=={(2,4,4)}
assert {tuple(sorted(t))for t in product(values,repeat=3)if sum(t)==8}=={(2,2,4)}
C=range(6);pairs=list(combinations(C,2))
blocks=[]
for val in combinations(range(9),4):
 M=[[int(3*i+j in val)for j in range(3)]for i in range(3)]
 if list(map(sum,M))==list(map(sum,zip(*M)))==[2,1,1]:blocks.append(M)
hist=Counter()
for M in blocks:
 triples={frozenset(range(3)),frozenset(range(3,6))}
 for g,B in enumerate((M,list(zip(*M)))):
  for i,j in combinations(range(3),2):
   for l in range(3):
    if int(i==1)+B[i][l]+B[j][l]==1:
     triples.add(frozenset((3*g+i,3*g+j,3*(1-g)+l)))
 assert all(frozenset(C)-t in triples for t in triples)
 s=len(triples)//2;assert [sum(i in t for t in triples)for i in C]==[s]*6
 for n in range(1,7):
  if any(all(any(x in t and y in t for x,y in sel)for t in triples)for sel in combinations(pairs,n)):break
 else:raise AssertionError
 assert n==s-3;hist[s,n]+=1
assert hist=={(6,3):4,(9,6):1}
def beta(n,k):q,s=divmod(n,k);return k*comb(q,2)+s*q
def packcap(r):
 return max([0]+[k for k in range(1,r+1)if k==1 or 1+((5*comb(k,2)+(k//2)-1)//(k//2))<=r])
assert [(r,packcap(r))for r in [0,1,5,6,10,11,15,16,25,26]]==[(0,0),(1,1),(5,1),(6,2),(10,2),(11,2),(15,2),(16,4),(25,4),(26,6)]
kept=[]
for f in range(56):
 for t in range(1,26):
  if 1801*t+13104*f<399873:continue
  if f>=14 and t<min(2*(f-14),beta(f,13)):continue
  # A clean 14 would cost too much throughout this part of the box.
  assert 2*(f-14)>t
  rmax=t-beta(f,13)
  assert 0<=rmax<=15
  if t>=beta(f,10):kept.append((f,t))
assert not kept
print('PASS five heavy matrices; six/nine receipt clusters 4/1; exact three/six edge hitting; distinct matching prices; all F=0..55 and 1<=T<=25 impossible')
