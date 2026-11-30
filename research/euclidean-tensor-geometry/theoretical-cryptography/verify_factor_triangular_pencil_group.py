#!/usr/bin/env python3
"""Discover all triangular common-radical pencil translations by binary algebra."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations,product
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve, span

from verify_factor_echo_quadratic_aggregation import (
    exact_circuit, fourier, pad, path_echo, split,
)
from verify_factor_signed_multi_orbit import (
    comp, echelon, ev, family, fold, foldsets, indices, par, pow2, reduce, verify,
)

if not __debug__:
    raise RuntimeError("Run without -O.")

def polar(n,f):
    out=[0]*n
    for t in f:
        if t.bit_count()==2:
            i,j=indices(t)
            out[i]^=1<<j
            out[j]^=1<<i
    return out

def app(Q,v):
    return sum(par(row&v)<<i for i,row in enumerate(Q))

def linpoly(mask):
    return {1<<j for j in indices(mask)}

def mul(a,b):
    out=set()
    for x in a:
        for y in b:
            out.symmetric_difference_update([x|y])
    return out

def complete(n,Q,P):
    K=[(r,0) for f in P for r in polar(n,f)]
    _,R=solve(n,K)
    B=polar(n,Q)
    N=solve(n,((r,0) for r in R))[1] # dual complement / Ann(R)
    delta=[]
    for f in P:
        delta.append(solve(n,((r,ev(f,r)^ev(f,0)) for r in R))[0])
    Y=solve(n,K+[(app(B,r),0) for r in R]+[(u,0) for u in delta])[1]
    prods=[(y,l) for y in Y for l in N]
    columns=[linpoly(app(B,r)) for r in R]
    columns+=[mul(linpoly(l),linpoly(app(B,y))|({0} if ev(Q,y)^ev(Q,0) else set()))
              for y,l in prods]
    columns += [p-{0} for p in P]
    rows=defaultdict(int)
    for i,column in enumerate(columns):
        for v in column:
            rows[v]|=1<<i
    _,S=solve(len(columns),((r,0) for r in rows.values()))
    return R,N,prods,S

def unpack(k,S,R,cols,n):
    a=fold(R,k)
    M=[0]*n
    for h,(y,l) in enumerate(cols,len(R)):
        if k>>h&1:
            for j in indices(y):
                M[j]^=l
    v=k>>(len(R)+len(cols))
    F=[linpoly((1<<j)^M[j])|({0} if a>>j&1 else set()) for j in range(n)]
    return v,F,a

def checked_full(n,Q,P):
    R,N,cols,S=complete(n,Q,P)
    decoded=[unpack(z,S,R,cols,n) for z in S]
    Ds=verify(Q,P,[(v,F) for v,F,a in decoded])
    for (v,F,a),(v2,h,H) in zip(decoded,Ds):
        assert v==v2
        assert h==ev(Q,a)^ev(Q,0)^par(sum((0 in f)<<i for i,f in enumerate(P))&v)
        assert H==sum((ev(f,a)^ev(f,0))<<i for i,f in enumerate(P))
    return R,N,cols,S,Ds,decoded

def test_exhaustive():
    rng=Random(337)
    trials=0
    attempts=0
    for n in range(1,6):
        terms=[sum(1<<i for i in c) for j in range(3) for c in combinations(range(n),j)]
        for _ in range(14):
            q={t for t in terms if rng.randrange(2)}
            p=[{t for t in terms if rng.randrange(2)} for j in range(rng.randrange(4))]
            # Keep only independent quadratic parts as in the application.
            sel=[]
            for f in p:
                if len(echelon([sum(1<<j for j,t in enumerate(terms)
                                    if t.bit_count()==2 and t in z) for z in sel+[f]]))>len(sel):
                    sel.append(f)
            p=sel
            R,N,cols,S,Ds,dec=checked_full(n,q,p)
            got={(v,tuple(map(frozenset,F))) for (v,F,a) in
                 (unpack(z,S,R,cols,n) for z in span(S))}
            exp=set()
            for a in span(R):
                for imgs in product(span(R),repeat=len(N)):
                    F=[]
                    for j in range(n):
                        idx=1<<j
                        for y,l in zip(imgs,N):
                            if y>>j&1:
                                idx^=l
                        F.append(linpoly(idx)|({0} if a>>j&1 else set()))
                    attempts+=1
                    PF=[comp(z,F) for z in p]
                    if any((x^y)-{0} for x,y in zip(PF,p)):
                        continue
                    lhs=(comp(q,F)^q)-{0}
                    for t in range(1<<len(p)):
                        if foldsets(p,t)-{0}==lhs:
                            exp.add((t,tuple(map(frozenset,F))))
            assert got==exp
            trials+=1
    return trials,attempts

def signed_average(n,Q,P,raw):
    R,N,cols,S,D,params=raw
    shifts=echelon(v for v,_,_ in D)
    V=shifts[:]
    ext=[]
    for j in range(len(P)):
        if len(echelon(V+[1<<j]))>len(V):
            V.append(1<<j)
            ext.append(1<<j)
    def proj(a):
        vals=[x[2] for x in params]
        return fold(vals,a)
    def spin(a):
        a0=proj(a)
        v=fold([x[0] for x in params],a)
        return ev(Q,a0)^ev(Q,0)^(0 in foldsets(P,v))
    G=0
    for t in span(ext):
        u=gauss(len(D),lambda a:spin(a)^par(t&fold([h for v,e,h in D],a)))
        G += u*gauss(n,lambda x:ev(Q^foldsets(P,t),x))
    G*=pow2(-len(ext)-len(D)-n)
    return G,len(shifts)

def test_echo():
    samples=hard=with_shifts=0
    rng=Random(3372)
    for _ in range(80):
        n=3 if rng.randrange(2) else 4
        U=[]
        for j in range(rng.randrange(2,8)):
            k=rng.randrange(3)
            if k==2 and sum(op=='T' for op,*_ in U)<2:
                U.append(('T',*rng.sample(range(n),3)))
            else:
                U.append(('H',rng.randrange(n)))
        t=rng.randrange(n)
        E=U+[('P',t)]+list(reversed(U))
        N,H,f=path_echo(n,list(pad(E)))
        x,Q,P=split(N,f)
        ans=exact_circuit(n,U,t)
        cert=checked_full(x,Q,P)
        out,r=reduce(Q,P,x,cert[4])[:2]
        assert out*pow2(N-H//2)==ans
        samples+=1
        hard+=bool(P)
        with_shifts+=bool(r)
        if x<=24:
            out2,r2=signed_average(x,Q,P,cert)
            assert out2==out and r2==r
    return samples,hard,with_shifts

def special():
    n,Q,P,_=family(24)
    C=checked_full(n,Q,P)
    r=len(echelon(v for v,b,h in C[4]))
    # Sum using full discovered group, not original handpicked generators.
    assert r==24
    ans,*_=reduce(Q,P,n,C[4])
    assert ans==pow2(-72)
    return len(C[3]),r

def main():
    a,b=test_exhaustive()
    c,d,e=test_echo()
    f,g=special()
    print("PASS",a,"small complete sets",b,"brute candidate maps;",c,
          "real echoes,",d,"with cubic terms,",e,"with discovered shifts;",
          f,"basis symmetries generating",g,"independent shifts in wide stress test")
if __name__=="__main__":
    main()
