#!/usr/bin/env python3
"""Exact tails and parameter choices for the all-bias subexponential estimator."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from verify_factor_phase_graph_bounded_degree import rank, walsh, phase, finish_rank, make_B
from verify_factor_weighted_quadratic_phase import Z, I, r, plus, mul, sub, norm2, prod, scale, sum_

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def ceil(x):return -((-x.numerator)//x.denominator)
def dparam(n,ell,d):
    b=(n+1).bit_length()
    den=2**(d+2)
    while (n+1)*b>ell*den**3:den*=2
    return F(1,den),b

def count_law(p):
    C=[F(1)]
    for q in p:
        R=[F(0)]*(len(C)+1)
        for j,p0 in enumerate(C):
            R[j]+=p0*(1-q);R[j+1]+=p0*q
        C=R
    return C

def param_cases(rng):
    for i in range(80):
        n=2+rng.randrange(10**12);d=1+rng.randrange(3)
        ell=1+rng.randrange(max(1,n//10**5))
        u,b=dparam(n,ell,d)
        base=F(ell,(n+1)*b)
        if u==F(1,1<<(d+2)):
            assert u**3<=base
        else:
            assert u**3<=base<(2*u)**3
    for _ in range(36):
        n=rng.randrange(12,70);d=1+rng.randrange(3)
        u=F(1,2**rng.randrange(d+5,d+10))
        ell=rng.randrange(1,7)
        p=[rng.randrange(1,2**d+1)*u for i in range(n)]
        C=count_law(p)
        K=ceil(2**(d+1)*n*u)+ell
        assert sum(C)==1 and sum(C[K+1:])<=F(1,1<<ell)
        assert sum(j*m for j,m in enumerate(C))==sum(p)
    return 116

def exact_word_case(rng,most_rare):
    n=11 if most_rare else 6
    d=1
    P=[F(rng.randrange(1,4),1<<19) for j in range(n)]
    if not most_rare:
        P[:3]=[F(1,2),F(1,3),F(3,8)]
    E=[(j,k) for j,k in combinations(range(n),2) if rng.randrange(2)==0]
    L=[rng.randrange(4) for j in range(n)]
    delta=F(1,512)
    D=[j for j,v in enumerate(P) if v>=delta]
    B=[j for j in range(n) if j not in D]
    DE=[(D.index(j),D.index(k)) for j,k in E if j in D and k in D]
    C=walsh([L[j] for j in D],DE)
    ell=3
    K=ceil(2**(d+1)*n*delta)+ell
    val=Z;true=Z
    EBC=[(j,k) for j,k in E if j in B and k in B]
    mask=lambda V,w:sum(1<<j for i,j in enumerate(V) if w>>i&1)
    p=lambda V,w:prod(r(P[j] if w>>i&1 else 1-P[j]) for i,j in enumerate(V))
    for y in range(1<<len(B)):
        S=mask(B,y)
        truth=sum_(mul(p(D,x),phase(S|mask(D,x),L,E)) for x in range(1<<len(D)))
        a=phase(S,[v if j in B else 0 for j,v in enumerate(L)],EBC)
        hits=sum((sum((S>>k&1) if j==u and k in B else
                      (S>>j&1) if k==u and j in B else 0 for j,k in E)%2)<<i
                 for i,u in enumerate(D))
        q=sum_(mul(c,prod(r(1-P[j]+(-1)**(((y0^hits)>>i)&1)*P[j])
                          for i,j in enumerate(D))) for y0,c in C.items())
        assert mul(a,q)==truth
        true=plus(true,mul(p(B,y),truth))
        if y.bit_count()<=K: val=plus(val,mul(p(B,y),mul(a,q)))
    tail=sum(count_law([P[j] for j in B])[K+1:])
    assert norm2(sub(val,true))<=tail**2 and tail<=F(1,1<<ell)
    return len(B)>K, len(C)

if __name__=="__main__":
    rng=Random(594342)
    count=param_cases(rng)
    checks=[exact_word_case(rng,j%3==0) for j in range(24)]
    assert any(a for a,_ in checks) and max(b for _,b in checks)>1
    print("PASS",{"quantitative_parameters_and_tails":count,
                  "full_rational_cases":len(checks),"truncated_rare_words":sum(a for a,_ in checks),
                  "largest_finite_fourier_support":max(b for _,b in checks)})
