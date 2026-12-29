"""Small checks for finite local signs, the exact convex test and charge arithmetic."""
from itertools import combinations, product
from math import comb
from collections import Counter
def g(n,m):
 a,b=divmod(m,n);return n*comb(a,2)+b*a
arr=Counter(); domains=0
for r in range(8):
 vals=[]
 for a,b,c,d in product(range(3),range(5),range(5),range(3)):
  z=a,b,c,d
  if min(a,d)<r-5 or max(z)>r:continue
  lines=(a+b,c+d,a+c,b+d);L=sum(z)
  val=g(10,2*r)+sum(comb(j,2)for j in z)+sum(g(4,2*r-i)for i in lines)+g(22+r,4*r+L)
  assert 2*r+L+sum(2*r-i for i in lines)+4*r+L==14*r
  vals.append(val);domains+=1
 arr[r]=min(vals)
 if r==7:assert len(vals)==25 and min(vals)==45>r*(r-1)
assert list(arr.values())==[0,0,0,0,4,13,26,45]
def word(a,b):
 return tuple(int(i in (a,b))-int(i in (a^1,b^1))for i in range(14))
def neg(x):return tuple(-t for t in x)
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
dirs=[(p,q)for p,q in combinations(range(14),2)if p//2!=q//2]
rep=sorted(set(min(word(p,q),neg(word(p,q)))for p,q in dirs))
cases=Counter()
for x,y in combinations(rep,2):
 cells=lambda z:{i//2 for i,b in enumerate(z)if b}
 shared=len(cells(x)&cells(y))
 def red(z):return sum(i==2 for i in z),sum(i==-2 for i in z)
 sig=sorted(map(red,(minus(x,y),minus(x,neg(y)))))
 assert sig=={0:[(0,0),(0,0)],1:[(0,0),(1,1)],2:[(1,1),(1,1)]}[shared]
 cases[shared]+=1
assert len(rep)==42 and sum(cases.values())==comb(42,2)
for t in range(14,30):
 s=11; K=99+2*s*s-25*s;dot=-22+7-3*s+3*s
 J=104-2*t+K+4*dot
 assert K==66 and dot==-15 and J==110-2*t and J+36-2*(2*(7+2*6))==70-2*t<44
for r in range(7):
 R=46+2*r;assert 52-R//2==29-r
 allowed=[j for j in range(9,23)if j not in (12,13)]
 vals=[(s,t)for s in allowed for t in allowed if s<=t and s+t==29-r]
 if r>=2:assert all(9<=s<=11 for s,t in vals)
 if r==6:assert vals==[(9,14)]
# On a candidate source at a different root all opposite corners are 0 away
# from one's own roots (far all nonpositive). Recheck all four one-site tables.
for b,bs,d,ds in product((-1,0),repeat=4):
 if b+bs==d+ds:
  assert not (b-d and b-ds)
for w in (-1,1):
 for b,bs,d,ds in [(w,-w,0,0),(0,0,w,-w)]:
  assert abs(b-d)==abs(b-ds)==1
  assert (b-d)*(b-ds)==(1 if b else -1)
for s in (10,11):
 cost=36+2*s-2*14
 assert cost in (28,30) and cost+23-2*(14+4)<21 and cost+23+2*(-14+4)<=33
print('PASS link pairs',sorted(cases.items()),'convex states',domains,'minima',list(arr.values()),'eight cross sites; same-root exclusions and short-axis resource bounds')
