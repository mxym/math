#!/usr/bin/env python3
"""Independent spectral-coordinate checks and rank-one rare obstructions."""
from fractions import Fraction as F
from math import comb
from itertools import combinations


def rank(cols):
    A = [list(map(F, a)) for a in cols]
    k = 0
    for j in range(len(A[0]) if A else 0):
        i = next((i for i in range(k, len(A)) if A[i][j]), None)
        if i is not None:
            A[i], A[k] = A[k], A[i]
            for i in range(k+1,len(A)):
                if A[i][j]:
                    t = A[i][j]/A[k][j]
                    A[i] = [a-t*b for a,b in zip(A[i],A[k])]
            k += 1
    return k


def xpower(spec,n):
    return [F(comb(n,j))*F(lam)**(n-j) if j <= n else F(0)
            for lam,k in spec for j in range(k)]


def diff(a,b):
    return [x-y for x,y in zip(a,b)]


def masks(spec,q):
    d = sum(e for a,e in spec)
    C = [diff(xpower(spec,q+i), xpower(spec,i)) for i in range(d)]
    crit, table = float('inf'), {}
    for k in range(1,q+1):
        for S in combinations(range(q),k):
            V = [xpower(spec,r+q*i) for r in S for i in range(d)]
            if rank(C+V) != rank(V):
                crit = min(crit, max(b-a for a,b in zip(S, (*S[1:],S[0]+q))))
            table[S] = rank(V)
    return crit, table


def anchored(spec, rare, relation):
    full = sorted(set(range(0,rare[-1]+9,2)) | set(rare))
    assert max(b-a for a,b in zip(full,full[1:])) == 2
    B = [xpower(spec,k) for k in full if k % 2 == 0]
    R = [xpower(spec,k) for k in rare]
    value = [sum(u*z for u,z in zip(row,relation)) for row in zip(*R)]
    assert rank(B+[value]) == rank(B)
    assert rank(B+R)-rank(B) == len(rare)-1
    assert any(relation) and relation[-1] == 1
    return max(map(abs,relation))


def main():
    assert masks(((2,1),(-2,1)),2)[0] == 2
    assert masks(((1,2),(-1,2)),2)[0] == 2
    crit, table = masks(((1,2),(-1,1)),2)
    assert crit == float('inf') and table[(0,)] == table[(1,)] == 2 < 3
    assert masks(((1,1),(-1,1)),2)[0] == float('inf')
    assert masks(((F(3,2),1),),1)[0] == float('inf')
    assert masks(((1,3),(-1,2)),2)[0] == 2
    assert masks(((F(3,2),2),(F(5,3),1)),1)[0] == float('inf')
    checks = 0
    for t in range(2,29):
        assert anchored(((2,1),(-2,1)), [1,1+2*t], [-4**t,1]) == 4**t
        assert anchored(((1,2),(-1,2)), [1,3,1+2*t], [t-1,-t,1]) == t
        assert anchored(((1,3),(-1,2)), [1,3,1+2*t], [t-1,-t,1]) == t
        checks += 3
    for t in range(3,24):
        assert anchored(((1,3),(-1,3)), [1,3,5,1+2*t],
                        [-comb(t-1,2), t*(t-2), -comb(t,2), 1]) == t*(t-2)
        checks += 1
    print('7 exact phase criteria; {} rank-one rare obstructions PASS'.format(checks))


if __name__ == '__main__':
    main()
