#!/usr/bin/env python3
"""Exact replay of joint Gauss elimination and complete fibre displacement discovery."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve, span
from verify_factor_echo_quadratic_aggregation import exact_circuit, pad, path_echo, split
from verify_factor_signed_multi_orbit import comp, echelon, ev, fold, indices, par, pow2
from verify_factor_triangular_pencil_group import app, linpoly, mul, polar

if not __debug__:
    raise RuntimeError("Run without -O.")

def basis_order(ds,r):
    piv={}
    shifts=[]
    hidden=[]
    mask=(1<<r)-1
    for x in ds:
        while x&mask:
            i=(x&mask).bit_length()-1
            if i not in piv:
                piv[i]=x
                shifts.append(x)
                break
            x^=piv[i]
        else:
            hidden.append(x)
    return shifts,hidden

def complement(n,old,vecs):
    base=echelon(old)
    out=[]
    for x in vecs:
        nxt=echelon(base+[x])
        if len(nxt)>len(base):
            out.append(x)
            base=nxt
    return out

def affine_coordinates(n,origin,ds):
    return [linpoly(sum(((v>>i)&1)<<j for j,v in enumerate(ds))) |
            ({0} if origin>>i&1 else set()) for i in range(n)]

def symp_pairs(B,R):
    R=R[:]
    pairs=[]
    while True:
        e=next(((y,z) for y,z in combinations(R,2) if par(app(B,y)&z)),None)
        if e is None:
            return pairs,R
        y,z=e
        pairs.append((y,z))
        R=[x^(y if par(app(B,z)&x) else 0)^(z if par(app(B,y)&x) else 0)
           for x in R if x not in e]

def joint(n,Q,P,chirp=()):
    r=len(P)
    R=solve(n,((v,0) for f in P for v in polar(n,f)))[1]
    X=complement(n,R,[1<<i for i in range(n)])
    dx=len(X)
    B=polar(n,Q)
    pairs,K=symp_pairs(B,R)
    def char(v):
        vv=app(B,v)
        L=sum((ev(f,v)^ev(f,0))<<i for i,f in enumerate(P))
        L ^= sum(par(x&vv)<<(r+j) for j,x in enumerate(X))
        return L,ev(Q,v)^ev(Q,0)
    def ap(v):
        mask,c=char(v)
        return linpoly(mask)|({0} if c else set())
    Z=solve(r+dx,[char(y) for y in K])
    if Z is None:
        return None
    origin,ds=Z
    T,F=basis_order(ds,r)
    s=r+dx-len(ds)
    in_x=affine_coordinates(n,0,[0]*r+X)
    phase=comp(Q,in_x)
    for i,p in enumerate(P):
        phase^=mul({1<<i},comp(p,in_x))
    phase^=set(chirp)
    for a,b in pairs:
        phase^=mul(ap(a),ap(b))
    phi=comp(phase,affine_coordinates(r+dx,origin,T+F))
    return phi,len(T),len(F),pow2(-len(pairs)-s)

def pair_row(tr,i,j):
    if i==j:
        return 0
    e=(1<<i)|(1<<j)
    out=0
    for a in tr:
        if a&e==e:
            out^=a^e
    return out

def displace(phi,r,z):
    n=r+z
    tr={p for p in phi if p.bit_count()==3}
    D=solve(n,((pair_row(tr,i,j),0) for i in range(r,n) for j in range(n)))[1]
    def constant(d,i):
        y=1<<i
        return ev(phi,d^y)^ev(phi,d)^ev(phi,y)^ev(phi,0)
    W=solve(len(D),((sum(constant(d,i)<<j for j,d in enumerate(D)),0)
                     for i in range(r,n)))[1]
    S=[fold(D,w) for w in W]
    for s in S:
        assert all(not constant(s,i) for i in range(r,n))
    return S

def new_coords(phi,r,z,S):
    W,F=basis_order(S,r)
    mask=(1<<r)-1
    sr=len(W)
    T=complement(r,[u&mask for u in W],[1<<i for i in range(r)])
    V=complement(z,[u>>r for u in F],[1<<i for i in range(z)])
    V=[u<<r for u in V]
    basis=W+F+T+V
    n=r+z
    assert len(basis)==n
    full=comp(phi,affine_coordinates(n,0,basis))
    ns,nt,nv=len(W)+len(F),len(T),len(V)
    sm=(1<<ns)-1
    zm=((1<<n)-1)^((1<<(ns+nt))-1)
    A={p for p in full if p&sm}
    B=full-A
    assert not any(p&zm for p in A)
    assert all((p&zm).bit_count()<=2 for p in B)
    return A,B,ns,nt,nv,sr

def eval_parts(A,B,s,t,z):
    if any((p&((1<<s)-1)).bit_count()>2 for p in A):
        return None
    out=0
    for v in range(1<<t):
        a=gauss(s,lambda u:ev(A,u^(v<<s)))
        b=gauss(z,lambda w:ev(B,(v<<s)^(w<<(s+t))))
        out+=a*b
    return out*pow2(-s-t-z)

def constant_polar_elim(A,B,s,t,z):
    assert all((p&((1<<s)-1)).bit_count()<2 or p.bit_count()==2 for p in A)
    Q=[p for p in A if p.bit_length()<=s]
    BB=polar(s,Q)
    pairs,K=symp_pairs(BB,[1<<i for i in range(s)])
    def l(v):
        empty=[]
        for p in A:
            if p&((1<<s)-1)&v==p&((1<<s)-1):
                empty.append(p>>s)
        return foldsets_parity(empty)
    phase={p>>s for p in B}
    for a,b in pairs:
        phase^=mul(l(a),l(b))
    eqs=[l(v) for v in K]
    return phase,eqs,pow2(-len(pairs))

def foldsets_parity(v):
    out=set()
    for u in v:
        out.symmetric_difference_update([u])
    return out

def tiny_displace():
    rng=Random(338)
    cases=0
    for n in range(1,7):
        for _ in range(16):
            r=rng.randrange(n+1)
            terms=[sum(1<<i for i in q) for j in range(4) for q in combinations(range(n),j)]
            phi={p for p in terms if (p>>r).bit_count()<=2 and rng.randrange(2)}
            got=set(span(displace(phi,r,n-r)))
            exp={d for d in range(1<<n) if all(
                ev(phi,x)^ev(phi,x^d)==ev(phi,x&((1<<r)-1))^ev(phi,(x&((1<<r)-1))^d)
                for x in range(1<<n))}
            assert got==exp
            cases+=1
    return cases

def real_echoes():
    rng=Random(3382)
    alln=0
    reductions=0
    nonquadratic=0
    for _ in range(70):
        n=rng.choice([3,4])
        U=[]
        for j in range(rng.randrange(3,8)):
            if rng.randrange(3)==0 and sum(op=='T' for op,*_ in U)<2:
                U.append(('T',*rng.sample(range(n),3)))
            else:
                U.append(('H',rng.randrange(n)))
        target=rng.randrange(n)
        Nc,H,f=path_echo(n,list(pad(U+[('P',target)]+list(reversed(U)))))
        d,Q,P=split(Nc,f)
        answer=exact_circuit(n,U,target)
        j=joint(d,Q,P)
        if j is None:
            assert not answer
            alln+=1
            continue
        phi,r,z,fac=j
        S=displace(phi,r,z)
        a,b,s,t,v,p=new_coords(phi,r,z,S)
        g=eval_parts(a,b,s,t,v)
        if g is None:
            nonquadratic+=1
        else:
            assert g*fac*pow2(Nc-H//2)==answer
        reductions+=(p>0)
        alln+=1
    return alln,reductions,nonquadratic

def quartic():
    # λ=(s1,s2,t1,..,t4), x=(copies_i, aux_i, z_i0,z_i1).
    n=16
    copies=[1<<i for i in range(4)]
    aux=[1<<(4+i) for i in range(4)]
    z=[3<<(8+2*i) for i in range(4)]
    gp={a|b for a,b in zip(copies,aux)}
    P=[{copies[0]|copies[1]},{copies[2]|copies[3]}]+[{a,b} for a,b in zip(aux,z)]
    phi,r,zdim,scale=joint(n,gp,P,[3])
    assert scale==pow2(-4)
    assert r==6 and zdim==8
    D=displace(phi,r,zdim)
    assert len(D)==2
    A,B,s,t,zp,p=new_coords(phi,r,zdim,D)
    assert (s,t,zp,p)==(2,4,8,2)
    g=eval_parts(A,B,s,t,zp)
    assert g==Fraction(79,512)
    f,eqs,fac=constant_polar_elim(A,B,s,t,zp)
    assert not eqs and fac==Fraction(1,2)
    assert sum(v.bit_count()==4 for v in f)==1
    assert fac*pow2(-t-zp)*sum(1-2*ev(f,x) for x in range(1<<(t+zp)))==g

def main():
    a=tiny_displace()
    c,d,e=real_echoes()
    quartic()
    print("PASS",a,"complete tiny displacement spaces;",c,"physical echoes,",
          d,"nonzero multiplier dimensions removed,",e,"nonquadratic remainders;",
          "paired signed quartic example 79/512 before earlier scale")
if __name__=="__main__":
    main()
