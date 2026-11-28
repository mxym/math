"""Projector definition, counting reductions, and exact affine alternatives."""
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, lcm
from operator import mul
from random import Random


def matrix_mul(a,b):
    n=len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(i,j+1))
             if i<=j else 0 for j in range(n)] for i in range(n)]


def spectral_coefficients(A):
    roots=[isqrt(A[k][k]) for k in range(len(A))]
    assert len(set(roots))==len(A) and all(t*t==A[k][k] for k,t in enumerate(roots))
    I=[[int(i==j) for j in range(len(A))] for i in range(len(A))]
    data=[]
    for k,t in enumerate(roots):
        numerator=I
        denominator=1
        for ell,v in enumerate(roots):
            if ell!=k:
                term=[[entry-(v*v if row==col else 0) for col,entry in enumerate(line)]
                      for row,line in enumerate(A)]
                numerator=matrix_mul(numerator,term)
                denominator*=t*t-v*v
        data.append([Q(t*y,denominator) for line in numerator for y in line])
    return list(zip(*data))


def gadget_from_entries(m,formula,h):
    # No similarity matrix is formed here; A is the public integer input.
    r=len(formula); n=r+m+1
    M=h if h&1 else 2*h
    c=[M*(i+1)+(1 if i>=r else 0) for i in range(n-1)] + [2*M*n+1]
    A=[[M*M*c[i]**2 if i==j else 0 for j in range(n)] for i in range(n)]
    for i in range(r,n-1):
        A[i][-1]=M*(c[-1]**2-c[i]**2)
    for j,cl in enumerate(formula):
        A[j][-1]=(M*M-1)*(c[-1]**2-c[j]**2)
        for i in cl:
            w=c[r+i]**2-c[j]**2
            A[j][r+i]+=M*w
            A[j][-1]-=w
    return A


def par(x):
    return x.bit_count()&1


def linear_rows(allowed,k):
    if not allowed:
        return [(0,1)]
    pivot=min(allowed)
    rows=[(z,par(z&pivot)) for z in range(1,1<<k)
          if all(not par(z&(t^pivot)) for t in allowed)]
    assert allowed=={t for t in range(1<<k) if all(par(z&t)==v for z,v in rows)}
    return rows


def small_arity_rows(raw):
    live=[(k,v) for k,v in enumerate(raw) if v.denominator!=1]
    if not live:
        return []
    k=len(live)
    assert k<=3
    allowed={t for t in range(1<<k) if
             sum((-v if t>>j&1 else v) for j,(_,v) in enumerate(live)).denominator==1}
    return [(sum(1<<index for j,(index,_) in enumerate(live) if z>>j&1),value)
            for z,value in linear_rows(allowed,k)]


def count(rows,n):
    piv={}
    for mask,val in rows:
        while mask:
            lead=mask.bit_length()-1
            if lead in piv:
                z,v=piv[lead]
                mask^=z; val^=v
            else:
                piv[lead]=mask,val
                break
        if not mask and val:
            return 0
    return 1<<(n-len(piv))


def at_rank(rows,n,index):
    assert index<count(rows,n)
    pre=[]
    for i in range(n-1,-1,-1):
        z=count(rows+pre+[(1<<i,0)],n)
        v=int(index>=z)
        if v:
            index-=z
        pre.append((1<<i,v))
    return sum(m*v for m,v in pre)


def integral(spectra,x):
    return all(sum(-a if x>>k&1 else a for k,a in enumerate(row)).denominator==1
               for row in spectra)


def configurations():
    for m in (1,2,3):
        options=list(combinations_with_replacement(range(m),3))
        for c in range(3):
            for cls in combinations_with_replacement(options,c):
                yield m,cls


def main():
    local=0
    for D in range(2,16):
        for k in range(1,4):
            for c in product(range(D),repeat=k):
                allowed={mask for mask in range(1<<k)
                         if sum(-a if mask>>j&1 else a for j,a in enumerate(c))%D==0}
                linear_rows(allowed,k)
                local+=1
    checked=easy=normalized=0
    for m,cls in configurations():
        r=len(cls); n=m+r+1
        n_sat=sum(all(sum(mask>>i&1 for i in cl)==1 for cl in cls) for mask in range(1<<m))
        for h in (3,4,7,10):
            spectra=spectral_coefficients(gadget_from_entries(m,cls,h))
            assert max(sum(z.denominator!=1 for z in row) for row in spectra)<=4
            assert all((h*sum(row)).denominator==1 and all((2*h*z).denominator==1 for z in row)
                       for row in spectra)
            flags=[x for x in range(1<<n) if integral(spectra,x)]
            assert len(flags)==n_sat*2**(r+1)
            norm=sum(not(x&((1<<r)-1)) and not(x>>(n-1)) for x in flags)
            assert norm==n_sat
            checked+=1; normalized+=norm
            if all(sum(z.denominator!=1 for z in row)<=3 for row in spectra):
                rows=sum((small_arity_rows(row) for row in spectra),[])
                assert count(rows,n)==len(flags)
                assert [at_rank(rows,n,k) for k in range(len(flags))]==flags
                easy+=1
    for x,y in product((0,1),repeat=2):
        lifts=[(w,u,v,t) for w,u,v,t in product((0,1),repeat=4)
               if w+u+(1-x)==1 and w+v+(1-y)==1 and u+v+t==1]
        assert lifts==[(x&y,x-(x&y),y-(x&y),1-x-y+2*(x&y))]
    print("parsimonious circuit AND extensions: 4")
    rng=Random(66044)
    half=nonintegral=half_flags=0
    for n in range(1,7):
        for _ in range(10):
            diag=sorted(rng.sample(range(1,18),n))
            A=[[diag[i]**2 if i==j else rng.randrange(-20,30) if i<j else 0
                for j in range(n)] for i in range(n)]
            spectra=spectral_coefficients(A)
            min_h=lcm(*(v.denominator for row in spectra for v in [sum(row)]+[2*z for z in row]))
            scale=min_h//gcd(min_h,2)
            rescaled=[[scale*scale*x for x in row] for row in A]
            scaled=spectral_coefficients(rescaled)
            assert all(tuple(scale*z for z in x)==y for x,y in zip(spectra,scaled))
            assert all((2*sum(row)).denominator==1 and all((4*z).denominator==1 for z in row)
                       for row in scaled)
            rows=[]
            for row in scaled:
                mask=sum((int(4*z)%2)<<i for i,z in enumerate(row))
                rhs=int(2*sum(row))%2
                rows.append((mask,rhs))
            valid=[x for x in range(1<<n) if integral(scaled,x)]
            assert count(rows,n)==len(valid)
            assert [at_rank(rows,n,k) for k in range(len(valid))]==valid
            half+=1; half_flags+=len(valid); nonintegral+=int(len(valid)<(1<<n))
    assert nonintegral
    print(f"affine local congruences by complete truth tables: {local}")
    print(f"projector problems, low-arity instances, normalized witnesses: {checked}, {easy}, {normalized}")
    print(f"half-grid exact affine count and unrank: {half} inputs, {nonintegral} nontrivial, {half_flags} roots")


if __name__=="__main__":
    main()
