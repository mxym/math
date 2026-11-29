#!/usr/bin/env python3
"""Exact algebra fixtures for the all-width root-lattice Gaussian proofs.

This is not a Gaussian sampler or a learning program. Fixtures check the
relative-tail exchanges, wide-block completion, sum tables, and trace laws.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def exchanges():
    count = 0
    for n in range(2, 13):
        for T in (4*n, 4*n+1, 5*n, 11*n+3, 77*n, 101*n+1):
            u = T//(2*n)
            assert F(T,4*n) <= u <= F(T,2*n)
            for sign, theta_i, theta_j in product((-1,1), map(F, ("0","1/3","7/8")),
                                                 map(F, ("0","1/7","5/6"))):
                j = -sign*(T//n+3)
                i_before, i_after = sign*T, sign*(T-u)
                j_before, j_after = j, j+sign*u
                assert i_before+j_before == i_after+j_after
                assert (i_before-theta_i)**2-(i_after-theta_i)**2 >= F(T*T,4*n)
                assert (j_before-theta_j)**2-(j_after-theta_j)**2 >= 0
                count += 1
    return count


def det(M):
    A = [list(map(F,row)) for row in M]
    sign = 1
    for i in range(len(A)):
        j = next((j for j in range(i,len(A)) if A[j][i]), None)
        if j is None:
            return F(0)
        if j != i:
            A[i],A[j] = A[j],A[i]
            sign = -sign
        for j in range(i+1,len(A)):
            f=A[j][i]/A[i][i]
            for k in range(i+1,len(A)):
                A[j][k] -= f*A[i][k]
    return sign*prod(A[i][i] for i in range(len(A)))


def wide_block():
    dets, energies = 0,0
    for spec in ((F(1),),(F(1,200),F(17)),(F(290,13),F(5,9),F(321)),
                 (F(13),F(2)**100,F(2)**-200,F(9,7)),tuple(F(i*i+1,i) for i in range(1,9))):
        n = len(spec)
        S = sum(spec)
        mat = [[1/spec[-1]+(1/spec[i] if i==j else 0)
                for j in range(n-1)] for i in range(n-1)]
        assert det(mat) == S/prod(spec)
        dets += 1
        for V,B in product((1,7,21,-9), (F(1,3),F(55,17),F(-10,7))):
            v = [((-1)**i)*(V+3*i) for i in range(n)]
            c = [B*(i+1) for i in range(n)]
            t,m = sum(v),sum(c)
            cp = [c[i]+(t-m)*spec[i]/S for i in range(n)]
            assert sum(cp)==t
            A = sum((v[i]-c[i])**2/spec[i] for i in range(n))
            B = sum((v[i]-cp[i])**2/spec[i] for i in range(n))
            assert A == B + (t-m)**2/S
            energies += 1
    return dets,energies


def sums():
    cases, vectors, posteriors = 0,0,0
    for n in range(2,6):
        for coeff in (tuple(range(1,n+1)),tuple(4*i+1 for i in range(n)),
                      tuple(1+3*(i%2) for i in range(n))):
            for offsets in (tuple(0 for i in range(n)),tuple(1+i%2 for i in range(n))):
                avail=tuple(range(-2,3))
                # Rational toy weights, not Gaussian numerical integration.
                W=[{z:F(1,2**(coeff[i]*(2*z-offsets[i])**2)) for z in avail} for i in range(n)]
                dp=[{0:F(1)}]
                for ww in W:
                    nxt=defaultdict(F)
                    for a,t in dp[-1].items():
                        for b,g in ww.items():
                            nxt[a+b]+=t*g
                    dp.append(dict(nxt))
                direct=defaultdict(F)
                last=defaultdict(F)
                for word in product(avail,repeat=n):
                    mass=prod(ww[z] for ww,z in zip(W,word))
                    direct[sum(word)]+=mass
                    last[sum(word),word[-1]]+=mass
                    vectors+=1
                assert dp[-1]==dict(direct)
                for (u,z),value in last.items():
                    assert value == W[-1][z]*dp[-2][u-z]
                    posteriors+=1
                cases+=1
    return cases,vectors,posteriors


def cosets():
    count=0
    for n in range(2,8):
        for v in product(range(-1,2),repeat=n):
            mean=F(sum(v),n)
            u=[F(i)-mean for i in v]
            j=sum(v)%n
            e=[F(j)*(int(i==0)-F(1,n)) for i in range(n)]
            a=[x-y for x,y in zip(u,e)]
            assert all(v.denominator==1 for v in a) and sum(a)==0
            assert all(any((a+F(k,n)).denominator!=1 for a in u)
                       for k in range(n) if k!=j)
            count+=1
    return count


def cyclotomic_trace():
    pairs=0
    for p,a in ((2,1),(2,5),(3,1),(3,3),(3,4),(5,2),(7,1),(11,1)):
        M,h=p**a,p**(a-1)
        def tr(t):
            if t%M==0:
                return M-h
            if t%h==0:
                return -h
            return 0
        cols=list(product(range(h),range(p-1)))
        for (j,i),(k,s) in product(cols,repeat=2):
            e=(i-s)*h+(j-k)
            # Primal power basis trace and codifferent path root Gram,
            # independent of the asserted block factorization.
            assert tr(e) == (h*(p*int(i==s)-1) if j==k else 0)
            lhs=F(2*tr(e)-tr(e+h)-tr(e-h),M*M)
            rhs=F(2 if i==s else -1 if abs(i-s)==1 else 0,M) if j==k else 0
            assert lhs==rhs
            pairs+=1
    return pairs


def convolution_square():
    count=0
    for r,t in product(map(F, ("1/32","1/3","7","99")),
                       map(F, ("1/77","12/7","11","100"))):
        for v,z in product(range(-4,5),repeat=2):
            a=(F(z-v)**2/r+F(v)**2/t)
            b=F(z)**2/(r+t)+(F(v)-t*z/(r+t))**2*(1/r+1/t)
            assert a==b
            count+=1
    return count


if __name__ == "__main__":
    print("PASS: exchange, wide/dets, DP, A* cosets, traces, Gaussian square =",
          exchanges(),wide_block(),sums(),cosets(),cyclotomic_trace(),convolution_square())
