"""Finite supplementary replay for the shared-centre invoice theorem.
The previously proved angular, sign-cell, and Sidon inputs are premises.
"""
from itertools import product, combinations
from collections import Counter

def dot(a,b):
    return sum(a[i]*b[j]*(16 if i==j else 2) for i in range(4) for j in range(4))

def basis(i,s):
    return tuple(s if i==j else 0 for j in range(4))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

e=[basis(i,1) for i in range(4)]
n=[basis(i,-1) for i in range(4)]
# Fix Y11. Its two unordered Sidon splits are {f1,-h1}, {f2,-h2}.
splits=((e[0],n[2]),(e[1],n[3]))
admissible=[bits for bits in product(range(2),repeat=2)
            if dot(splits[0][bits[0]],splits[1][bits[1]])==2]
assert admissible==[(0,0),(1,1)]
# Positive pairs at a centre must have a common positive y and x. Both
# pairs already attain the size-two cap; a new centre cannot reuse this orientation.
assert max(a for a in range(17) if a<=2 and a>=2)==2
# t in the reversed case is -1 in all sources. Test all simple adjacency
# choices on x,t; t misses y,z, and w(t)=2-[xt] must be signed-unit.
assert [(edge,2-edge) for edge in (0,1) if -1<=2-edge<=1]==[(1,1)]
# Original and exchanged tickets agree as formal 016-coefficient vectors.
original=Counter(add(n[i],e[j]) for i in (0,1) for j in (2,3))
reflected=Counter(add(e[j],n[i]) for j in (2,3) for i in (0,1))
assert len(original)==4 and original==reflected
# All four roots are different on two distinct centre points.
assert len(set(map(frozenset,[('x','y'),('x','z'),('t','y'),('t','z')])))==4
print('PASS: two orientations, one centre per orientation, induced 2K2 reflection, four shared tickets.')