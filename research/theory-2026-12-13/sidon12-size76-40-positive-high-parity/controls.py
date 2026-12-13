"""All local Hadamard choices; a rank-six model for the affine weight calculation."""
from collections import Counter
from itertools import product
from math import prod

def ch(t,x):
    return 1-2*((x&t).bit_count()%2)
def had(a):
    return tuple(sum(ch(i,t)*v for t,v in enumerate(a))for i in range(4))

def common(a):
    assert all(x%2==0 for x in a)
    assert len(set(x%4 for x in a))==1
    return (a[0]//2)%2

def parity(v):
    z=[x%2 for x in v]
    w=sum(z)
    assert w in (1,3)
    p=sum(z[i]*z[j]for i in range(4)for j in range(i))%2
    assert all((z[i]^((z[i]^z[j])&(z[i]^z[k])))==p
               for i,j,k in product(range(4),repeat=3)if len({i,j,k})==3)
    return p

admitted=Counter()
for a in product((-3,-1,1,3),repeat=4):
    k=sum(abs(x)==3 for x in a)
    b=had(a)
    if any(x%4 for x in b):continue
    v=[x//4 for x in b]
    assert sum(x*x for x in v)==1+2*k
    assert parity(v)==k%2
    admitted[k]+=1
    for signs in product((-1,1),repeat=4):
        u=[2*s if abs(x)==1 else 0 for x,s in zip(a,signs)]
        assert common(had(u))==k%2
print('integral V rows by k',sorted(admitted.items()))
for u in product((-1,1),repeat=4):
    assert common(had(u))==int(prod(u)==-1)
print('s negative rows',16)
S=[(-1)**sum((x>>i&3)==3 for i in (0,2,4))for x in range(64)]
assert sum(S)==8
assert all(abs(sum(ch(t,x)*s for x,s in enumerate(S)))==8 for t in range(64))
weights=Counter()
for t in range(64):
    for a in range(2):
        weights[sum(1 for x,s in enumerate(S)if s==1 and ch(t,x)*(-1)**a==-1)]+=1
assert weights=={0:1,16:63,20:63,36:1}
print('affine functions by selected count',sorted(weights.items()))

# Check the signed half-space Parseval count on individual artificial cells.
# Each example has six entries, so on L=1 the allowed magnitudes hold automatically.
from functools import reduce
from operator import xor
from itertools import combinations
for last,flip in [(15,0),(15,1),(14,0),(14,1),(16,0)]:
    points=[0,1,2,4,8,last]
    signs=[1,1,1,1,1,1-2*flip]
    T=reduce(xor,points)
    c=sum(signs)//2%2
    def m(t):
        return sum(signs[i]*signs[j]for i,j in combinations(range(6),2)if points[i]^points[j]==t)
    target=0
    A=0
    for t in range(64):
        val=sum(e*ch(x,t)for e,x in zip(signs,points))
        l=(c+(t&T).bit_count())%2
        assert val//2%2==l
        if l:
            assert abs(val)in (2,6)
            A+=abs(val)==6
    if T:target=len(points)+2*m(0)-2*(-1)**c*m(T)-4
    elif c:target=2*(len(points)+2*m(0)-4)
    assert A==target and A%2==0
    print('local',last,flip,'slope',T,'c',c,'A',A)

