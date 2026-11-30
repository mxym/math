"""Exact minimum single affine Gaussian leaves and codimension-FPT search."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from random import Random

from verify_factor_fixed_affine_guard_search import (
    affine, affine_forms, average, contraction, contraction_matrix, delta,
    directions, divided, echelon, gauss, ix, out, parts, residuals, sample_poly,
    space, spaces, subst, wedge_ann,
)

def mask(*indices):
    return sum(1 << j for j in indices)

def degree(P):
    return max((u.bit_count() for u in P), default=0)

def choices(T,q):
    S=echelon(contraction_matrix(T).values())
    assert S
    if degree(T)==2:
        return set(space(S)[1:]) if len(S)<=2*q else set()
    if len(S)<=q:
        return set(space(S)[1:])
    bases=directions(T)[:q+1]
    assert len(bases)==q+1
    out=set()
    for x in space(bases)[1:]:
        U=contraction(T,x)
        assert U and degree(U)==degree(T)-1
        out.update(choices(U,q))
    return out

def restrict(P,n,g,b):
    o,W=affine(((g,b),),n)
    assert len(W)==n-1
    return subst(P,affine_forms(o,W,0,n))

def find(P,n,k,nonzero=False):
    dead=set()
    def visit(P,n,k):
        d=degree(P)
        if d<=2:
            if not nonzero or gauss(P):
                return ()
            if k:
                B=echelon(contraction_matrix({t for t in P if t.bit_count()==2}).values())
                _,R=affine(tuple((v,0) for v in B),n)
                g,_=affine(tuple((v,out(P,v)^out(P,0)) for v in R),n)
                assert g and any(out(P,v)^out(P,0) for v in R)
                P0,P1=(restrict(P,n,g,b) for b in (0,1))
                assert gauss(P0)==-gauss(P1) and gauss(P0)
                return ((g,0),)
            return None
        if not k:
            return None
        key=(frozenset(P),n,k)
        if key in dead:
            return None
        cand=choices({u for u in P if u.bit_count()==d},k)
        for g in sorted(cand):
            for b in (0,1):
                Q=visit(restrict(P,n,g,b),n-1,k-1)
                if Q is not None:
                    return ((g,b),)+Q
        dead.add(key)
        return None
    return visit(P,n,min(k,n))

def brute(P,n,k,nonzero):
    for B in spaces(n,k):
        for z in range(1 << k):
            o,W=affine(tuple((g,z>>i&1) for i,g in enumerate(B)),n)
            V=[out(P,o^v) for v in space(W)]
            if nonzero and 2*sum(V)==len(V):
                continue
            V=list(V)
            for i in range(n-k):
                for j in range(1 << (n-k)):
                    if j>>i&1:
                        V[j]^=V[j^(1<<i)]
            if all(not t or j.bit_count()<=2 for j,t in enumerate(V)):
                return True
    return False

def small():
    rc=Random(393);hist=Counter()
    for j in range(60):
        n=3+j%3
        P=sample_poly(n,rc,3+j%3)
        if j%5==0:
            P={1}
        elif j%5==1:
            P^={7}
        for nz in (False,True):
            k=next(k for k in range(n+1) if brute(P,n,k,nz))
            if k:
                assert find(P,n,k-1,nz) is None
            S=find(P,n,k,nz)
            assert S is not None and len(S)==k
            Q=P.copy()
            for i,(g,b) in enumerate(S):
                Q=restrict(Q,n-i,g,b)
            assert degree(Q)<=2 and (not nz or gauss(Q)==average(Q,n-k)!=0)
            hist[nz,k]+=1
    # A degree-four top symbol vanishes on this fixed direction, but only
    # the translate of affine value 1 kills the added cubic without a second guard.
    f={15,7}
    assert degree(restrict(f,4,8,0))==3 and degree(restrict(f,4,8,1))==0
    return dict(sorted(hist.items()))

def gamma_top(Om,n):
    C={0};r=0;E=[]
    for V,T,S in parts(Om,n):
        k=max(j for j in range(1,len(V)//4+1) if divided(T,j))
        H={mask(*[V[i] for i in ix(p)]) for p in divided(T,k)}
        C={u|v for u in C for v in H};r+=k;E.append(k)
    return r,C,E

def actual():
    results=[]
    for w,f,a,d,g in residuals():
        n=a+d
        Om={t for t in f if t.bit_count()==4}
        cubic={t for t in f if t.bit_count()==3}
        S=sum(C for V,T,C in parts(Om,n))
        L=((1<<n)-1)^S
        r,G,E=gamma_top(Om,n)
        if w==9:
            T=mask(18,45,46)
            assert (n,g,L,r,E)==(47,19,T|mask(27,29),10,[1,1,1,2,3,1,1])
            D=[27,29];pairs=[(27,29,8)]
            cases=[([8],[17,36,42],9,2)]
            J=[0,2,5,7,8,10,11,12,18,20,36,44]
            k=12;val=F(1,16384)
        else:
            assert w==12
            T=mask(0,29,31)
            assert (n,g,L,r,E)==(60,24,T|mask(36,38,39,40),12,[1,4,1,1,2,1,1,1])
            D=[36,38,39,40];pairs=[(36,38,11),(39,40,10)]
            cases=[([10,11],[13,19,45],11,4),([10],[13,19,45],11,6)]
            J=[8,10,11,12,19,27,28,30,31,37,46,53,54,56,58]
            k=15;val=F(1,262144)
            annih=wedge_ann(G,n)
            assert all(not u>>11&1 for u in annih)
            assert not any((u&mask(36,38)) and not u&mask(11,51) for u in cubic)
        assert {u for u in cubic if u&T}=={T} and len(set(D))==len(D)
        Dm=mask(*D)
        assert {u for u in cubic if (u&Dm).bit_count()>=2}=={mask(i,j,t) for i,j,t in pairs}
        for i,j,t in pairs:
            assert (delta(delta(f,1<<i),1<<j)-{0})=={1<<t}
        for removed,free,krep,size in cases:
            R=mask(*removed)
            r2,H,_=gamma_top({u for u in Om if not u&R},n)
            M=mask(*free)
            assert (r2,len(H))==(krep,size)
            assert M in cubic and M&S==M and not M&R
            assert all(u&M!=M for u in Om)
            A=wedge_ann(H,n)
            assert all(not u&M for u in A)
        assert len(J)==k
        A=mask(*J)
        Q={u for u in f if not u&A}
        assert degree(Q)==2 and gauss(Q)==val
        results.append((w,n,k,val,F(1<<g,1<<k)*val))
    return results

if __name__=="__main__":
    print("single-leaf FPT and nonzero variant against exhaustive truth tables:",small(),flush=True)
    print("echo width, path bits, exact min codim, conditional bias, physical contribution:",actual(),flush=True)
    print("single affine Gaussian leaf search: exact PASS")
