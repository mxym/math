#!/usr/bin/env python3
"""Exact small positive-table / cyclotomic-residue checks; no lattice instance input."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def depth(z,p):
    a=list(z)
    d=0
    while a and sum(a)%p==0:
        for k in range(len(a)-1,0,-1):
            a[k-1]=(a[k-1]+a[k])%p
        # a[0] is the remainder; later positions are the quotient.
        a=a[1:]
        d+=1
    return d


def contraction(w,v,p):
    r=len(w)
    if v==0:
        return prod(sum(t) for t in w),None
    if v==r:
        return prod(t[0] for t in w),None
    m=r//p
    d,u=divmod(v,m)
    good={}
    for z in product(range(p),repeat=p):
        moments=[sum(comb(b,a)*z[b] for b in range(a,p))%p
                 for a in range(d+1)]
        if not any(moments[:d]):
            good[z]=moments[d]
    W=[]
    for j in range(m):
        table=[0]*p
        for z,c in good.items():
            table[c]+=prod(w[j+b*m][z[b]] for b in range(p))
        assert all(table)
        W.append(table)
    Z,future=contraction(W,u,p)
    return Z,(good,W,u,future)


def reversed_prob(x,w,v,p,rec):
    if v==0:
        return prod(F(t[c],sum(t)) for t,c in zip(w,x))
    if v==len(w):
        return F(not any(x))
    good,W,u,future=rec
    m=len(W)
    zz=[tuple(x[j+b*m] for b in range(p)) for j in range(m)]
    if any(z not in good for z in zz):
        return F(0)
    y=[good[z] for z in zz]
    return reversed_prob(y,W,u,p,future)*prod(
        F(prod(w[j+b*m][z[b]] for b in range(p)),W[j][y[j]])
        for j,z in enumerate(zz))


def positive():
    checks=reverse=0
    for p,r,runs in [(2,1,3),(2,2,4),(2,4,5),(2,8,5),(2,16,1),
                     (3,3,5),(3,9,2),(5,5,3)]:
        for salt in range(runs):
            w=[[1+(17*j*j+10*c*c+11*j*c+13*salt*c+7*j*salt)%23
                for c in range(p)] for j in range(r)]
            words=[(z,depth(z,p),prod(w[j][c] for j,c in enumerate(z)))
                   for z in product(range(p),repeat=r)]
            for v in range(r+1):
                z,s=contraction(w,v,p)
                assert z==sum(b for _,d,b in words if d>=v)
                checks+=1
                if r<=9 and len(words)<=4000:
                    for a,d,b in words:
                        got=reversed_prob(a,w,v,p,s)
                        assert got==(F(b,z) if d>=v else 0)
                        reverse+=1
    return checks,reverse


def trpow(p,h,a):
    return p**h*int(a%p**h==0)-p**(h-1)*int(a%p**(h-1)==0)


def mul_by_pi(a,p,h):
    # Multiply by 1-X in Q[X]/Phi_(p^h), independently of relative blocks.
    m=p**(h-1)
    y=list(a)+( [0] )
    for j,z in enumerate(a):
        y[j+1]-=z
    z=y.pop()
    for b in range(p-1):
        y[b*m]-=z
    return y


def tower():
    traces=images=orthlabels=0
    for p,h,h0 in [(2,2,1),(2,4,1),(2,5,3),(3,2,1),(3,3,2),(5,2,1)]:
        r=p**(h-h0)
        n0=(p-1)*p**(h0-1)
        n=r*n0
        for a,b,j,k in product(range(n0),range(n0),range(r),range(r)):
            lhs=trpow(p,h,j-k+r*(a-b))
            rhs=0 if j!=k else r*trpow(p,h0,a-b)
            assert lhs==rhs
            traces+=1

        def label(a):
            return tuple(sum(a[j+r*b] for b in range(n0))%p for j in range(r))

        for j in range(n):
            a=[0]*n
            a[j]=1
            initial=label(a)
            for v in range(r+1):
                direct=[0]*r
                for i,z in enumerate(initial):
                    for k in range(v+1):
                        direct[(i+k)%r]=(direct[(i+k)%r]+(-1)**k*comb(v,k)*z)%p
                assert label(a)==tuple(direct)
                images+=1
                a=mul_by_pi(a,p,h)
        # At every residue depth form the whole image by linear combinations
        # of actual field products with the first r relative basis vectors.
        if p**r<=4000:
            columns=[]
            for j in range(r):
                a=[0]*n
                a[j]=1
                columns.append(a)
            for v in range(r+1):
                cols=[label(a) for a in columns]
                got={tuple(sum(x[i]*cols[i][j] for i in range(r))%p
                           for j in range(r))
                     for x in product(range(p),repeat=r)}
                true={z for z in product(range(p),repeat=r) if depth(z,p)>=v}
                assert got==true and len(got)==p**(r-v)
                columns=[mul_by_pi(a,p,h) for a in columns]
                orthlabels+=len(got)
    return traces,images,orthlabels


def val(a,p):
    v=0
    while a%p==0:
        a//=p
        v+=1
    return v


def primes():
    tests=0
    for p,l in product((2,3,5,7),(2,3,5,7,11,13,17,19,31)):
        if p==l:
            continue
        B=l**(2 if p==2 else p-1)
        s=val(B-1,p)
        for h in (s,s+1,s+2,s+3):
            q=p**h
            g=1
            values={g}
            g=g*B%q
            while g!=1:
                values.add(g)
                g=g*B%q
            assert values==set(range(1,q,p**s))
            tests+=1
    return tests


if __name__=="__main__":
    print("PASS positive recursion and reverse:",positive())
    print("PASS trace, relative masks and image sizes:",tower())
    print("PASS decomposition subgroup instances:",primes())
