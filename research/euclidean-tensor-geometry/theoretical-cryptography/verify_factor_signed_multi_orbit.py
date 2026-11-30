#!/usr/bin/env python3
"""Exact checks for multi-translation signed Gauss-orbit quotients."""
from fractions import Fraction
from itertools import combinations
from verify_factor_aligned_cubic_inventory import gauss, solve, span

if not __debug__:
    raise RuntimeError("Run without -O.")

def par(x):
    return x.bit_count()&1

def ev(p,u):
    return sum(u&v==v for v in p)&1

def pow2(k):
    return Fraction(1<<k) if k>=0 else Fraction(1,1<<(-k))

def fold(cols,n):
    u=0
    for j,h in enumerate(cols):
        if n>>j&1:
            u^=h
    return u

def indices(v):
    while v:
        y=v&-v
        yield y.bit_length()-1
        v^=y

def comp(p,F):
    out=set()
    for term in p:
        o={0}
        for j in indices(term):
            t=set()
            for a in o:
                for b in F[j]:
                    t.symmetric_difference_update([a|b])
            o=t
        out^=o
    return out

def verify(q,P,src):
    D=[]
    for v,F in src:
        assert all(comp(F[j],F)=={1<<j} for j in range(len(F)))
        d=comp(q^foldsets(P,v),F)^q
        assert d<={0}
        d0=int(0 in d)
        linear=0
        for j,Pj in enumerate(P):
            diff=comp(Pj,F)^Pj
            assert diff<={0}
            linear|=int(0 in diff)<<j
        assert not par(v&linear)
        D.append((v,d0,linear))
    return D

def foldsets(P,u):
    out=set()
    for j in indices(u):
        out^=P[j]
    return out

def echelon(rows):
    basis={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in basis:
                x^=basis[p]
            else:
                basis[p]=x
                break
    return list(basis.values())

def reduce(q,P,n,D):
    r=len(P)
    selected=[]
    for v,l,h in D:
        if len(echelon([d[0] for d in selected]+[v]))>len(selected):
            selected.append((v,l,h))
    shifts=[v for v,l,h in selected]
    m=len(shifts)
    comp_dirs=[]
    count=m
    for j in range(r):
        if len(echelon(shifts+comp_dirs+[1<<j]))>count:
            comp_dirs.append(1<<j)
            count+=1
    assert count==r
    # Coefficient comparisons on multiplier commutator squares.
    if any(par(v&h1)!=par(w&h) for (v,_,h),(w,_,h1) in combinations(selected,2)):
        return Fraction(0),m,0,0
    quadratic=[]
    rows=[0]*m
    for i,j in combinations(range(m),2):
        if par(selected[j][2]&shifts[i]):
            v=(1<<i)|(1<<j)
            quadratic.append(v)
            rows[i]^=1<<j
            rows[j]^=1<<i
    def C(u):
        return ev(quadratic,u)
    rad=solve(m,((row,0) for row in rows))[1]
    rho=(m-len(rad))//2
    constant=sum(b<<i for i,(v,b,h) in enumerate(selected))
    generators=[sum(par(d&h)<<i for i,(v,b,h) in enumerate(selected)) for d in comp_dirs]
    def lr(t):
        return constant^fold(generators,t)
    eqs=[]
    for v,b,h in D:
        point=solve(m,((sum(((d>>j)&1)<<i for i,d in enumerate(shifts)),v>>j&1)
                         for j in range(r)))[0]
        diffs=[par(h&d) for d in shifts]
        if any(diffs[j]!=par(rows[j]&point) for j in range(m)):
            return Fraction(0),m,rho,0
        eqs.append((sum((par(h&d)^par(row&point))<<i
                        for i,(d,row) in enumerate(zip(comp_dirs,generators))),
                    b^C(point)^par(constant&point)))
    for v in rad:
        eqs.append((sum(par(v&row)<<i for i,row in enumerate(generators)),
                    C(v)^par(constant&v)))
    cert=solve(len(comp_dirs),eqs)
    if cert is None:
        return Fraction(0),m,rho,0
    z,forms=cert
    # The tested families have small residual dimension. No orbit of shifts
    # is enumerated, including when m=48.
    assert len(forms)<9
    val=Fraction(0)
    for k in span(forms):
        t=z^k
        lin=lr(t)
        a=gauss(m,lambda u:C(u)^par(lin&u))
        assert abs(a)==1<<(m-rho)
        base=fold(comp_dirs,t)
        f=q^foldsets(P,base)
        val+=a*gauss(n,lambda x:ev(f,x))
    return val*pow2(-r-n),m,rho,len(forms)

def direct(q,P,n):
    return pow2(-len(P)-n)*sum(gauss(n,lambda x:ev(q^foldsets(P,l),x))
                                    for l in range(1<<len(P)))

def family(r):
    # Optional edges all form an independent matching. The two-pair
    # cross signs from x-translation give the nondegenerate orbit phase.
    n=5*r
    q={3<<j for j in range(0,r-1,2)}
    P=[]
    for j in range(r):
        p,a,w,b=[r+4*j+i for i in range(4)]
        q|={(1<<p)|(1<<a),(1<<w)|(1<<b)}
        P.append({(1<<p)|(1<<w),1<<j})
    src=[]
    for j in range(r-(r%2)):
        F=[{1<<i} for i in range(n)]
        F[r+4*j+1].add(1<<(r+4*j+2))
        F[j^1].add(0)
        src.append((1<<j,F))
    return n,q,P,src

def actual_return():
    # z=0 is the time wire; four controls each carry three Hadamards.
    circ=[('H',0)]
    for j in range(2):
        a,b=2*j+1,2*j+2
        circ+=[('H',a),('H',a),('H',b),('H',b),('T',0,a,b),('H',a),('H',b)]
        circ += [('H',0)]*(3 if j==0 else 1)
    v=[1]+[0]*31
    nh=0
    for op,*w in circ:
        m=sum(1<<a for a in w)
        if op=='H':
            nh+=1
            for q in range(32):
                if not q&m:
                    a,b=v[q],v[q^m]
                    v[q],v[q^m]=a+b,a-b
        else:
            for q in range(32):
                if q&m==m:
                    v[q]=-v[q]
    assert nh==17 and v[0]==64 and sum(x*x for x in v)==1<<17
    assert Fraction(v[0]**2,1<<nh)==pow2(-5)

def main():
    actual_return()
    for r in (2,3,4,6,8):
        n,q,P,src=family(r)
        for t in range(len(src)+1):
            D=verify(q,P,src[:t])
            val,*_=reduce(q,P,n,D)
            assert val==direct(q,P,n)
    n,q,P,src=family(4)
    D=verify(q,P,src[:1])
    val,m,u,dim=reduce(q,P,n,D)
    assert m==1 and u==0 and dim==2 # a radical forces partner multiplier zero
    # A verified multiplier-fixed odd sign annihilates a whole pencil.
    n+=1
    q.add(1<<(n-1))
    fix=[{1<<j} for j in range(n)]
    fix[-1].add(0)
    assert reduce(q,P,n,verify(q,P,[(0,fix)]))[0]==0
    n,q,P,src=family(48)
    val,m,u,dim=reduce(q,P,n,verify(q,P,src))
    assert (m,u,dim)==(48,24,0) and val==pow2(-144)
    print("PASS actual pencil identities, partial/radical/zero quotients; rank",m,
          "of",m,"multiplier directions, one base Gauss;",n,"sum bits; one exact physical return")
if __name__=="__main__":
    main()
