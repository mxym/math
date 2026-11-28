"""Exact projective matrix closure and three Grassmann fixtures."""
from collections import Counter, deque
from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import gcd

I = (1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1)
X = (1,-1,0,0, 1,1,0,0, 0,0,1,-1, 0,0,1,1)
Y = (1,0,-1,0, 0,1,0,1, 1,0,1,0, 0,-1,0,1)
J = (1,0,0,0, 0,-1,0,0, 0,0,-1,0, 0,0,0,-1)
pairs = tuple(combinations(range(4), 2))
a = (1,2,3,5)
u = (1,0,1,2)
v = (0,1,3,7)

def prim(xs):
    xs = tuple(xs)
    d = reduce(gcd, xs, 0)
    d *= 1 if next(x for x in xs if x)>0 else -1
    return tuple(x//d for x in xs)

def product(A, B):
    return tuple(sum(A[4*i+k]*B[4*k+j] for k in range(4))
                 for i in range(4) for j in range(4))

def rows(A):
    return tuple(A[j:j+4] for j in range(0,16,4))

def determinant(M):
    if not M:
        return 1
    return sum((-1)**j*M[0][j]*determinant(tuple(r[:j]+r[j+1:] for r in M[1:]))
               for j in range(len(M)))

def mv(M, a):
    return prim(sum(x*y for x,y in zip(r,a)) for r in M)

def wedge(u, v):
    return prim(u[i]*v[j]-u[j]*v[i] for i,j in pairs)

def ext(A):
    return tuple(tuple(A[4*i+k]*A[4*j+l]-A[4*j+k]*A[4*i+l]
                       for k,l in pairs) for i,j in pairs)

def cofactor(A):
    M = rows(A)
    return tuple(tuple((-1)**(i+j)*determinant(
                 tuple(row[:j]+row[j+1:] for k,row in enumerate(M) if i!=k))
                 for j in range(4)) for i in range(4))

def orbit(start, gens, act):
    seen = {start}
    queue = deque([start])
    while queue:
        w = queue.popleft()
        for g in gens:
            x = act(g,w)
            if x not in seen:
                queue.append(x)
                seen.add(x)
    return seen

def rank(vectors):
    basis = {}
    for row in vectors:
        w = [Fraction(value) for value in row]
        for i,z in sorted(basis.items()):
            w = [x-w[i]*y for x,y in zip(w,z)]
        i = next((i for i,x in enumerate(w) if x),None)
        if i is not None:
            basis[i] = [x/w[i] for x in w]
    return len(basis)

gens = (X,Y,J)
group = orbit(I, gens, lambda g,A:prim(product(g,A)))
orient = Counter(determinant(rows(g))>0 for g in group)
assert len(group)==1152 and orient==Counter({True:576,False:576})
print("matrix projective closure: 1152; orientation split: 576/576")
line = orbit(a, tuple(rows(g) for g in gens), mv)
plane = orbit(wedge(u,v), tuple(ext(g) for g in gens), mv)
dual = orbit(a, tuple(cofactor(g) for g in gens), mv)
assert (len(line),len(plane),len(dual))==(1152,)*3 and rank(plane)==6
print("matrix full orbit sizes: 1152/1152/1152; Pluecker span: 6")
pos = tuple(g for g in group if determinant(rows(g))>0)
assert len({mv(rows(g),a) for g in pos})==576
assert len({mv(ext(g),wedge(u,v)) for g in pos})==576
assert len({mv(cofactor(g),a) for g in pos})==576
print("matrix positive orbit sizes: 576/576/576")

def order(A):
    R = A
    for n in range(1,13):
        if R==I:
            return n
        R = prim(product(A,R))
    raise AssertionError(A)

orders = Counter(map(order,group))
assert orders=={1:1,2:123,3:80,4:372,6:336,8:144,12:96}
assert product(product(X,X),product(X,X)) == tuple(-4*x for x in I)
print("matrix projective order counts: 1:1 2:123 3:80 4:372 6:336 8:144 12:96")
