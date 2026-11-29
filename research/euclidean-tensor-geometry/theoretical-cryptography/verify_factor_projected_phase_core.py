#!/usr/bin/env python3
"""Exact checks for phase-core and Pauli syndrome normalization."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity
from verify_factor_bounded_rank_readout_pencil import (
    K, acc, basis, mul8, reps, rowrank, scale,
)
from verify_factor_variation_rank_projected_state import coords, extract_qf, folded_h


def unsigned(n):
    return [(x,z,((x&z).bit_count()%4)) for x,z in
            product(range(1<<n),repeat=2)]


def neg(q):
    return q[0],q[1],(q[2]+2)%4


def group(gs):
    h={(0,0,0)}
    for g in gs:
        assert all(not comm(g,x) for x in h)
        h|={mul(g,x) for x in h}
    return h


def phase_poly(axes,y):
    return sum(-t*parity(a&y) for a,t in axes)%8


def phase_action(q,y):
    return (2*q[2]+4*parity(q[0]&(y^q[1])))%8


def contained_action(p,n,z):
    first=p(0)%8
    assert first%2==0
    x=0
    for i in range(n):
        dw=(p(1<<i)-first)%8
        assert dw in (0,4)
        x|=(dw//4)<<i
    q=(x,z,(first//2-2*parity(x&z))%4)
    assert all(phase_action(q,i)==p(i)%8 for i in range(1<<n))
    return q


def expval(P,q):
    return acc(phase_action(q,y)+P[y]-P[y^q[1]] for y in range(len(P)))


def normproj(P,H,O):
    # numerator and denominator with the same dyadic normalization.
    D=tuple(sum(v[j] for v in [expval(P,h) for h in H]) for j in range(4))
    if any(comm(O,h) for h in H):
        return (0,0,0,0),D
    N=tuple(sum(v[j] for v in [expval(P,mul(O,h)) for h in H]) for j in range(4))
    return N,D


def check_equiv(N,D,N2,D2):
    assert mul8(N,D2)==mul8(N2,D)
    assert bool(any(D))==bool(any(D2))


def normalize_phase(n,axes):
    P=[phase_poly(axes,y) for y in range(1<<n)]
    W=[b for b in range(1<<n) if not rowrank(K(n,axes,b))]
    wb=basis(W)
    zz=basis([*wb,*(1<<i for i in range(n))])
    M=coords(zz)
    inv={q:i for i,q in enumerate(M)}
    s=len(wb)
    d=n-s
    S=[]
    for z in wb:
        q=contained_action(lambda y:P[y^z]-P[y],n,z)
        assert expval(P,q)==(1<<n,0,0,0)
        S.append(q)
    sg=group(S)
    allS=set()
    for q in unsigned(n):
        g=expval(P,q)
        if g==(1<<n,0,0,0):
            allS.add(q)
        if g==(-(1<<n),0,0,0):
            allS.add(neg(q))
    assert sg==allS
    core=[P[M[y<<s]] for y in range(1<<d)]
    theta=[(P[y]-core[b>>s])%8 for b,y in enumerate(M)]
    extract_qf(theta)
    def carry(q):
        z=inv[q[1]]
        p=contained_action(lambda b:phase_action(q,M[b])+theta[b]-theta[b^z],n,z)
        if p[0]&((1<<s)-1):
            return None
        return p[0]>>s,p[1]>>s,p[2]
    return P,core,S,carry


def hank(hs,S):
    r=0
    dirs=[]
    vv=[]
    for h in hs:
        v=sum(comm(h,c)<<j for j,c in enumerate(S))
        rr=rowrank(vv+[v])
        if rr>r:
            vv.append(v)
            dirs.append(h)
            r=rr
    gs=group(S)
    cs=[next(g for g in gs if all(comm(g,a)==int(i==j) for j,a in enumerate(dirs)))
        for i in range(r)]
    H=group(hs)
    H0={h for h in H if not any(comm(h,s) for s in S)}
    assert len(H)==len(H0)*(1<<r)
    factors=[mul(h,s) for h,s in zip(dirs,cs)]
    assert all(not comm(h,s) for h,s in product(factors,repeat=2))
    return H,H0,factors


def acted(factors,O):
    for g in factors:
        if comm(g,O):
            O=neg(mul(g,O))
    return O


def affine_strip(P,H,O):
    n=len(P).bit_length()-1
    D0=[h for h in H if h[1]==0]
    supp=[y for y in range(1<<n) if all(phase_action(h,y)==0 for h in D0)]
    if not supp:
        return (0,0,0,0),(0,0,0,0),0
    y0=supp[0]
    vs=coords(basis(y^y0 for y in supp))
    at={v:i for i,v in enumerate(vs)}
    dd=len(vs).bit_length()-1
    assert sorted(supp)==sorted(y0^v for v in vs)
    def carry(h):
        if h[1] not in at:
            return None
        return contained_action(lambda a:phase_action(h,vs[a]^y0),dd,at[h[1]])
    rest={carry(h) for h in H}
    assert None not in rest and len(rest)*len(D0)==len(H)
    newO=carry(O)
    nn,nd=normproj([P[y0^v] for v in vs],rest,(0,0,0) if newO is None else newO)
    return ((0,)*4 if newO is None else nn),nd,len(D0).bit_length()-1


def run_case(n,axes,hs,Os):
    P,core,S,carry=normalize_phase(n,axes)
    H,H0,C=hank(hs,S)
    H1={carry(h) for h in H0}
    assert None not in H1
    if (0,0,2) in H1:
        assert not any(normproj(P,H,(0,0,0))[1])
        return len(C),len(S),0
    m=len(core).bit_length()-1
    branch=0
    for O in Os:
        N,D=normproj(P,H,O)
        E=acted(C,O)
        N0,D0=normproj(P,H0,E)
        check_equiv(N,D,N0,D0)
        assert D==D0
        Q=carry(E)
        N1,D1=normproj(core,H1,(0,0,0) if Q is None else Q)
        assert scale(D0,(1<<m)*len(H1))==scale(D1,(1<<n)*len(H0))
        if Q is None:
            assert N0==(0,0,0,0)
            continue
        check_equiv(N0,D0,N1,D1)
        N2,D2,branch=affine_strip(core,H1,Q)
        check_equiv(N1,D1,N2,D2)
        assert D1==scale(D2,1<<branch)
    return len(C),len(S),branch


def main():
    rng=Random(239)
    ca=co=st=dg=0
    for n in range(1,5):
        p=unsigned(n)
        for i in range(30):
            A=[(rng.randrange(1<<n),rng.randrange(8)) for _ in range(rng.randrange(10))]
            H=folded_h(n,rng.randrange(n+1),rng,p)
            C,S,D=run_case(n,A,H,rng.choices(p,k=5))
            ca+=1
            co+=C
            st+=S
            dg+=D
    for r in (1,2):
        n=2*r
        a=[(1<<i,1) for i in range(r)]+[(1<<i,1) for i in range(r,n) for _ in range(2)]
        h=[(0,(1<<i)|(1<<(i+r)),0) for i in range(r)]
        p=unsigned(n)
        assert rowrank(K(n,a,(1<<n)-1))==r
        C,S,D=run_case(n,a,h,p[:12])
        assert C==S==r
        P,core,ss,_=normalize_phase(n,a)
        hh,_,ff=hank(h,ss)
        Y=(1,1,1)
        for z in ff:
            if comm(z,Y):
                Y=mul(z,Y)
        num,den=normproj(P,hh,Y)
        assert scale(mul8(num,num),2)==mul8(den,den) and any(num)
    # Independent diagonal constraints remove high-rank derivatives by restricting
    # an affine phase slice before extracting newly created stabilizers.
    for r in (1,2):
        n=2*r+1
        aa=[]
        for i in range(r):
            a,b,c=1,1<<(i+1),1<<(i+r+1)
            aa += [(a,-1),(b,-1),(c,-1),(a^b,1),(a^c,1),(b^c,1),(a^b^c,-1)]
        P,core,S,_=normalize_phase(n,aa)
        assert not S and rowrank(K(n,aa,1))==2*r
        hs=[(1<<i,0,0) for i in range(1,r+1)] + [(1,1,1)]
        N,D,u=affine_strip(P,group(hs),(1,1,1))
        assert u==r and N==D and any(D)
    print("PASS: %d state/check examples, %d coherent checks removed, "
          "%d exact stabilizer dimensions and %d diagonal checks; strict family"
          %(ca,co,st,dg))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
