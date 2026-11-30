"""Recover guarded Gaussian fibres by exterior contraction support dimension."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode, not -O.")
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average, gauss,
      ix, lin, mul, odd, out, rank, sample_poly, subst)

def apply(B,x):
    z=0
    for i in ix(x):z^=B[i]
    return z

def space(B):
    t=[0]
    for p in B:t+=[p^u for u in t]
    return t

def contraction(O,v):
    S=set()
    for t in O:
        for i in ix(t&v):S.symmetric_difference_update({t^(1<<i)})
    return S

def support_rank(O):
    rows={}
    for t in O:
        for i in ix(t):
            u=1<<i;h=t^u;rows[h]=rows.get(h,0)^u
    return rank(rows.values())

def recover(F0,n,k):
    d=max((m.bit_count() for m in F0),default=0)
    assert d>=3
    O=[m for m in F0 if m.bit_count()==d]
    tau=k+(comb(k,d-2) if k>=d-2 else 0)
    W=[];B=[];tests=0
    for j in range(n):
        e=1<<j
        for z in space(B):
            v=e^z
            tests+=1
            if support_rank(contraction(O,v))<=tau:
                W.append(v)
                break
        else:
            if len(B)>=k:return None
            B.append(e)
    assert len(W)+len(B)==rank(W+B)==n and tests<=n*(1<<k)
    P=subst(F0,affine_forms(0,W+B,0,n))
    if any((m&((1<<len(W))-1)).bit_count()>2 for m in P):return None
    return W,B,P,tests

def sum_chart(P,nW,nB):
    vals=F(0);m=(1<<nW)-1
    for x in range(1<<nB):
        q=set()
        for j in P:
            t=j>>nW
            if x&t==t:q.symmetric_difference_update({j&m})
        assert all(j.bit_count()<=2 for j in q)
        vals+=gauss(q)
    return vals/(1<<nB)

def qrstar(k,g,p,degree):
    assert degree in (3,4)
    guards=[((1<<g)-1)<<(i*g) for i in range(k)]
    n=k*g
    P=set();Qs=[]
    for i in range(0 if degree==3 else 1,k):
        q={3<<(n+2*j) for j in range(p)}
        n+=2*p
        a=lin(guards[i])
        if degree==4:a=mul(lin(guards[0]),a)
        P^=mul(a,q)
        Qs.append(q)
    return P,n,guards,Qs

def makes():
    rng=Random(389)
    reports=[]
    for deg,k,g,p in ((3,2,2,3),(3,4,5,6),(3,6,3,8),
                      (4,2,2,3),(4,3,6,5),(4,5,7,10)):
        F0,n,guard,Q=qrstar(k,g,p,deg)
        result=recover(F0,n,k)
        assert result is not None
        W,B,P,tests=result
        assert len(B)==k and all(not odd(x&a) for x in W for a in guard)
        O=[m for m in F0 if m.bit_count()==deg]
        tau=k+comb(k,deg-2)
        for j in range(80):
            x=rng.getrandbits(n)
            assert (support_rank(contraction(O,x))<=tau)==all(not odd(x&a) for a in guard)
        m0=(1+F(1,1<<p))/2
        val=m0**k if deg==3 else (1+m0**(k-1))/2
        assert sum_chart(P,len(W),len(B))==val
        if deg==4:
            first=sorted(Q[0])
            E=[(1<<j)|(1<<(g+j))|q for j,q in enumerate(first[:g])]
            assert all(p0 in F0 and p0.bit_count()==4 for p0 in E)
            assert sum(e.bit_count() for e in E)==(sum(E)).bit_count()
        reports.append((deg,k,g,p,n,tests))
    return reports

def varied():
    before=qrstar(2,1,3,4)
    F0,n,guard,_=before
    O=[m for m in F0 if m.bit_count()==4]
    original=[support_rank(contraction(O,x)) for x in range(1<<n)]
    rng=Random(38991)
    for _ in range(35):
        A=[1<<i for i in range(n)] # rows, maps new word to old.
        for j in range(80):
            a,b=rng.sample(range(n),2);A[a]^=A[b]
        P=subst(F0,[lin(x) for x in A])
        result=recover(P,n,2);assert result is not None
        W,R,Q,tests=result
        O=[m for m in P if m.bit_count()==4]
        def image(v):return sum(odd(v&a)<<i for i,a in enumerate(A))
        assert all(not odd(image(w)&a) for w in W for a in guard)
        for x in range(1<<n):
            assert support_rank(contraction(O,x))==original[image(x)]
        assert sum_chart(Q,len(W),len(R))==average(F0,n)
    # Same leading form, but the recovered chart fails the pure free cubic test.
    F0,n,guard,_=qrstar(3,2,5,4)
    assert recover(F0^({7<<6}),n,3) is None
    return 35

if __name__=="__main__":
    print("recovered guarded charts:",makes(),flush=True)
    print("full transformed-rank transport and signed guard trials:",varied(),flush=True)
    print("exterior contraction support chart: exact PASS")
