#!/usr/bin/env python3
"""Finite-field multiplicity grouping and canonical Frobenius sections."""
from random import Random
from math import prod

def trim(a,p):
    a=[x%p for x in a]
    while a and not a[-1]:a.pop()
    return tuple(a)
def add(a,b,p,k=1):
    n=max(len(a),len(b));out=[0]*n
    for i,v in enumerate(a):out[i]+=v
    for i,v in enumerate(b):out[i]+=k*v
    return trim(out,p)
def mul(a,b,p):
    if not a or not b:return ()
    o=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):o[i+j]+=x*y
    return trim(o,p)
def divide(a,b,p):
    a=list(trim(a,p));b=trim(b,p);o=[0]*max(0,len(a)-len(b)+1)
    inv=pow(b[-1],-1,p)
    for i in range(len(a)-len(b),-1,-1):
        w=a[i+len(b)-1]*inv%p;o[i]=w
        for j,x in enumerate(b):a[i+j]=(a[i+j]-w*x)%p
    return trim(o,p),trim(a,p)
def exact(a,b,p):
    d,r=divide(a,b,p);assert not r
    return d
def rem(a,b,p):return divide(a,b,p)[1]
def gcd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return tuple(x*pow(a[-1],-1,p)%p for x in a) if a else ()
def pow_poly(a,n,p,f=None):
    r=(1,)
    while n:
        if n&1:
            r=mul(r,a,p)
            if f:r=rem(r,f,p)
        a=mul(a,a,p)
        if f:a=rem(a,f,p)
        n>>=1
    return r
def squarefree(f,p):
    out={}
    if f==(1,):return out
    fp=trim([i*x for i,x in enumerate(f)][1:],p)
    c=gcd(f,fp,p);w=exact(f,c,p);i=1
    while w!=(1,):
        y=gcd(w,c,p);z=exact(w,y,p)
        if z!=(1,):out[i]=z
        w=y;c=exact(c,y,p);i+=1
    if c!=(1,):
        assert all(i%p==0 or not x for i,x in enumerate(c))
        for j,z in squarefree(c[::p],p).items():out[p*j]=z
    return out
def product(args,p):
    a=(1,)
    for s in args:a=mul(a,s,p)
    return a
def eval_poly(a,s,f,p):
    v=()
    for x in reversed(a):v=rem(add(mul(v,s,p),(x,),p),f,p)
    return v

def main():
    rng=Random(441221);counts=sections=zero=0
    for p in (2,3,5,7):
        g=(1,1,1) if p==2 else (next(b for b in range(1,p)
                                     if all((a*a+b)%p for a in range(p))),0,1)
        parts=[(0,1),(p-1,1),g]
        R=product(parts,p)
        tests=[(p,p*p,0),(0,0,0),(p**2,p**2,p**2),(p+1,p*2,p)]
        tests.extend(tuple(rng.randrange(0,12) for j in range(3)) for k in range(8))
        for exps in tests:
            H=product((pow_poly(t,m,p) for t,m in zip(parts,exps)),p)
            group=squarefree(H,p)
            group[0]=exact(R,gcd(R,H,p),p)
            expected={m:product((q for q,k in zip(parts,exps) if k==m),p)
                      for m in set(exps)|{0}}
            assert group==expected
            counts+=1;zero+=int(all(m%p==0 for m in exps) and any(exps))
            # The same separators, now as *thick* algebras with all factors present.
            nr=[max(1,min(m,8)) for m in exps]
            F=product((pow_poly(t,m,p) for t,m in zip(parts,nr)),p)
            powr=p*p
            while powr<len(F)-1:powr*=p*p
            u=(0,1);sig=pow_poly(u,powr,p,F)
            assert rem(sig,R,p)==rem(u,R,p)
            assert not eval_poly(R,sig,F,p)
            N=add(u,sig,p,-1)
            assert not pow_poly(N,max(nr),p,F)
            assert pow_poly(N,max(nr)-1,p,F)
            sections+=1
    print(counts,"integer dimension decorations;",zero,
          "fully vanishing mod-p histograms;",sections,"exact Frobenius sections PASS")
if __name__=="__main__":main()
