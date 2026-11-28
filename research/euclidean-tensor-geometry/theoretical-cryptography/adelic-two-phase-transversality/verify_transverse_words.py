"""Exact word comparisons for the noncommuting transverse fixture."""
from fractions import Fraction as Q
from itertools import product
from random import Random

V=lambda x,y:(Q(x),Q(y))
A=((Q(1,2),Q(0)),(Q(0),Q(2)))
B=((Q(3),Q(-8,3)),(Q(0),Q(1,3)))
I=((Q(1),Q(0)),(Q(0),Q(1)))
D=[V(0,0),V(1,0),V(-1,0),V(0,1),V(0,-1)]
def ax(M,x,r):
    return tuple(sum(a*b for a,b in zip(row,x))+u for row,u in zip(M,r))
def run(M,ds,x=None):
    if x is None:x=V(0,0)
    for d in ds:x=ax(M,x,d)
    return x
LEFT={V(x,y) for x in range(-1,2) for y in range(-2,3)}
RIGHT={V(y,y) for y in range(-3,4)}
words=zeros=0
for n in range(1,7):
    for m in range(n):
        phases=(A,)*m+(I,)+(B,)*(n-m-1)
        for ds in product(D,repeat=n):
            x=V(0,0); y=x
            for k,(T,d) in enumerate(zip(phases,ds)):
                x=ax(T,x,d)
                if y is not None:
                    y=ax(T,y,d)
                    if y not in (LEFT if k<m else RIGHT):y=None
            assert (x==V(0,0))==(y==V(0,0))
            words+=1;zeros+=x==V(0,0)
# Removing the off-diagonal preserves every diagonal sign but aligns the two
# real lines. Binary generation then inverse ternary elimination suffices.
B0=((Q(3),Q(0)),(Q(0),Q(1,3)))
def expand2(x):
    return [V(0,int(b)) for b in bin(x)[2:]]
def erase3(x):
    A=[]
    while x:
        x,r=divmod(x,3);A.append(V(0,-Q(r,3)))
    return A
pairs=[]
rng=Random(981257)
for x in [1,2,4]+rng.sample(range(8,100000),92):
    p=expand2(x);s=erase3(x)
    assert run(A,p)==V(0,x) and run(B0,s,V(0,x))==V(0,0)
    pairs.append((x,p,s))
tests=0
for x,p,s in pairs:
    for y,_,_ in pairs:
        assert (run(B0,s,V(0,y))==V(0,0))==(x==y)
        tests+=1
# Longer exact phase exponents on the transverse matrices: initial states
# below bridge bound, and each matching control stays in the proven box.
for k in range(1,41):
    p=list(product(D,repeat=1))[k%len(D)] + (D[0],)*(k-1)
    q=(D[0],)*(k-1)+(D[-1],)
    x=run(A,p);post=ax(I,x,D[0]);y=run(B,q,post)
    if y==V(0,0):assert x in LEFT and post in RIGHT
print("two-phase exact word/box comparisons:",words,"; exact zeros:",zeros)
print("aligned-diagonal carries:",len(pairs),"; right-language comparisons:",tests)
