#!/usr/bin/env python3
"""Exact finite rectangular zonotope determinants and mixed weights."""
from fractions import Fraction as F
from itertools import combinations, product


def det(col):
    a = [list(map(F, row)) for row in zip(*col)]
    z = F(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            z = -z
        q = a[j][j]
        z *= q
        for i in range(j+1, len(a)):
            f = a[i][j]/q
            for k in range(j+1, len(a)):
                a[i][k] -= f*a[j][k]
    return z


def area(v):
    return sum(abs(a*d-b*c) for (a,b),(c,d) in combinations(v,2))


def vol(v):
    return sum(abs(det(cols)) for cols in combinations(v, len(v[0])))


dual = list(product(range(2, 8), range(2, 9))) + [(2, 80), (65, 3)]
for m, n in dual:
    data = [(1, i+j) for i, j in product(range(m), range(n))]
    # Independently combine equal columns using their triangular multiplicities.
    length = [sum(0 <= s-i < n for i in range(m)) for s in range(m+n-1)]
    grouped = sum((t-s)*length[s]*length[t]
                  for s,t in combinations(range(m+n-1),2))
    V = area(data)
    P = area([(m*n, 0), (0, m*m*n), (0, m*n*n)])
    assert V == grouped and P == (m*n)**2*(m+n)
    assert F(1, 32)*P <= V <= P

opposite = list(product(range(2, 7), range(2, 8)))+[(3, 15),(18,2)]
for m,n in opposite:
    # Two real algebra factors of opposite archimedean types.
    data = [(F(2)**(i-j), F(2)**(j-i)) for i,j in product(range(m),range(n))]
    normalized = [(a/2**(m-1), b/2**(n-1)) for a,b in data]
    V = area(normalized)
    assert F(9,16) <= V <= 16

phase_cases = list(product(range(2, 9), range(2, 5)))
for m,n in phase_cases:
    # Equal nonneutral type and distinct unit phases, yielding two exact directions.
    data = [(F(2)**(j-n+1), (-1)**i*F(2)**(j-n+1))
            for i,j in product(range(m),range(n))]
    r = sum(F(2)**(j-n+1) for j in range(n))
    assert area(data) == 2*(m//2)*((m+1)//2)*r**2

# Two overlapping neutral Jordan directions with exactly the same phase.
# x1=(1+u,1+v), x2=(1/2,1/3), coordinates (1,u,1,v).
equal_phase = [(2,2), (3,2), (4,3), (5,3), (7,2)]
for m,n in equal_phase:
    data = [(F(1,2)**j, i*F(1,2)**j, F(1,3)**j, i*F(1,3)**j)
            for i,j in product(range(m),range(n))]
    g = [(m*F(1,2)**h, 0, m*F(1,3)**h, 0) for h in range(4)] + [
        (0, m*m*F(1,2)**h, 0, m*m*F(1,3)**h) for h in range(4)]
    assert vol(g) == m**6*area([(F(1,2)**h,F(1,3)**h) for h in range(4)])**2
    V = vol(data)
    assert F(1,3000)*m**6 < V < m**6

print(f"dual mixed polynomial: {len(dual)} rectangle volume comparisons")
print(f"opposite-face: {len(opposite)}; separate phases: {len(phase_cases)}; equal-phase Jordan: {len(equal_phase)}")
