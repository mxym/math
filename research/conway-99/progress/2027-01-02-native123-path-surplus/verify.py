"""Exact local finite checks, followed by a pinned upstream integer boundary replay."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from hashlib import sha256
from math import comb
import sys, runpy
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert sha256(p.read_bytes()).hexdigest()=='b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'
g=runpy.run_path(str(p))

# On six positive sites, adjacent negative mates have three neighbors each
# and at most one common neighbor. No pair of positives misses both triples.
triples=list(map(set,combinations(range(6),3)))
checks=0
for a in triples:
 for b in triples:
  if len(a&b)>1:continue
  for q in combinations(range(6),2):
   assert (a|b)&set(q);checks+=1
assert checks==3000
# A second center cannot meet all of a three-vertex path, by lambda=1.
for s in range(8):
 N={k for k in range(3) if s>>k&1}
 if 1 in N and len(N&{0,2})>1: continue
 assert len(N)<=2
# Inventories per no-positive-double parent after reserving one receipt
# for a genuine, seven-positive parent.
for n in (6,7):
 for e in range(4):
  for j in (0,1):
   if j and e!=2:continue
   isol=n-2*e+j; base=n-6
   assert isol-base>=3*j and 3-e>=j
# Retain the previous safe leaf-pair reuse floor (a-2)/2, now use three
# representations for the distance-two difference. No realizability asserted.
def cap(a):
 if a<4:return 0
 r=(a-2)//2
 return max(b for b in range(comb(a,2)//3+1) if
  3*b<=comb(a,2)-2*a+9 and 3*b<=3*a*a//8 and
  9*b+(2*b+2)//3+4*((b+r-1)//r)+2*(a%3!=0)<=a*(a+1))
caps=[cap(a) for a in range(4,16)]
assert caps==[1,2,3,4,6,8,9,12,14,16,19,23]

def zero_survives(n,f):
 for row in g['rows'](n,f):
  _,_,_,delta,d,M,a,q,genuine,c,old,low,_=row
  new=min(old,cap(a))
  if max(genuine,low)<=2*new+genuine+min(delta-M,2*(d-c)):
   return True
 return False

old_zero=[704,701,699,697,694,692,690,687,685]
zero=[next(n for n in range(k,k+5) if zero_survives(n,f)) for f,k in enumerate(old_zero)]
assert zero==[704,701,699,697,695,692,690,687,685]
def ceil(z):return -((-z.numerator)//z.denominator)
def one(n,f):
 y=2-2*f;budget=21700*n-14992136-25064*y
 if budget<188137+4753*27+294*36:return False
 v=(1,0,0,0,2*f-6,n-695,27)
 lo,hi=[s*sum(x*y for x,y in zip(r,v)) for s,r in zip((1,-1),g['forms'])]
 return ceil(lo)<=hi.numerator//hi.denominator
# Below the claimed T>0 threshold, T>=2 or H>=1 alone exceeds this budget.
positive=[]
for f in range(9):
 n=next(n for n in range(670,735) if one(n,f))
 assert 21700*n-14992136-25064*(2-2*f)<min(2*188137,1764172)
 positive.append(n)
assert positive==[709,707,704,702,700,697,695,693,690]
assert all(u>v for u,v in zip(positive,zero))
print('Negative-mate endpoint tests',checks,'; native P3 bank L >= 4(9T-5E), Delta >= ceil(3(9T-5E)/2).')
print('T=1 path surplus = at least 27; minimum joint charge',188137+4753*27+294*36)
print('Distance-two caps (a=4..15)',caps)
print('T positive N floors',positive)
print('Unconditional N floors F=0..8',zero)

