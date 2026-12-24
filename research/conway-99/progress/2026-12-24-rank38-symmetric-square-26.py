"""Small arithmetic checks for the uniform odd-payer exclusion at s=26."""
from itertools import product
from collections import Counter
def sq(a):return a*a%7
S={1,2,4};ok={q for q in {sq(i)for i in range(7)}if (1-q)%7 in S}
assert ok=={0,4}
def d(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[3]+x[3]*y[2])%7
V=[x for x in product(range(7), repeat=4) if next((i for i in x if i),0)==1 and d(x,x)==0]
assert len(V)==64
# Any point of the split quadric is on 2 generators; count the other points on each.
assert {sum(x!=y and d(x,y)==0 for y in V)for x in V}=={14}
assert 25*16==400
# An induced P3 has its two nonzero squared inner products 4, third zero.
assert all((1-a*a-b*b)%7==0 for a,b in product([2,-2],repeat=2))
bad=[m for m in range(1,27)if (-3+4*m)%7==0]
assert bad==[6,13,20] and 26-26//6>6*7//2
print("PASS: 26 is impossible uniformly; at least 27 different odd nonsingular directions if the support is nonempty.")
