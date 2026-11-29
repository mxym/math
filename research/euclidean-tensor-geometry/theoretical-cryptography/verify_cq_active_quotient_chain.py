#!/usr/bin/env python3
"""Exact non-chain Fourier sectors and a singular regularization fixture."""
from fractions import Fraction as F
from itertools import product


def sector_checks(C,subgroups,add,mul,scalars,n,k):
    subs = [frozenset(j) for j in subgroups]
    N = len(C)
    contained = lambda j,l: subs[j] <= subs[l]
    ws = list(product(C,repeat=n))
    ys = list(product(C,repeat=k))
    K = len(ys)
    inputs = {x:F(i*i-3*i+2,11) for i,x in enumerate(ws)}
    ideal = sum(inputs.values())/K
    mu = {}
    sectors = {}
    label = [{x:min(add(x,y) for y in j) for x in C} for j in subs]
    labs = [{y:tuple(l[x] for x in y) for y in ys} for l in label]
    for j in range(len(subs)):
        for l in range(j,len(subs)):
            if contained(j,l):
                mu[j,l] = (1 if j==l else
                    -sum(mu[j,b] for b in range(l)
                         if contained(j,b) and contained(b,l)))
        sectors[j] = sum(mu[j,l]*(N//len(subs[l]))**k
                         for l in range(j,len(subs)) if contained(j,l))
    assert all(v>=0 for v in sectors.values())
    assert sum(sectors.values()) == K and sectors[len(subs)-1]==1
    by_sector = {j:F(0) for j in range(len(subs)-1)}
    mats = list(product(scalars,repeat=n*k))
    for M in mats:
        z = {y:-ideal for y in ys}
        for x,w in inputs.items():
            y = []
            for i in range(k):
                r = 0
                for j in range(n):
                    r = add(r,mul(M[i*n+j],x[j]))
                y.append(r)
            z[tuple(y)] += w
        e = []
        for l in range(len(subs)):
            part = {}
            for y,zy in z.items():
                a = labs[l][y]
                part[a] = part.get(a,F(0))+zy
            e.append({y:part[labs[l][y]]/len(subs[l])**k for y in ys})
        assert set(e[-1].values())=={F(0)}
        reconstructed = {y:F(0) for y in ys}
        for j in by_sector:
            m = {y:sum(mu[j,l]*e[l][y] for l in range(j,len(subs))
                       if contained(j,l)) for y in ys}
            by_sector[j] += sum(a*a for a in m.values())
            for y in ys:
                reconstructed[y] += m[y]
        assert reconstructed == z
    for j,value in by_sector.items():
        blocks = {}
        for x,w in inputs.items():
            q = tuple(label[j][i] for i in x)
            blocks[q] = blocks.get(q,F(0))+w
        assert K*value/len(mats)==sectors[j]*sum(z*z for z in blocks.values())
    return len(mats),tuple(sectors.values())


def addm(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))


def scal(f,A):
    return tuple(tuple(f*x for x in row) for row in A)


def adj(A):
    return tuple(zip(*A))


def mulm(A,B):
    return tuple(tuple(sum(A[i][z]*B[z][j] for z in range(2)) for j in range(2)) for i in range(2))


def sandwich(A,B):
    return mulm(A,mulm(B,adj(A)))


def psd(A):
    return A==adj(A) and min(A[0][0],A[1][1])>=0 and A[0][0]*A[1][1]>=A[1][0]**2


def regularization_checks():
    eps = F(1,5)
    R = ((F(1,2),F(0)),(F(0),F(1,2)))
    Q = ((F(1,2),F(0)),(F(0),F(0)))
    Rtilde = scal(1/(1+eps),addm(Q,scal(eps/2,R)))
    assert psd(addm(scal(1+eps,Rtilde),scal(-1,Q)))
    count = 0
    for n in range(1,181):
        t = F(1,n)
        a,b = (1-t*t)/(1+t*t),2*t/(1+t*t)
        W1 = ((a,b),(-b,a))
        W2 = adj(W1)
        S = addm(scal(F(3,2),W1),scal(F(-2,5),W2))
        for W in (W1,W2):
            assert psd(addm(scal(1+100*t,Rtilde),scal(-1,sandwich(W,Rtilde))))
        cap = (F(3,2)+F(2,5))**2*(1+eps)*(1+100*t)
        assert psd(addm(scal(cap,Rtilde),scal(-1,sandwich(S,Q))))
        count += 1
    return count


if __name__ == "__main__":
    c0 = range(4)
    a0 = lambda x,y:x^y
    m0 = lambda x,y:y if x==1 else 0
    l0 = [(0,),(0,1),(0,2),(0,3),tuple(c0)]
    n0,s0 = sector_checks(c0,l0,a0,m0,(0,1),2,2)
    assert s0 == (6,3,3,3,1)
    c1 = range(12)
    a1 = lambda x,y:(x+y)%12
    m1 = lambda x,y:(x*y)%12
    l1 = [tuple(range(0,12,12//d)) for d in (1,2,3,4,6,12)]
    n1,s1 = sector_checks(c1,l1,a1,m1,c1,1,2)
    assert sum(s1)==144
    print("PASS non-chain exact sectors and matrix counts:",
          s0,n0,s1,n1)
    print("PASS singular complementary regularization and word domination:",
          regularization_checks())
