#!/usr/bin/env python3
"""Check low-descriptor orbits, signed pencil symmetries, and rank witnesses."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, qform, solve, span
from verify_factor_uniform_aligned_compilation import WALSH, get, par, put, sign

if not __debug__:
    raise RuntimeError("Run without -O.")

def weight(triples,a,w):
    p=Fraction(1)
    for t in triples:
        p*=Fraction(WALSH[get(a,t)][get(w,t)],8)
    return p

def affine_orbits(n,B,terms,b,tr,J,E):
    bb=lambda x:sum(par(v&x)<<j for j,v in enumerate(B))
    Q=lambda x:sum(x&t==t for t in terms)&1
    z0,dirs=E
    support=tuple(v for j in J for v in tr[j])
    to_loc=lambda x:(get(x,support),get(bb(x)^b,support))
    def full(a):
        w=bb(a)^b
        return sign(Q(a))*weight(tr,a,w)
    # Select the projected polar kernel directly in coordinates of E.
    eq=[]
    in_J=set(support)
    rest={u for i,t in enumerate(tr) if i not in J for u in t}
    for j in range(n):
        if j not in in_J:
            eq.append((sum(par(B[j]&x)<<i for i,x in enumerate(dirs)),0))
        if j in rest:
            eq.append((sum(((x>>j)&1)<<i for i,x in enumerate(dirs)),0))
    _,L=solve(len(dirs),eq)
    def pack(s):
        return fold(dirs,s)
    L=list(map(pack,L))
    def dloc(l):
        return get(l,support),get(bb(l),support)
    lifts={}
    for l in span(L):
        if dloc(l) in lifts and Q(l^lifts[dloc(l)])^Q(0):
            assert sum(full(z0^a) for a in span(dirs))==0
            return 1,1
        lifts.setdefault(dloc(l),l)
    phase_by_desc={}
    groups={}
    for a in span(dirs):
        v=z0^a
        groups.setdefault(to_loc(v),[]).append(v)
    all_sum=0
    tested=0
    for z in groups:
        if z in phase_by_desc:
            continue
        a0,b0=z
        q=Fraction(0)
        for (af,wf),d in lifts.items():
            qq=Q(d)^Q(0)^par(wf&a0)
            q+=sign(qq)*weight([tuple(range(3*i,3*i+3)) for i in range(len(J))],a0^af,b0^wf)
        for (af,wf),d in lifts.items():
            phase_by_desc[a0^af,b0^wf]=sign(Q(d)^Q(0)^par(wf&a0))*q
        tested+=1
    left=set(z0^a for a in span(dirs))
    for a in sorted(left):
        if a not in left:
            continue
        cos={a^d for d in span(L)}
        Lsum=sum(map(full,cos))
        outside=weight([t for i,t in enumerate(tr) if i not in J],a,bb(a)^b)
        assert Lsum==sign(Q(a))*outside*phase_by_desc[to_loc(a)]*(1<<(len(L)-len(lifts).bit_length()+1))
        all_sum+=Lsum
        left-=cos
    assert all_sum==sum(full(z0^a) for a in span(dirs))
    return tested,int(any(v==0 for v in phase_by_desc.values()))

def fold(cols,s):
    ans=0
    for i,v in enumerate(cols):
        if s>>i&1:
            ans^=v
    return ans

def apply_B(B,a):
    return sum(par(v&a)<<j for j,v in enumerate(B))

def make_B(n,terms):
    B=[0]*n
    for u,v in terms:
        B[u]^=1<<v
        B[v]^=1<<u
    return B

def random_orbits():
    rng=Random(334)
    tried=zero=0
    for _ in range(100):
        r=rng.randrange(1,4)
        n=3*r+rng.randrange(3)
        tr=[(3*j,3*j+1,3*j+2) for j in range(r)]
        e=[x for x in combinations(range(n),2) if rng.randrange(2)]
        B=make_B(n,e)
        terms={put(3,t) for t in e}
        terms|={1<<j for j in range(n) if rng.randrange(2)}
        b=rng.randrange(1<<n)
        E=solve(n,((B[j],(b>>j)&1) for j in range(3*r,n)))
        if E is None:
            continue
        J=sorted(j for j in range(r) if rng.randrange(2))
        u,v=affine_orbits(n,B,terms,b,tr,J,E)
        tried+=u
        zero+=v
    return tried,zero

def wide_touched(r):
    n=3*r+2
    t,s=n-2,n-1
    B=make_B(n,[(t,3*j+1) for j in range(r)]+[(s,3*j+2) for j in range(r)])
    tr=[(3*j,3*j+1,3*j+2) for j in range(r)]
    a=sum(1<<(3*j) for j in range(r))
    v0=a^(1<<s)
    w0=apply_B(B,v0)
    w1=apply_B(B,v0^(1<<t))
    assert set(i//3 for i in range(3*r) if (w0^w1)>>i&1)==set(range(r))
    val=weight(tr,v0,w0)+weight(tr,v0^(1<<t),w1)
    assert val==0 if r&1 else val==2*Fraction(1,1<<r)

def ev(poly,x):
    return sum(m&x==m for m in poly)&1

def transform(poly,F,n):
    c,l,q=qform(n,lambda u:ev(poly,F(u)))
    return set(q)|{1<<i for i in range(n) if l>>i&1}|({0} if c else set())

def infer(q0,P,F,n):
    q0F=transform(q0,F,n)
    PF=[transform(p,F,n) for p in P]
    existing=sorted(set().union(q0F,q0,*P,*PF)-{0})
    rows=[sum((t in p)<<j for j,p in enumerate(PF)) for t in existing]
    assert not solve(len(P),((r,0) for r in rows))[1]
    def recover(q):
        ans=solve(len(P),((r,int(t in q)) for r,t in zip(rows,existing)))
        if ans is None:
            return None
        x,_=ans
        r=int(0 in q)^par(sum((0 in p)<<j for j,p in enumerate(PF))&x)
        return x,r
    d,s0=recover(q0^q0F)
    cols=[]
    phase=0
    for i,p in enumerate(P):
        col,v=recover(p)
        cols.append(col)
        phase|=v<<i
    assert all(fold(cols,c)==1<<j for j,c in enumerate(cols))
    assert fold(cols,d)==d and not par(d&phase)
    assert all((par(c&phase))==(phase>>j&1) for j,c in enumerate(cols))
    return d,cols,s0,phase

def pencil(r):
    # one variable pulse swaps two nonzero quadratic Gauss sums of opposite signs
    n=3+2*(r-1)
    q0={3,6}
    P=[{5,1,2,4}]+[{3<<(3+2*j)} for j in range(r-1)]
    def F(x):
        return x^4^(0 if x&1 else 2)
    d,C,s,l=infer(q0,P,F,n)
    assert d==1 and s==1 and l==0
    if r<=6:
        def expanded(l):
            q=q0.copy()
            for i,p in enumerate(P):
                if l>>i&1:
                    q^=p
            return q
        for t in range(1<<r):
            q,p=expanded(t),expanded(t^1)
            a=gauss(n,lambda x:ev(q,x))
            b=gauss(n,lambda x:ev(p,x))
            assert a==-b and a
            assert all(ev(q,x)^ev(p,F(x)) for x in range(1<<n))
    return n

def basis_eq(poly,n):
    M=[0]*n
    for t in poly:
        if t.bit_count()==2:
            a=t&-t
            b=t^a
            M[a.bit_length()-1]^=b
            M[b.bit_length()-1]^=a
    return M

def find_value(n,qs,base,wanted):
    if qs is None:
        return None
    a,d=qs
    if base(a)==wanted:
        return a
    for u in d:
        if base(a^u)==wanted:
            return a^u
    for u,v in combinations(d,2):
        if base(a^u^v)==wanted:
            return a^u^v
    return None

def shear_find(n,q,P,ell,m,p,c):
    # Safe directions are globally certified translations of all P.
    eq=[]
    for f in P:
        eq.extend((a,0) for a in basis_eq(f,n))
    U=solve(n,eq)[1]
    for f in P:
        # Extend the constant derivative character off the intersection.
        rs=[(u,ev(f,u)^ev(f,0)) for u in U]
        v,_=solve(n,rs)
        eq.append((v,0))
    eq.extend(((ell,0),(m,0)))
    Q=lambda x:ev(q,x)^ev(q,0)
    M=basis_eq(q,n)
    for beta in (0,1):
        for qv in (0,1):
            right=m^(ell if beta else 0)
            s1=solve(n,eq+[(r,(right>>i)&1) for i,r in enumerate(M)])
            v1=find_value(n,s1,Q,qv)
            if v1 is None:
                continue
            right=p^(ell if qv^beta else 0)
            s0=solve(n,eq+[(r,(right>>i)&1) for i,r in enumerate(M)])
            v0=find_value(n,s0,Q,c^1)
            if v0 is not None:
                return lambda x:x^v0^(v1 if par(x&ell) else 0)
    return None

def sparse_shear():
    n=8
    q={3,12,48,192,2}
    P=[{80,1,4}]
    F=shear_find(n,q,P,64,16,1|4,0)
    assert F is not None
    assert all(F(F(x))==x and ev(P[0],F(x))==ev(P[0],x)
               and ev(q,F(x))^ev(q,x)^ev(P[0],x) for x in range(1<<n))
    assert infer(q,P,F,n)==(1,[1],1,0)

def rank_witness():
    tests=0
    for m in range(1,9):
        n=2*m
        forced=[(2*j,2*j+1) for j in range(m)]
        free=[(2*j+1,2*j+2) for j in range(m-1)]
        # Leaf induction witnesses uniqueness in the joint union.
        for u in range(1<<len(free)):
            B=make_B(n,forced+[e for j,e in enumerate(free) if u>>j&1])
            assert not solve(n,((v,0) for v in B))[1]
            tests+=1
    return tests

def main():
    o,z=random_orbits()
    wide_touched(65)
    wide_touched(64)
    for r in range(1,6):
        pencil(r)
    n=pencil(32)
    sparse_shear()
    print("PASS",o,"descriptor orbits;",z,"instances with zero fibres;",
          "65 touched triples verified; congruence on 32 multipliers",n,"bits;",
          rank_witness(),"full-rank matrices")

if __name__=="__main__":
    main()
