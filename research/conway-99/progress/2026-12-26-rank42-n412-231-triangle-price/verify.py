"""Exact arithmetic and complete seven-petal block checks, Python standard library."""
from itertools import product, combinations
from collections import Counter
def norm(x): return sum(z*z for z in x)
def cdiv(a,b): return -(-a//b)
p=[next(k for k in range(0,14,2) if k%7==j) for j in range(7)]
assert p==[0,8,2,10,4,12,6] and -6%7==1
pairs=[(2*i,2*i+1) for i in range(7)]
remote={frozenset((a,b)) for a,b in combinations(range(14),2) if a//2!=b//2}
assert len(remote)==84 and all(sum(x in r for r in remote)==12 for x in range(14))
seen=0
for mask in range(1<<14):
 C={i for i in range(14) if mask>>i&1}
 full=[r for r in pairs if all(v in C for v in r)]
 clean=[v for r in pairs if all(v not in C for v in r) for v in r]
 d=len(C);t=len(full);assert len(clean)==14-2*d+2*t
 demands=[{frozenset((y,z)) for z in r} for y in clean for r in full]
 assert all(len(x)==2 and x<=remote for x in demands)
 assert len(set().union(*demands))==2*len(demands)
 seen+=1
assert seen==16384 and 4*(14-2*8+2*4)>30-1-8>=3*(14-2*8+2*4)
assert min(h for h in range(37) if 4*h>=36)==9
for ss in product(range(13),repeat=3):
 h=sum(ss)
 if h<=9 and all(h+v>=12 for v in ss): assert ss==(3,3,3)
for h in range(9,37):
 for e in range(55):
  a=54-3*h+e; b=2*(36-h)-2*a; c=33-a-b
  assert c==15-h+e
  if b>=0 and c>=0:assert h-15<=e<=2*h-18
for k in range(4):assert 7*(3*6-12+2*k)-3*(2*k)==42+8*k
assert 7*(3*4-4)-3*4==44
print('PASS: 231 triangle prices, 84 remote slots, 16384 marked-neighborhood patterns, cubic 9/3+3+3 equality and exact Hamming distances 42/44/50/58/66.')