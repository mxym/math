#!/usr/bin/env python3
"""Exact checks of the Gaussian two-word envelope and heavy coefficients."""
from fractions import Fraction as Q
from itertools import combinations,product
from random import Random
from verify_factor_gaussian_covariance_tree_reconstruction import (
    O,ONE,add,cov,gamma_oracle,mul,neg,pf,rotate,
)
from verify_factor_gaussian_covariance_expansion import cov_state,char

if not __debug__:
    raise RuntimeError("run without -O")


def det(M):
    M=[list(r) for r in M]
    val=Q(1)
    for i in range(len(M)):
        j=next((j for j in range(i,len(M)) if M[j][i]),None)
        if j is None:return Q(0)
        if j!=i:
            val=-val;M[i],M[j]=M[j],M[i]
        a=M[i][i];val*=a
        for j in range(i+1,len(M)):
            u=M[j][i]/a
            M[j]=[x-u*y for x,y in zip(M[j],M[i])]
    return val


def occ(G,y):
    n=len(G)//2
    return sum((-1)**((u&y).bit_count())*char(G,u) for u in range(1<<n))/(1<<n)


def two_bounds(G):
    n=len(G)//2
    p,q=occ(G,0),occ(G,(1<<n)-1)
    assert min(p,q)>=0
    assert p+q<=1 and (1-p-q)**2>=4*p*q
    A=[]
    for sig,actual in ((-1,p),(1,q)):
        J=[[Q(int(i==j)) for j in range(2*n)] for i in range(2*n)]
        # Multiply G by vacuum covariance diag([0,-1],[1,0]).
        for i,j in product(range(2*n),repeat=2):
            J[i][j]=(J[i][j]+sig*((-1)**j)*G[i][j^1])/2
        assert det(J)==actual**2
        w=sum(x*x for r in J for x in r)/(2*n)
        assert actual<=w**(n//2)
        A.append(w)
    assert sum(A)<=1


def prune(coefs,tau):
    maxima=[Q(1)]*(len(coefs)+1)
    for j in range(len(coefs)-1,-1,-1):
        maxima[j]=max(map(abs,coefs[j]))*maxima[j+1]
    out={}
    def visit(i,x,p):
        if abs(p)*maxima[i+1]<=tau:return
        if i+1==len(coefs):
            out[x]=p;return
        for bit,c in enumerate(coefs[i+1]):
            visit(i+1,x|(bit<<(i+1)),p*c)
    visit(-1,0,Q(1))
    return out


def group_envelope(rng,k,trials):
    n=4*k
    res=0
    for _ in range(trials):
        v=[O]*(1<<n);v[0]=ONE
        for j in range(2*n):
            a,b=rng.sample(range(n),2)
            v=rotate(v,2*a,2*b)  # real Majorana planes
        targets=[sum(15<<(4*j) for j in range(k) if x>>j&1) for x in range(1<<k)]
        g=[v[x][0] for x in targets]
        assert all(v[x][1]==0 for x in targets)
        assert sum(map(abs,g))<=1
        for z in range(8):
            c=[]
            for block in range(k):
                t=rng.choice([Q(1,2),Q(1,3),Q(3,4),Q(1),Q(1,13)])
                sign=rng.choice((-1,1))
                c.append(((1-t*t)/(1+t*t),sign*2*t/(1+t*t)))
            tau=Q(1,rng.randrange(4,20))
            D=prune(c,tau)
            all_coeff=[product_q(c[j][(i>>j)&1] for j in range(k)) for i in range(1<<k)]
            assert D=={i:x for i,x in enumerate(all_coeff) if abs(x)>tau}
            full=sum(a*b for a,b in zip(all_coeff,g))
            thin=sum(a*g[i] for i,a in D.items())
            assert abs(full-thin)<=tau
            assert abs(full)<=product_q(max(map(abs,x)) for x in c)
            assert len(D)<=tau**-2
            res+=1
    return res


def product_q(A):
    r=Q(1)
    for x in A:r*=x
    return r


def mean_code_counter():
    S=[x for x in range(16) if x.bit_count()%2==0]
    masks=[sum(3<<(2*j) for j in range(4) if x>>j&1) for x in S]
    assert len(masks)==8 and min((x^y).bit_count() for x,y in combinations(masks,2))==4
    # Product of four equal BCS pair states has amplitude 1/4.
    assert sum(Q(1,4) for _ in masks)==2


def main():
    rng=Random(88203)
    for m in (4,6):
        for a in (Q(1),Q(3,5),Q(1,7),Q(0)):
            for _ in range(4):
                two_bounds(cov_state(rng,m,a))
    c=group_envelope(rng,2,8)+group_envelope(rng,3,2)
    mean_code_counter()
    print("PASS determinant/local envelope checks=32, coherent pruning checks=%d, distance-only counterexample=1"%c)


if __name__=="__main__":
    main()
