"""Actual normalized rank-two-update sign families and Gowers stress checks."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from itertools import product
from collections import Counter

from verify_factor_fixed_affine_guard_search import gauss, ix, odd, rank
from verify_factor_gauss_leaf_walsh_parity import int_anf

def phase(z,d,K):
    mask=(1<<d)-1
    return sum((z>>(d*h)&mask)==mask for h in range(K))&1

def apply_A(y,z,d,K):
    out=y
    for h in range(K):
        for j in range(d):
            if z>>(h*d+j)&1 and y>>(h*(d+1)+j)&1:
                out^=1<<(h*(d+1)+j+1)
    return out

def gates(y,z,d,K,adjoint=False):
    for h in range(K):
        order=range(d) if adjoint else range(d-1,-1,-1)
        for j in order:
            a=h*(d+1)+j
            target,source=(a,a+1) if adjoint else (a+1,a)
            if z>>(h*d+j)&1 and y>>source&1:
                y^=1<<target
    return y

def physical():
    reports=[]
    for d,K in ((2,1),(3,1),(2,3),(4,2)):
        m=K*(d+1);p=K*d
        head=sum(1<<(h*(d+1)) for h in range(K))
        end=head<<d
        truth=[]
        for z in range(1<<p):
            if m<=5:
                for y in range(1<<m):
                    assert gates(y,z,d,K)==apply_A(y,z,d,K)
                    for b in range(m):
                        assert odd(y&apply_A(1<<b,z,d,K))==(gates(y,z,d,K,True)>>b&1)
            base={1<<i|1<<(m+i) for i in range(m)}
            base^={1<<i for i in ix(head)}
            for h in range(K):
                for j in range(d):
                    if z>>(h*d+j)&1:
                        b=h*(d+1)+j
                        base^={1<<(b+1)|1<<(m+b)}
            for t in (0,1):
                pp=base^({1<<(m+i) for i in ix(end)} if t else set())
                sign=1-2*(t*phase(z,d,K))
                assert gauss(pp)==F(sign,1<<m)
                if K==1 and d==2:
                    S=0
                    for x,y,w in product(range(1<<m),repeat=3):
                        e=odd((x^w)&gates(y,z,d,K))^odd(head&(x^w))^(t*odd(end&y))
                        S+=1-2*e
                    assert F(S,1<<(2*m))==sign
        for t in (0,1):
            for z in range(1<<p):truth.append(t*phase(z,d,K))
        assert max(m.bit_count() for m,v in enumerate(int_anf(truth,p+1)) if v&1)==d+1
        prodmean=F((1<<d)-2,1<<d)**K
        assert F(sum(1-2*phase(z,d,K) for z in range(1<<p)),1<<p)==prodmean
        reports.append((d,K,prodmean))
    return reports

def gowers():
    report=[]
    for d,k in ((2,1),(2,2),(3,2),(3,3),(4,2),(4,3)):
        X=1<<d;w=0
        for I in product(range(X),repeat=k):
            rows=[0]
            for i in I:
                rows+= [x^i for x in rows]
            for x in range(X):
                if sum((s^x)==X-1 for s in rows)&1:w+=1
        p=F(w,X**(k+1))
        assert p>=F(1,X**(k+1)) and p<=F(1,2)
        if d==k:
            full=F(1)
            for j in range(d):full*=1-F(1<<j,X)
            assert p==full
        report.append((d,k,p))
    return report

if __name__=="__main__":
    print("actual triangular controlled phase paths:",physical(),flush=True)
    print("exact nontrivial box-derivative probabilities:",gowers(),flush=True)
    print("bounded-update Gaussian sign obstruction: exact PASS")
