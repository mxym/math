#!/usr/bin/env python3
"""Exact finite algebra checks for the dual-orbit stock note."""
from fractions import Fraction as F
from itertools import product


def envelope():
    count = 0
    # x represents exp(-u). Cancel the common 4u analytically.
    for a in range(1, 8):
        for b in range(a+1, 10):
            x = F(a,b)
            total = F(0)
            for k in range(1, 13):
                z = x**(2*k-1)
                total += z/(1-z)**2
                finite_bound = x*(1-x**(2*k))/(1-x*x)/(1-x)**2
                assert total <= finite_bound
                assert finite_bound < x/(1-x*x)/(1-x)**2
                count += 1
    return count


def dyadic():
    gram_count=dual_count=ratio_count=0
    for n,a in product((2,4,8,16,32),(F(1,7),F(1,2),F(9,10),F(63,64))):
        def tr(j):
            q,r = divmod(j,n)
            return (-1)**(q%2)*n if r==0 else 0
        U=[[1 if i==j+1 else -1 if (i,j)==(0,n-1) else 0
            for j in range(n)] for i in range(n)]
        gram=[[(1+a*a)*tr(i-j)-a*(tr(i-j+1)+tr(i-j-1))
               for j in range(n)] for i in range(n)]
        for i,j in product(range(n),repeat=2):
            assert gram[i][j]==n*((1+a*a)*(i==j)-a*(U[i][j]+U[j][i]))
            gram_count+=1
        beta=max(sum(abs(row[j]) for j in range(n) if j!=i)/row[i]
                 for i,row in enumerate(gram))
        assert beta <= 2*a/(1+a*a)
        # The finite geometric inverse of 1-aY^{-1} in Q[Y]/(Y^n+1).
        def shift(x, k):
            y = [F(0)]*n
            for j,v in enumerate(x):
                q,r=divmod(k+j,n)
                y[r]+=(-1)**(q%2)*v
            return y
        one_minus_y=[F(1),F(-1)]+[F(0)]*(n-2)
        v=[F(0)]*n
        for k in range(n):
            vk=shift(one_minus_y,-k)
            for i in range(n):
                v[i]+=a**k*vk[i]/(n*(1+a**n))
        assert [v[i]-a*b for i,b in enumerate(shift(v,-1))]==[t/n for t in one_minus_y]
        assert len({tuple(shift(v,k)) for k in range(2*n)})==2*n
        norm2=n*sum(x*x for x in v)
        B=4*(1+a*a)/(1+a)**2
        assert 2 <= B <= 4 and norm2*gram[0][0]<=B
        dual_count+=1
        for j in range(41):
            t=F(j,10)
            assert t/((1-a)**2+a*t)<=4/(1+a)**2
            ratio_count+=1
    return gram_count, dual_count, ratio_count


def sign_vectors():
    count = 0
    for k in range(3, 16):
        # Connected 3-regular bipartite graph with shifts 0,1,2.
        n=2*k
        A=[[0]*n for _ in range(n)]
        for i,j in product(range(k), range(3)):
            h=k+(i+j)%k
            A[i][h]=A[h][i]=1
        Q=[[3*(i==j)+F(3,4)*A[i][j] for j in range(n)] for i in range(n)]
        ones=[1]*n
        alt=[1]*k+[-1]*k
        def form(x):
            return sum(Q[i][j]*x[i]*x[j] for i,j in product(range(n), repeat=2))
        assert form(ones)-form(alt)==F(9,2)*n>2*n
        count+=1
    return count


if __name__=="__main__":
    print("PASS geometric envelope / trace, dual, ratios / sign vectors:",
          envelope(), dyadic(), sign_vectors())
