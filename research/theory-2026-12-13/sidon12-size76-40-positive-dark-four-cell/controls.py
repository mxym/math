"""Literal controls for the six-dimensional quotient equations."""
from itertools import combinations,product
from collections import Counter
from functools import reduce
from operator import xor

def chi(t,x):
    return 1-2*((t&x).bit_count()%2)
def F(S):
    return [sum(chi(t,x)for x in S)for t in range(64)]
def span(S):
    a={0}
    for h in S:a|={x^h for x in a}
    return a

P=[0,1,2,3,16,20,24,28,32,37,42,47]
a=F(P)
assert not reduce(xor,P) and len(span(P))==64
assert Counter(map(abs,a))=={0:24,4:39,12:1}
g=[(x//4)%2 for x in a]
M=[sum(((g[0]^g[1<<i]^g[1<<j]^g[(1<<i)^(1<<j)])<<i)for i in range(6))for j in range(6)]
assert len(span(M))==16
planes=[t for t in combinations(P,4)if not reduce(xor,t)]
assert sorted(sum(planes,()))==sorted(P)
assert len(planes)==3
triples=Counter(x^y^z for x,y,z in product(P,repeat=3))
assert all(triples[x]==16*int(x in P)+24 for x in range(64))
D=[mask for mask in range(4096)if mask.bit_count()%2==0 and not reduce(xor,(x for i,x in enumerate(P)if mask>>i&1),0)]
assert Counter(d.bit_count()for d in D)=={0:1,4:3,6:24,8:3,12:1}
print('representative',P)
print('planes',planes,'rank',len(span(M)).bit_length()-1,'weights',sorted(Counter(x.bit_count()for x in D).items()))
# Nonprincipal values in the three other cells are 0,±4. Test the full four-character map.
raw=Counter()
for a,b,c in product((-4,0,4),repeat=3):
    y=[a,b,c,4]
    z=[sum(v*chi(t,i)for i,v in enumerate(y))for t in range(4)]
    if all(v in (-8,0,8)for v in z):
        n=sum(v!=0 for v in y[:3])
        assert n in (1,3) and (not a*b*c or a*b*c==-64)
        raw[n]+=1
assert raw=={1:6,3:4}
assert 3*40==64+2*28 and 12**3-27*4**3==0
print('allowed nonprincipal triples by bright count',sorted(raw.items()))

