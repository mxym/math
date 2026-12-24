"""Arithmetic replay for the nonvisible 020 split census. No dependencies."""
from itertools import combinations, product
from math import comb

def mod(x):return tuple(a%7 for a in x)
def scale(x,t):return mod([a*t for a in x])
def plus(x,y):return mod([a+b for a,b in zip(x,y)])
def proj(x):
 for a in x:
  if a%7:return scale(x,pow(a%7,-1,7))
 return x
def q(v):a,b,c,d=v;return (a*d-b*c)%7
pts=sorted(set(proj(x)for x in product(range(7),repeat=4)if any(x)and not q(x)))
assert len(pts)==64
lines=set()
for x,y in combinations(pts,2):
 if q(plus(x,y)):continue
 L=frozenset([y]+[proj(plus(x,scale(y,i)))for i in range(7)])
 assert len(L)==8 and not set(L)-set(pts)
 lines.add(L)
assert len(lines)==16
assert {sum(x in L for L in lines)for x in pts}=={2}
assert {sum(P<=L for L in lines)for P in lines}=={1}

# Adjacent scalar labels yield real dot+1 and no other sum/difference gives a 024.
mv=[d for d in range(-15,16)if all(abs(5+sg*d)<=10 and abs(5+sg*d)not in(5,10)for sg in(-1,1))]
assert mv==[-4,-3,-2,-1,1,2,3,4]
for delta,expected in enumerate([[-1],[1],[],[-4,3]]):
 assert [u for u in mv if (2*(13-u)-24*delta**2)%7==0]==expected
for mask in range(1<<7):
 S={i for i in range(7)if mask>>i&1}
 if any((x+2)%7 in S for x in S):continue
 assert len(S)<=3 and sum((x+1)%7 in S for x in S)<=1

# All possible parallel-double-line coverings of three/four distinct points;
# for k>=5 two different directions cannot both work, as their four line
# intersections contain at most four points.
A=(0,0);B=(1,0);C=(0,1)
dirs=[(1,i)for i in range(7)]+[(0,1)]
def good(S):
 return set(n for n in dirs if len({sum(a*b for a,b in zip(n,p))%7 for p in S})==2)
assert len(good((A,B,C)))==3
assert max(len(good((A,B,C,D)))for D in product(range(7),repeat=2)if D not in(A,B,C))==2
for n1,n2 in combinations(dirs,2):
 assert len({(sum(a*b for a,b in zip(n1,p))%7,sum(a*b for a,b in zip(n2,p))%7)for p in product(range(7),repeat=2)})==49

g=(16,2,1)
for e0,e,number,expected in [(0,0,0,0),(0,1,1,14),(1,1,0,0),(1,2,3,3),(2,2,0,0)]:
 assert (g[e0]-g[e])*number==expected
# d <= 1 + C(d,2) for every incident multiplicity.
assert all(n<=1+comb(n,2)for n in range(100))
print("PASS: 64 projective points, 16 generators, incidence 16/2/1; all 128 residue bucket masks, triangle/four-point strip bounds 3/2, rank-two intersection bound 4.")
