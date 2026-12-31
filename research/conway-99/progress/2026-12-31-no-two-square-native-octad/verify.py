"""Check the population inputs and the parity argument, using four times Q."""
from collections import Counter
from itertools import combinations, product

assert __debug__
# Only the population from the cited two-square theorem is imported as data.
T = [85, 90, 165, 170]*3
S = [53, 83, 92, 106, 154, 166, 169, 197]
D = [(1<<i)|(1<<j) for i in range(4) for j in range(4,8) for _ in range(3)]
E = [0]*31
P = T+S+D+E
assert len(P)==99 and len(D)==48 and len(set(S))==8
for i in range(8):
    assert sum(m>>i&1 for m in P)==22
    for j in range(i):
        t=sum((m>>i&1)*(m>>j&1) for m in P)
        assert t==(1 if i//4==j//4 and (i-j)%2 else 8)

def signs(m):
    return tuple({5:1,10:-1}.get(x,0) for x in (m&15,m>>4))
assert Counter(map(signs,T))=={s:3 for s in product((-1,1),repeat=2)}
assert Counter(map(signs,S))=={(1,0):2,(-1,0):2,(0,1):2,(0,-1):2}
for m in S+T:
    assert (m&15).bit_count()==(m>>4).bit_count()==2
for x,y in combinations(S+T,2):
    if x&y==0:
        assert x in T and y in T and signs(x)==tuple(-z for z in signs(y))
for m in set(D):
    for i in (0,1):
        assert {signs(x)[i] for x in S+T if not x&m}-{0} in ({1},{-1})
for i in (0,1):
    f=[signs(x)[i] for x in T]+[2*signs(x)[i] for x in S]
    assert sum(f)==0 and sum(t*t for t in f)==28

for t in range(13):
    assert 2*(t%2)+2*(t-3)**2-2>=0
    for a,b in product(range(5),repeat=2):
        q4=(t+2*a)**2+(t+2*b)**2+2*(t-3)**2-2
        gap=q4-8-8*(a+b)
        assert gap==(2*a-2+t)**2+(2*b-2+t)**2+2*(t-1)**2-2>=0
for m in range(19):
    for W in range(109):
        q4=2*(12*28+2*m-W)+2*(12*12+2*12**2-2*m-W)-12*(14*12-2*m)+16*79
        assert q4==4*(220-(W-3*2*m+2*12))
assert all((d-1)*(d-2)>=0 for d in range(4))
assert 2*len(D)+2*(4*4//2)*len(S)==224>220
print("PASS: two-square population, parity, and 224 > 220")
