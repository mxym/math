#!/usr/bin/env python3
"""Cycle tests and exact two-time sparse packet separation."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def rank(rows):
    M = [list(map(F,row)) for row in rows]
    k = 0
    for j in range(len(M[0]) if M else 0):
        i = next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is not None:
            M[k],M[i] = M[i],M[k]
            for i in range(k+1,len(M)):
                if M[i][j]:
                    m = M[i][j]/M[k][j]
                    M[i] = [x-m*y for x,y in zip(M[i],M[k])]
            k += 1
    return k


def flower(words):
    E, count = [], 1
    for word in words:
        s = 0
        for i,a in enumerate(word):
            t = 0 if i==len(word)-1 else count
            count += t!=0
            E.append((s,t,a=='1'))
            s = t
    return count,E


def reach(u, E):
    S, todo = {u}, [u]
    while todo:
        u = todo.pop()
        for a,b,r in E:
            if a==u and b not in S:
                S.add(b)
                todo.append(b)
    return S


def cyclic(edges):
    return any(a in reach(b,edges) for a,b,r in edges)


def vec(s,n):
    return [(F(comb(n,j))*F(x)**(n-j) if j<=n else F(0))
            for x,k in s for j in range(k)]


def cycle_test(words, spec):
    m,Q = flower(words)
    q = 2
    G = [(q*a+r,q*b+(r+1)%q,r if yes else None)
         for a,b,yes in Q for r in range(q)]
    d = sum(k for x,k in spec)
    unseen = set(range(q*m))
    verdicts = []
    while unseen:
        h = reach(min(unseen),G)
        assert all(reach(v,G)==h for v in h)
        unseen -= h
        E = [(a,b,r) for a,b,r in G if a in h]
        rset = sorted({r for a,b,r in E if r is not None})
        C = [[x-y for x,y in zip(vec(spec,r+q*(i+1)),vec(spec,r+q*i))]
             for r in rset for i in range(d)]
        good = True
        for k in range(len(rset)+1):
            for S in combinations(rset,k):
                V = [vec(spec,r+q*i) for r in S for i in range(d)]
                allowed = [(a,b,r) for a,b,r in E if r is None or r in S]
                if rank(V+C)>rank(V) and cyclic(allowed):
                    good = False
        verdicts.append(good)
    return all(verdicts)


def packet_matrix(spec,t):
    """Use spectral/jet coordinates and project off the even backbone."""
    d = sum(k for x,k in spec)
    word = '10'*d+'111100'*d+'10'*t+'111100'
    assert word.count('1') == 5*d+t+4
    rare = [i for i,b in enumerate(word) if i%2 and b=='1']
    assert len(rare)==2*(d+1)
    a = [vec(spec,k) for k in range(0,2*d,2)]
    r = [vec(spec,k) for k in rare]
    # Both last coordinates are free in the projected relation kernel, and
    # even columns lift a projected relation to a full one.
    assert rank(a+r)==rank(a+r[:-2])
    if d==2:
        project = lambda v: [v[0]-v[1]]
    else:
        project = lambda v: [v[0]-v[2],v[1]+v[3]]
    assert all(not any(project(z)) for z in a)
    phase = [project(z) for z in r]
    assert rank(phase)==rank(phase[:-2])
    return list(zip(*phase))


def main():
    configs = [((2,1),(-2,1)),((F(3,2),1),(F(-3,2),1)),((1,2),(-1,2))]
    for spec in configs:
        assert cycle_test(['11','1100'],spec)
        assert not cycle_test(['10','111100'],spec)
    seen=0
    for spec in configs:
        M = [packet_matrix(spec,t) for t in (0,1,2,5,11,19,29,42)]
        for a,b in combinations(M,2):
            assert a[0][:-2]==b[0][:-2]
            if len(a)==1:
                fixed = list(a[0][-2:])
            else:
                fixed = [F(1),F(1)]
            witness = [F(0)]*(len(a[0])-2)+fixed
            assert rank(a+[witness])>rank(a), 'last slot should be free at one time'
            assert rank(a+b+[witness])==rank(a+b), 'two times force the fixed quotient'
            seen+=1
    print('6 exact phase-lift cycle tests; {} two-time packet separations PASS'.format(seen))


if __name__=='__main__':
    main()
