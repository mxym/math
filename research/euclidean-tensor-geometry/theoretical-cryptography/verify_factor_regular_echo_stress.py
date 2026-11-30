#!/usr/bin/env python3
"""Stress separated proofs on regular IQP phases and Hadamard-interleaved echoes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve
from verify_factor_echo_quadratic_aggregation import exact_circuit, path_echo
from verify_factor_fibre_displacements import affine_coordinates, complement, symp_pairs
from verify_factor_signed_multi_orbit import comp, echelon, ev, indices, par, pow2
from verify_factor_triangular_pencil_group import app, linpoly, mul, polar

if not __debug__:
    raise RuntimeError("Run without -O.")

def radical(n,terms):
    rows={}
    for t in terms:
        if t.bit_count()==3:
            for i in indices(t):
                m=1<<i
                rows[t^m]=rows.get(t^m,0)^m
    return solve(n,((v,0) for v in rows.values()))[1]

def exact_radical(n,f):
    expo=0
    eliminated=0
    while n:
        R=radical(n,f)
        if not R:
            return n,f,expo,eliminated
        X=complement(n,R,[1<<j for j in range(n)])
        d=len(X)
        g=comp(f,affine_coordinates(n,0,X+R))
        outside=(1<<d)-1
        assert not any(t.bit_count()==3 and t&~outside for t in g)
        B=polar(n,{p for p in g if p.bit_count()<=2})
        pairs,K=symp_pairs(B,[1<<j for j in range(d,n)])
        def char(a):
            return app(B,a)&outside,ev(g,a)^ev(g,0)
        def ap(a):
            M,l=char(a)
            return linpoly(M)|({0} if l else set())
        sol=solve(d,[char(v) for v in K])
        if sol is None:
            return 0,None,expo,eliminated+len(R)
        origin,dirs=sol
        phi={t for t in g if not t&~outside}
        for a,b in pairs:
            phi^=mul(ap(a),ap(b))
        f=comp(phi,affine_coordinates(d,origin,dirs))
        expo-=len(pairs)+d-len(dirs)
        eliminated+=n-len(dirs)
        n=len(dirs)
    return n,f,expo,eliminated

def incidence(n,f):
    ts=[p for p in f if p.bit_count()==3]
    deg=Counter(i for t in ts for i in indices(t))
    opp=Counter(t^(1<<i) for t in ts for i in indices(t))
    private=Counter(i for t in ts for i in indices(t) if opp[t^(1<<i)]==1)
    return max(deg.values(),default=0),[private.get(i,0) for i in range(n)]

def dyadic_upper(q,d,prec=16):
    assert q>=0 and d>0
    a,b=0,1<<prec
    threshold=1<<(prec*d)
    while b-a>1:
        c=(a+b)//2
        if pow(c,d)<<q >= threshold:
            b=c
        else:
            a=c
    return Fraction(b,1<<prec)

def rank_screen2(n,f,expo):
    # Squares the physical Frobenius/Cauchy upper bound.
    delta,counts=incidence(n,f)
    if not delta:
        return pow2(2*expo)
    products={k:(1+dyadic_upper(k,4*delta*delta))/2 for k in set(counts)}
    a=pow2(2*expo)
    for d in counts:
        a*=products[d]
    return a

def restrict(n,phi,i,b):
    X=[1<<j for j in range(n) if j!=i]
    return comp(phi,affine_coordinates(n,b<<i,X))

def recurse(n,f,expo,depth,delta2):
    """All strings returned are exact dyadics and certified widths."""
    n,f,e,h=exact_radical(n,f)
    expo+=e
    if f is None:
        return Fraction(0),Fraction(0),1,0
    if not any(p.bit_count()==3 for p in f):
        return gauss(n,lambda u:ev(f,u))*pow2(expo-n),Fraction(0),1,0
    if rank_screen2(n,f,expo)<=delta2**2:
        return Fraction(0),delta2,1,1
    if not depth:
        return Fraction(0),pow2(expo),1,0
    ts=[x for x in f if x.bit_count()==3]
    piv=max(range(n),key=lambda j:sum(x>>j&1 for x in ts))
    vals=[recurse(n-1,restrict(n,f,piv,b),expo-1,depth-1,delta2) for b in (0,1)]
    return (sum(v[0] for v in vals),sum(v[1] for v in vals),
            1+sum(v[2] for v in vals),sum(v[3] for v in vals))

def matching(n,rng):
    for _ in range(200000):
        union=set()
        spans=[]
        for _ in range(3):
            p=list(range(n))
            rng.shuffle(p)
            T=[tuple(p[i:i+3]) for i in range(0,n,3)]
            cross={tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if cross&union:
                break
            spans.append(T)
            union |= cross
        if len(spans)==3:
            return spans
    raise AssertionError("could not sample a linear regular instance")

def check_ordinary(n,hyper):
    f={sum(1<<x for x in t) for block in hyper for t in block}
    assert not radical(n,f)
    assert incidence(n,f)==(3,[3]*n)
    ordinary=pow2(-n)*sum(1-2*ev(f,a) for a in range(1<<n))
    ceil=rank_screen2(n,f,0)
    assert ordinary*ordinary <= ceil
    return ordinary

def actual(n,M,rng,rounds=1,full=False):
    U=[('H',i) for i in range(n)]
    for layer in range(3*rounds):
        U+= [('T',*t) for t in M[layer%3]]
        if layer+1<3*rounds:
            U+= [('H',i) for i in range(n) if full or rng.randrange(2)]
    t=rng.randrange(n)
    U += [('H',t)]
    val=exact_circuit(n,U,t)
    N,H,f=path_echo(n,U+[('P',t)]+list(reversed(U)))
    big=N-H//2
    R=len(radical(N,f))
    left,fr,e,el=exact_radical(N,f)
    gr=big+e
    remain=0 if fr is None else sum(p.bit_count()==3 for p in fr)
    pred,err,num,drops=recurse(N,f,big,4,Fraction(1,1024))
    assert abs(val-pred)<=err
    if left<=15 and fr is not None:
        direct=sum(1-2*ev(fr,xx) for xx in range(1<<left))*pow2(gr-left)
        assert direct==val
    if fr is None:
        delta,private,dm=0,0,0
    else:
        delta,counts=incidence(left,fr)
        private=sum(counts)
        touched=0
        dm=0
        for P in sorted(v for v in fr if v.bit_count()==3):
            if not P&touched:
                dm+=1
                touched|=P
    return N,big,R,left,gr,remain,num,drops,val,err,delta,private,dm,t

def main():
    rng=Random(340)
    for n in (9,12,15):
        for j in range(5):
            M=matching(n,rng)
            ordinary=check_ordinary(n,M)
            stats=actual(n,M,rng)
            print("PASS",n,j,"IQP bias",ordinary,"; echo (N,expΓ,R,resN,resExp,cubics,nodes,tailDrops,exact,error,deg,privatePairs,greedyMatchedCubics,target)=",
                  *stats)
    for n,rounds in ((9,2),(9,3),(12,2),(12,3),(15,2),(15,3)):
        M=matching(n,rng)
        stats=actual(n,M,rng,rounds,True)
        print('DEEP',n,rounds,'full alternating layers:',*stats,'matchings=',M)
    # Unit-test an actual zero-trim leaf with nonzero cubic residual.
    # The scale is deliberately small; hidden polynomial structure does
    # not make a high-amplification leaf small by decree.
    M=matching(9,rng)
    f={sum(1<<x for x in t) for block in M for t in block}
    v,e,no,d=recurse(9,f,-12,0,Fraction(1,1024))
    assert (v,e,no,d)==(0,Fraction(1,1024),1,1)
    print("PASS physical comparisons and a certified cubic zero leaf")
if __name__=="__main__":
    main()
