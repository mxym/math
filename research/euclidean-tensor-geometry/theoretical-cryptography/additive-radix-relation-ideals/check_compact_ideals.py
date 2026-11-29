#!/usr/bin/env python3
"""Verify additive relations and independent normal-form panels directly."""
from itertools import product


def series(p,b,ms,h):
    a=[0]*h
    for raw,z in ms:
        m=raw
        while m<h:
            a[m]=(a[m]+z)%p
            m*=b
    return a


def mul(f,g,p,h):
    out=[0]*h
    A=[(i,a) for i,a in enumerate(f) if a]
    B=[(i,a) for i,a in enumerate(g) if a]
    for i,a in A:
        for j,b in B:
            if i+j>=h:
                break
            out[i+j]=(out[i+j]+a*b)%p
    return out


def frobenius(f,p,a,h):
    v=[0]*h
    for i,j in enumerate(f):
        if i*p**a>=h:
            break
        v[i*p**a]=j
    return v


def powers(f,p,count,h):
    a=[[1]+[0]*(h-1)]
    for _ in range(1,count):
        a.append(mul(a[-1],f,p,h))
    return a


def rank(vs,p):
    basis={}
    for r in vs:
        r=list(r)
        for k,c in enumerate(r):
            if c:
                if k not in basis:
                    a=pow(c,-1,p)
                    basis[k]=[(a*z)%p for z in r]
                    break
                r[k:]=[(x-c*y)%p for x,y in zip(r[k:],basis[k][k:])]
    return len(basis)


def mono(m,c,h):
    x=[0]*h
    x[m]=c
    return x


def eq(a,b,c,p):
    return all((i-j+k)%p==0 for i,j,k in zip(a,b,c))


def shift(f,i,h):
    return ([0]*i+f)[:h]


def main():
    h=515
    exact=prod_panels=bounded_columns=0
    for p,nu,delta in ((2,1,1),(2,2,1),(2,3,1),(2,3,3),(2,4,2),
                       (3,2,1),(3,3,1),(3,2,2),(5,1,1)):
        b=p**nu
        f=series(p,b,[(p**i,1) for i in range(0,nu,delta)],h)
        assert eq(frobenius(f,p,delta,h),f,mono(1,1,h),p)
        d=p**delta
        fs=powers(f,p,d,h)
        cols=[shift(g,j,h) for g in fs for j in range(4)]
        assert rank(cols,p)==len(cols),(p,nu,delta,rank(cols,p),len(cols))
        exact+=1
        bounded_columns+=len(cols)

    for p,b,m in ((2,2,3),(3,3,2),(2,4,3),(5,5,2),(2,8,3)):
        f=series(p,b,[(1,1)],h)
        g=series(p,b,[(m,1)],h)
        fs,gs=powers(f,p,b,h),powers(g,p,b,h)
        cols=[shift(mul(a,c,p,h),j,h) for a in fs for c in gs for j in range(2)]
        assert rank(cols,p)==len(cols),(p,b,m,rank(cols,p),len(cols))
        prod_panels+=1
        bounded_columns+=len(cols)

    mixed=0
    for p,b in ((2,6),(3,6),(5,10),(2,12),(3,12)):
        # Use b/p even if b has additional p part; p*pivot lands
        # exactly at the original b-telescoped exponent.
        F=series(p,b,[(1,1)],h)
        G=series(p,b,[(p,1)],h)
        H=series(p,b,[(b//p,1)],h)
        assert frobenius(F,p,1,h)==G
        assert eq(frobenius(H,p,1,h),F,mono(1,1,h),p)
        fs,gs,hs=powers(F,p,p,h),powers(G,p,3,h),powers(H,p,p,h)
        cols=[shift(mul(mul(a,c,p,h),e,p,h),j,h)
               for a,c,e in product(fs,gs,hs) for j in range(2)]
        if p==5:
            # Direct finite rank of every normal monomial against
            # degree-one scalar shifts is still inexpensive.
            assert len(cols)==150
        assert rank(cols,p)==len(cols),(p,b,rank(cols,p),len(cols))
        mixed+=1
        bounded_columns+=len(cols)

    sectors=0
    for p,b,du,dv in ((3,3,3,2),(2,4,4,3),(5,5,5,4),(2,6,4,4),(3,6,4,4)):
        F=series(p,b,[(1,1)],h)
        Z=[1]+[0]*(h-1)
        for i in range(1,h):
            if i%b==0:
                Z[i]=Z[i//b]
            if (i-1)%b==0:
                Z[i]=(Z[i]-Z[(i-1)//b])%p
        fs,zs=powers(F,p,du,h),powers(Z,p,dv,h)
        cols=[shift(mul(x,y,p,h),j,h) for x in fs for y in zs for j in range(3)]
        assert rank(cols,p)==len(cols),(p,b,rank(cols,p),len(cols))
        sectors+=1
        bounded_columns+=len(cols)

    print("Pure single-field panels / two-field panels / mixed panels / joint sectors / independent bounded columns:",
          exact,prod_panels,mixed,sectors,bounded_columns)


if __name__=="__main__":
    main()
