#!/usr/bin/env python3
"""Exact finite quotient checks for the standard dyadic Hermitian host."""
from itertools import product, combinations
from random import Random


class Cyclotomic:
    def __init__(self,d):
        self.d = d
        self.one = (1,)+(0,)*(d-1)
        self.zero = (0,)*d
        self.z = (0,1)+(0,)*(d-2)
        self.P = self.sub(self.one,self.z)
        self.p = self.norm(self.P)

    def add(self,x,y):
        return tuple(a+b for a,b in zip(x,y))

    def scale(self,c,x):
        return tuple(c*a for a in x)

    def sub(self,x,y):
        return self.add(x,self.scale(-1,y))

    def mul(self,x,y):
        d = self.d
        out = [0]*d
        for i,a in enumerate(x):
            for j,b in enumerate(y):
                n = i+j
                out[n%d] += (-1)**(n//d)*a*b
        return tuple(out)

    def conj(self,x):
        return x[:1]+tuple(-x[self.d-i] for i in range(1,self.d))

    def norm(self,x):
        return self.mul(x,self.conj(x))

    def trace(self,x):
        return self.add(x,self.conj(x))

    def residue(self,x):
        return sum(x)%2

    def div_P(self,x):
        assert self.residue(x) == 0
        out = [(x[0]-sum(x[1:]))//2]
        for w in x[1:]:
            out.append(out[-1]+w)
        assert self.mul(self.P,out) == x
        return tuple(out)

    def vanish(self,x,k):
        for _ in range(k):
            if self.residue(x):
                return False
            x = self.div_P(x)
        return True

    def eq(self,x,y,k=4):
        return self.vanish(self.sub(x,y),k)

    def expand(self,x):
        v = self.zero
        for a in reversed(x):
            v = self.add(self.scale(a,self.one),self.mul(self.P,v))
        return v

    def herm_pair(self,x,y):
        v = self.zero
        for a,b in zip(x,y):
            v = self.add(v,self.mul(self.conj(a),b))
        return v

    def gram_value(self,g,x):
        v = self.zero
        for i,row in enumerate(g):
            for j,a in enumerate(row):
                v = self.add(v,self.mul(self.mul(self.conj(x[i]),a),x[j]))
        return v

    def plane_norm(self,x,y):
        return self.add(self.norm(y),self.trace(self.mul(self.conj(x),y)))


def local_rank(n,e):
    if e >= 2:
        return n//2
    k,r = divmod(n,4)
    return 2*k+max(0,r-2)


for e in range(1,9):
    for d in range(1,257):
        n = 2*d + int(e == 1 and d % 2 == 1)
        assert local_rank(n,e) == d and local_rank(n-1,e) == d-1

unit_instances = 0
plane_instances = 0
graph_instances = 0
rng = Random(20261128)
for D in (2,4,8,16,32):
    C = Cyclotomic(D)
    rep = [C.expand(z) for z in product(range(2),repeat=4)]
    assert all(not C.eq(x,y) for x,y in combinations(rep,2))
    assert C.trace(C.P) == C.p and C.vanish(C.p,2) and not C.vanish(C.p,3)
    s = C.trace(C.z)
    assert C.vanish(C.sub(C.scale(2,C.z),s),2)
    assert not C.vanish(C.sub(C.scale(2,C.z),s),3)
    assert all(C.vanish(C.trace(x),2) for x in rep)
    assert all(C.vanish(C.trace(x),4) for x in rep if C.vanish(x,2))
    for x in rep:
        if C.residue(x):
            assert C.eq(C.norm(x),C.one)
            unit_instances += 1

    smallF = [C.zero,C.one,C.p,C.add(C.one,C.p)]
    assert all(not C.eq(x,y) for x,y in combinations(smallF,2))

    def lookup(x):
        found = [i for i,z in enumerate(smallF) if C.eq(x,z)]
        assert len(found) == 1
        return found[0]

    vals = set()
    for x,y in product(rep,repeat=2):
        if C.residue(x) or C.residue(y):
            vals.add(lookup(C.plane_norm(x,y)))
            plane_instances += 1
    assert vals == {0,1,3}
    G0 = [[C.p,C.P],[C.conj(C.P),C.p]]
    assert {lookup(C.gram_value(G0,X)) for X in product(rep,repeat=2)
            if any(C.residue(x) for x in X)} == {2}
    little = [x for x in rep if C.residue(x)]
    assert all(C.eq(C.add(C.add(C.norm(a),C.norm(b)),
                          C.add(C.norm(c),C.norm(d))),C.zero)
               for a,b,c,d in product(little,repeat=4))

    for n in range(2,8):
        for sample in range(20):
            g = [[C.zero]*n for _ in range(n)]
            for i in range(n):
                g[i][i] = rng.choice(smallF)
                for j in range(i+1,n):
                    g[i][j] = rng.choice(rep)
                    g[j][i] = C.conj(g[i][j])
            v,w = C.P,C.one
            if sample%2:
                v,w = C.one,C.P
            last = C.plane_norm(v,w)
            g[-1][-1] = last
            P = [(C.zero,C.one) if C.residue(g[i][i]) else (C.zero,C.zero)
                 for i in range(n-1)]

            def odd_pair(x,y):
                a,b = x
                c,d = y
                return C.add(C.add(C.mul(C.conj(a),d),C.mul(C.conj(b),c)),
                             C.mul(C.conj(b),d))

            A = [[C.zero]*(n-1) for _ in range(n-1)]
            for i in range(n-1):
                for j in range(i,n-1):
                    a = C.sub(g[i][j],odd_pair(P[i],P[j]))
                    if i==j:
                        A[i][i] = next(x for x in rep if C.eq(C.trace(x),a))
                    else:
                        A[i][j] = a
            cols = [[C.one if i==j else C.zero for j in range(n-1)]+
                    [row[i] for row in A]+list(P[i]) for i in range(n-1)]
            cols.append([C.zero]*(n-1)+[C.sub(g[i][-1],odd_pair(P[i],(v,w)))
                                         for i in range(n-1)]+[v,w])
            for i,X in enumerate(cols):
                for j,Y in enumerate(cols):
                    S = C.add(C.herm_pair(X[:n-1],Y[n-1:2*n-2]),
                              C.herm_pair(X[n-1:2*n-2],Y[:n-1]))
                    S = C.add(S,odd_pair(X[-2:],Y[-2:]))
                    assert C.eq(S,g[i][j])
            assert C.residue(v) or C.residue(w)
            graph_instances += 1

binary_quadratics = 0
for d in (3,4):
    terms = [(i,i) for i in range(d)] + list(combinations(range(d),2))
    rows = [sum((a[i]*a[j])<<k for k,(i,j) in enumerate(terms))
            for a in product(range(2),repeat=d) if any(a)]
    for c in range(1<<len(terms)):
        assert any((r&c).bit_count()%2 == 0 for r in rows)
        binary_quadratics += 1

print("PASS dyadic field Witt thresholds", 2048)
print("PASS norm units and primitive plane pairs", unit_instances, plane_instances)
print("PASS Hermitian graph identities and binary quadratics",graph_instances,binary_quadratics)
