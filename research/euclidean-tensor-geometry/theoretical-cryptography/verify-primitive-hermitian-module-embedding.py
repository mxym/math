#!/usr/bin/env python3
"""Exact fixtures for CM primitive embedding and Hermitian pullback ranks."""
from itertools import combinations_with_replacement, product
from random import Random


F = 1009


def pivots(columns):
    rows = {}
    for v in columns:
        v = [a % F for a in v]
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i in rows:
                u = rows[i]
                v = [(x-a*y) % F for x,y in zip(v,u)]
            else:
                rows[i] = [x*pow(a,-1,F) % F for x in v]
                break
    return len(rows)


def pullbacks(X):
    for A,B in X:
        r,d = len(A),len(A[0])
        C = list(combinations_with_replacement(range(d),2))
        for i in range(r):
            yield [A[i][s]*A[i][t]+B[i][s]*B[i][t] for s,t in C]
        for i in range(r):
            for k in range(i):
                yield [A[i][s]*A[k][t]+A[k][s]*A[i][t]+
                       B[i][s]*B[k][t]+B[k][s]*B[i][t] for s,t in C]
                yield [B[i][s]*A[k][t]+A[k][s]*B[i][t]-
                       A[i][s]*B[k][t]-B[k][s]*A[i][t] for s,t in C]


def generic_rank(d,r,p):
    D = d*(d+1)//2
    if p >= 2:
        return min(D,p*r*r)
    if d <= r:
        return D
    if d >= 2*r:
        return r*r
    a = 2*r-d
    return r*r-a*(a-1)//2


def rank_cases():
    rng = Random(36384258)
    tested = 0
    for p,r in product((1,2,3,4,8),(1,2,3,4)):
        d0 = 0
        while (d0+1)*(d0+2)//2<=p*r*r:
            d0 += 1
        cases = {1,r,2*r-1,2*r,max(1,d0-1),d0,d0+1}
        for d in sorted(cases):
            def M():
                return [[rng.randrange(F) for _ in range(d)] for _ in range(r)]
            X = [(M(),M()) for _ in range(p)]
            R = pivots(pullbacks(X))
            assert R==generic_rank(d,r,p), (p,r,d,R)
            tested += 1
    # A transparent constructive rank-two-place example, independent of RNG:
    # complex pairs on [0,2k) and [1,2k+1), real axes off the active interval.
    path = 0
    for d in range(2,17):
        r = d//2+1
        k = d-r
        X = []
        for start in (0,1):
            A = [[0]*d for _ in range(r)]
            B = [[0]*d for _ in range(r)]
            for i in range(k):
                A[i][start+2*i],B[i][start+2*i+1] = 1,1
            for i,j in enumerate(x for x in range(d) if not start<=x<start+2*k):
                A[k+i][j] = 1
            X.append((A,B))
        assert pivots(pullbacks(X))==d*(d+1)//2
        path += 1
    return tested,path


def inequalities():
    num = 0
    for p,r,d in product(range(2,25),range(1,18),range(1,100)):
        D = d*(d+1)//2
        for s in range(1,d+1):
            c = r*s-s*s//4 if s<=2*r else r*r
            v = s*(2*d-s+1)//2-1
            if p*r*r>=D:
                assert p*c>v
            else:
                assert v-p*c<=D-1-p*r*r
            num += 1
    for r,s in product(range(1,30),range(1,40)):
        c = r*s-s*s//4 if s<=2*r else r*r
        assert c==min((r-a)*(s-a)+r*a for a in range(min(r,s)+1))
    return num


def primitive_minor():
    tests = 0
    for d,h in product(range(1,25),(1,2,29,1009,10**6)):
        diag = [h*(i+1)*(i+3) for i in range(d)]
        B = [[diag[i]*(i==j)+int(i+1==j) for j in range(d)]
             for i in range(d)]
        B.append([1]+[0]*(d-1))
        L = [B[-1]]+B[:-2]
        assert len(L)==d
        assert all(L[i][i]==1 for i in range(d))
        assert all(L[i][j]==0 for i in range(d) for j in range(i+1,d))
        assert all(abs(B[i][j]-diag[i]*(i==j))<=1
                   for i in range(d) for j in range(d))
        tests += 1
    return tests


def frame_and_trace():
    sizes = []
    for d in range(1,12):
        D = d*(d+1)//2
        U = [[int(i==a)-int(j==a)-int(i==d)+int(j==d) for a in range(d)]
             for i in range(d+1) for j in range(i+1,d+1)]
        assert len(U)==D
        C = list(combinations_with_replacement(range(d),2))
        assert pivots([[u[i]*u[j] for i,j in C] for u in U])==D
        assert all(sum(u[i]*u[j] for u in U)==(d+1)*(1+int(i==j)) for i,j in C)
        sizes.append(D)
    # Rank-one rational metric in Q(zeta_16): x1=1, x2=1+zeta+zeta^2.
    # Let t=zeta+zeta^-1.  The real field is t^4-4t^2+2,
    # and its trace on the basis 1,t,t^2,t^3 is (4,0,8,0).
    def Tr(poly):
        poly = list(poly)
        for i in range(len(poly)-1,3,-1):
            poly[i-2] += 4*poly[i]
            poly[i-4] -= 2*poly[i]
        return sum(x*y for x,y in zip(poly,(4,0,8,0)))
    # h=1+t^2; Re x2=(t+t^2)/2; |x2|^2=(1+t)^2.
    G = (Tr([1,0,1]),Tr([0,1,1,1,1])//2,Tr([1,2,2,2,1]))
    assert G==(12,16,44) and G[0]*G[2]-G[1]**2==272
    assert [Tr([0]*j+[1]) for j in range(7)]==[4,0,8,0,24,0,80]
    return sizes,G


if __name__=="__main__":
    print("PASS random exact modular ranks / explicit two-place paths:",rank_cases())
    print("PASS exact rank-stratum inequalities:",inequalities())
    print("PASS unit-minor Smith perturbations:",primitive_minor())
    print("PASS independent root-frame sizes / rational trace fixture:",frame_and_trace())
