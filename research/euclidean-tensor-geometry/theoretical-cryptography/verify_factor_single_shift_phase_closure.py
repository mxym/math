#!/usr/bin/env python3
"""Exact checker of the flat third-level closure of a shift Pauli projection."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import parity
from verify_factor_bounded_rank_readout_pencil import acc, basis, conjugate, mul8, rowrank
from verify_factor_variation_rank_projected_state import coords


def mobius(vals,mod):
    v=list(vals)
    for j in range(len(v).bit_length()-1):
        for i in range(len(v)):
            if i>>j&1:
                v[i]=(v[i]-v[i^(1<<j)])%mod
    return v


def third(vals):
    return all(x==0 or (d<=3 and x%(1<<max(0,d-1))==0)
               for i,x in enumerate(mobius(vals,8)) if (d:=i.bit_count()))


def form_rank(v):
    n=len(v).bit_length()-1
    q=mobius(v,2)
    assert all(not x or i.bit_count()<=2 for i,x in enumerate(q))
    return rowrank(sum(q[(1<<j)|(1<<i)]<<j for j in range(n) if j!=i)
                   for i in range(n))


def comp(d):
    """Apply the stated criterion independently of direct projected amplitudes."""
    m=len(d).bit_length()-1
    vals=set(d)
    if vals=={4}:
        return None,"zero"
    for k in (1,3):
        if vals<={k,8-k}:
            s=[int(x==8-k) for x in d]
            assert all(not t or j.bit_count()<=1 for j,t in enumerate(mobius(s,2)))
            return list(range(len(d))),("odd",k,[-k*x%8 for x in s])
    if vals<={0,4}:
        q=[x//4 for x in d]
        r=form_rank(q)
        rad=[v for v in range(len(d)) if all(q[v]^q[1<<i]^q[v^(1<<i)]^q[0]==0
                                          for i in range(m))]
        clean=all(q[v]==q[0] for v in rad)
        S=[j for j,x in enumerate(q) if not x]
        if r==0 or (r==2 and clean and 4*len(S)==len(q)):
            return S,("sign",0,[0]*len(S))
        return None,"nonaffine"
    if vals<={2,4,6}:
        S=[j for j,x in enumerate(d) if x!=4]
        y0=S[0]
        B=basis(y^y0 for y in S)
        C=[v^y0 for v in coords(B)]
        assert set(C)==set(S)
        s=[int(d[j]==6) for j in C]
        r=form_rank(s)
        if r<=2:
            return C,("even",2,[-2*x%8 for x in s])
        return None,"quartic"
    return None,"unequal"


def actual(d,p):
    N=len(d)
    raw=[acc([p[y],p[y]+d[y]]) for y in range(N)]
    support=[y for y,t in enumerate(raw) if t!=(0,)*4]
    if not support:
        return None,"zero"
    md=[mul8(raw[y],conjugate(raw[y])) for y in support]
    if len(set(md))!=1:
        return None,"unequal"
    y0=support[0]
    B=basis(y^y0 for y in support)
    S=[v^y0 for v in coords(B)]
    if set(S)!=set(support):
        return None,"nonaffine"
    phases=[]
    for y in S:
        q=[j for j in range(8) if mul8(raw[y0],acc([j]))==raw[y]]
        assert len(q)==1
        phases.append(q[0])
    return (S,"flat") if third(phases) else (None,"quartic")


def test(d,p,rng):
    assert third(p)
    S,a=comp(d)
    B,b=actual(d,p)
    assert (S is None)==(B is None)
    if S is None:
        assert a==b
    else:
        typ,k,ss=a
        assert set(S)==set(B)
        c=acc([0,k])
        for y,s in zip(S,ss):
            assert mul8(c,acc([s+p[y]]))==acc([p[y],p[y]+d[y]])
    # Verify exact shift-gauge choice using a different Hermitian Pauli sign/character.
    h=rng.randrange(4)
    k=h%4
    ax=k%2
    w=rng.randrange(len(d))
    def D(y):
        return (2*k+4*ax+4*parity(w&y))%8
    for y in range(len(d)):
        A=p[y]
        B1=(p[y]+d[y]+D(y))%8
        raw0=acc([A,(B1+2*k+4*parity(w&y))%8])
        raw1=acc([B1,(A+2*k+4*ax+4*parity(w&y))%8])
        fact=acc([p[y],p[y]+d[y]])
        assert raw0==fact and raw1==mul8(fact,acc([D(y)]))
    return a if isinstance(a,str) else a[0]


def random_phase(n,rng):
    rr={0:rng.randrange(8)}
    for i in range(1,1<<n):
        s=i.bit_count()
        if s<=3:
            rr[i]=rng.randrange(1<<(4-s))<<(s-1)
    return [sum(v for i,v in rr.items() if i&y==i)%8 for y in range(1<<n)]


def make_delta(n,c,linear,quad):
    return [(c+2*sum(a for i,a in enumerate(linear) if y>>i&1)
             +4*sum(1 for i,j in quad if y>>i&1 and y>>j&1))%8
            for y in range(1<<n)]


def main():
    rng=Random(240)
    count={}
    for n in range(4):
        pairs=[(i,j) for i in range(n) for j in range(i)]
        for c in range(8):
            for L in product(range(4),repeat=n):
                for S in product(range(2),repeat=len(pairs)):
                    d=make_delta(n,c,L,[p for p,s in zip(pairs,S) if s])
                    kind=test(d,random_phase(n,rng),rng)
                    count[kind]=count.get(kind,0)+1
    for n in (4,5):
        for it in range(240):
            l=rng.choices(range(4),k=n) if it%3 else [2*rng.randrange(2) for _ in range(n)]
            pairs=[(i,j) for i in range(n) for j in range(i) if rng.randrange(2)]
            d=make_delta(n,2 if it%3==0 else rng.randrange(8),l,pairs)
            kind=test(d,random_phase(n,rng),rng)
            count[kind]=count.get(kind,0)+1
    d=make_delta(4,2,[0]*4,[(0,1),(2,3)])
    assert test(d,[0]*16,rng)=="quartic"
    q=make_delta(4,4,[0]*4,[(0,1)])
    # Gadget phase (a b c)+(1+b)d e, r=4 after eliminating a.
    p=[4*((1^(y&1))*parity(((y>>2)&1)*((y>>3)&1)))%8 for y in range(16)]
    assert test(q,p,rng)=="sign"
    print("PASS: %d exact projection closure checks; category counts %s; shift gauge,"
          " rank-four obstruction and conditional marker" %(sum(count.values()),sorted(count.items())))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
