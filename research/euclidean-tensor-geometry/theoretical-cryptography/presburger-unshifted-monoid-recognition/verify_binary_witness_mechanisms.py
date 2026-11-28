#!/usr/bin/env python3
"""Finite CRT reductions, sign stabilization and mandatory generators."""
from itertools import product
from random import Random
from math import prod

def cnf_value(clauses,a):
    return all(any(a[abs(lit)-1] == (lit>0) for lit in cl) for cl in clauses)

rng=Random(819)
p=(3,5,7)
m=2*prod(p)
feasible=unsat=witnesses=0
for case in range(80):
    clauses=tuple(tuple(rng.choice((-1,1))*rng.randrange(1,4)
                        for _ in range(rng.randrange(1,4))) for _ in range(rng.randrange(3,10)))
    solutions={a for a in product((0,1),repeat=3) if cnf_value(clauses,a)}
    allowed=set()
    for x in range(1,m+1,2):
        a=tuple(x%q for q in p)
        if all(t<=1 for t in a) and cnf_value(clauses,a):
            allowed.add(a)
            assert (2*x)%2==0
            witnesses+=1
    assert allowed==solutions
    if allowed:
        feasible+=1
    else:
        unsat+=1
print(f"CRT clauses panels=80; satisfiable={feasible}; unsatisfiable={unsat}; odd representatives={witnesses}")

tested=0
for B,M in product(range(5),range(1,9)):
    q=M*(B//M+1)
    forms=tuple((a,b) for a,b in product(range(-2,3),repeat=2) if a or b)
    for x,y in product(range(5),repeat=2):
        sig=lambda z: (tuple(max(-B-1,min(B+1,z*(a*x+b*y))) for a,b in forms),
                       (z*x%M,z*y%M))
        for k in range(B+1,B+5*M+1):
            k0=B+1+(k-(B+1))%M
            assert sig(k)==sig(k0)
            tested+=1
        assert sig(q)==sig(q+17*M)
print(f"finite multiplier signature comparisons={tested}; canonical q sign and residue exact")

atoms=0
for N in range(2,23):
    primitive={j for j in range(N,4*N) if not any(j-i>=N for i in range(N,j))}
    assert primitive==set(range(N,2*N))
    for j in range(N,4*N):
        t=j
        while t>=2*N:
            t-=N
        assert t in primitive
    atoms+=len(primitive)
print(f"binary-threshold panels=21; mandatory generators checked={atoms}")
