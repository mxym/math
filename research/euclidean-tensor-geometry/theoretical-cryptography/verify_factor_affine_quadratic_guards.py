"""Exact two-guard affine recognition and bounded affine extension checks."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode, not -O.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_terminal_cubic_blocks import (affine, affine_forms, average,
    gauss, ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_constrained_activation_hulls import apply, independent, space
from verify_factor_signed_gauss_census import residuals

def wedge_ann(O,n):
    rows={}
    for a in O:
        for i in range(n):
            if (a>>i)&1:continue
            t=a|1<<i
            rows[t]=rows.get(t,0)^(1<<i)
    return affine(((x,0) for x in rows.values() if x),n)[1]

def two_spaces(D):
    for a,b in combinations(sorted(space(D)[1:]),2):
        if b<(a^b):yield a,b

def cfibs(F,A,n):
    for z in range(1<<len(A)):
        x,b=affine(((t,(z>>j)&1) for j,t in enumerate(A)),n)
        yield subst(F,affine_forms(x,b,0,n))

def valid_guards(F,A,n):
    return all(all(t.bit_count()<=2 for t in P) for P in cfibs(F,A,n))

def recognize(F,n):
    O={t for t in F if t.bit_count()==4}
    if not O:
        raise ValueError("This narrow recognizer tests actual quartics.")
    D=wedge_ann(O,n)
    assert len(D)<=4
    return [g for g in two_spaces(D) if valid_guards(F,g,n)]

def valid_W_independent(F,W,n):
    if len(W)<3:return True
    B=independent(W+[1<<i for i in range(n)])
    T=affine_forms(0,B,0,n)
    P=subst(F,T)
    return all((t&((1<<len(W))-1)).bit_count()<=2 for t in P)

def sh(F,v):
    q=set(F)
    for t in F:
        h=t&v
        if not h:continue
        s=h
        while s:
            q.symmetric_difference_update({t^s})
            s=(s-1)&h
    return q

def delta(F,v):return sh(F,v)^F

def restrict_period(C,Q,n):
    assert all(t.bit_count()<=2 for t in Q)
    if not C or not Q:return C
    rows=[0]*n
    for t in Q:
        if t.bit_count()==2:
            i,j=ix(t);rows[i]^=1<<j;rows[j]^=1<<i
    if any(rows):
        _,gs=affine(((sum(((a&v).bit_count()%2)<<i for i,v in enumerate(C)),0)
                     for a in rows if a),len(C))
        C=[apply(C,x) for x in gs]
    v=next((x for x in C if out(Q,x)^int(0 in Q)),None)
    return [x^(v if out(Q,x)^int(0 in Q) else 0) for x in C if x!=v] if v is not None else C

def chart_extension(F,W,n):
    C=[1<<i for i in range(n)]
    for i,v in enumerate(W):
        h=delta(F,v)
        for u in W[:i]:
            C=restrict_period(C,delta(h,u),n)
    return C

def restrict_next(F,C,W,v,n):
    h=delta(F,v)
    for u in W:C=restrict_period(C,delta(h,u),n)
    return C

def greedy_extension(F,C,W,n,rule=None):
    W=list(W)
    while len(C)>len(W):
        poss=C if rule is None else rule(F,C,W,n)
        v=next((x for x in poss if rank(W+[x])>len(W)),None)
        assert v is not None
        C=restrict_next(F,C,W,v,n)
        W.append(v)
    return W,C

def qspace(B,W):
    E=list(W);K=[]
    for v in B:
        if rank(E+[v])>len(E):E.append(v);K.append(v)
    return K

def canon(E):
    D={}
    for b in E:
        while b and b.bit_length() in D:b^=D[b.bit_length()]
        if b:D[b.bit_length()]=b
    L=sorted(D)
    for j in L:
        for k in L:
            if k>j and D[k]>>(j-1)&1:D[k]^=D[j]
    return tuple(D[k] for k in L)

def branch(F,U,C,n,target,M,stats):
    if len(U)>=target:return U
    if len(C)<target:return
    K=canon(U)
    if K in M:return
    M.add(K);stats[len(U),len(C)]+=1
    q=qspace(C,U)
    for v in space(q)[1:]:
        C0=restrict_next(F,C,U,v,n)
        if len(C0)<target:continue
        A=branch(F,U+[v],C0,n,target,M,stats)
        if A:return A

def tested_small():
    rng=Random(385)
    stats=Counter()
    for it in range(90):
        n=4+rng.randrange(3)
        F0=sample_poly(n,rng,4)
        T=[1<<k for k in range(n)]
        for _ in range(30):
            a,b=rng.sample(range(n),2);T[a]^=T[b]
        if it%3==0:
            # Construct true guard cases, then apply an invertible dense chart.
            F0={x for x in F0 if (x&~3).bit_count()<=2}|{15}
        elif not any(t.bit_count()==4 for t in F0):F0|={15}
        R=subst(F0,[lin(x) for x in T])
        A=recognize(R,n)
        B=[g for g in two_spaces([1<<j for j in range(n)]) if valid_guards(R,g,n)]
        assert A==B
        W=[]
        C=[1<<j for j in range(n)]
        for _ in range(n+1):
            assert valid_W_independent(R,W,n)
            for v in range(1<<n):
                cand=rank(C+[v])==len(C)
                W0=independent(W+[v])
                assert cand==valid_W_independent(R,W0,n)
            if rank(W)==len(C):break
            v=rng.choice([v for v in space(C) if rank(W+[v])>len(W)])
            C=restrict_next(R,C,W,v,n)
            W.append(v)
        assert set(space(C))==set(space(chart_extension(R,W,n)))
        stats[bool(A)]+=1
    assert stats[True]>0 and stats[False]>0
    # Top symbol alone cannot see this lower pure-data cubic.
    assert not recognize({15,51,28},6) # guards x0,x1 from quartics, cubic x2 x3 x4.
    return 90,sorted(stats.items())

def dense_families():
    for s in [2,3,4,6,8,12]:
        n=4*s
        a=(1<<s)-1
        b=a<<s
        Q={(3<<(2*s+2*j)) for j in range(s)}
        P=mul(mul(lin(a),lin(b)),Q)
        candidates=recognize(P,n)
        assert candidates==[(a,b)]
        beta=sum(gauss(q) for q in cfibs(P,(a,b),n))/4
        assert beta==F(3,4)+F(1,1<<(s+2))
        # A disjoint cover-count witness: one quartic for each matched pair,
        # choosing distinct A, B coordinates as well, so each consumes two.
        E=[(1<<j)|(1<<(s+j))|(3<<(2*s+2*j)) for j in range(s)]
        assert all(e in P and e.bit_count()==4 for e in E) and sum(E)==(1<<n)-1
        assert all((e&a).bit_count()==(e&b).bit_count()==1 for e in E)
        assert all((e&~(a|b)).bit_count()==2 for e in P)
    # Greedy can start with the two controls and get stuck at dimension two.
    for s in [2,3,8]:
        Q={(3<<(2+2*j)) for j in range(s)}
        P={x|3 for x in Q}
        assert chart_extension(P,[1,2],2+2*s)==[1,2]
        assert valid_W_independent(P,[1<<j for j in range(2,2+2*s)],2+2*s)
    return 6,3

CERT={9:([1,2,3,7,10,13,17,22,28,31,35,36],[]),
      12:([1,2,4,5,8,12,14,18,22,25,27,36,38,43,45],[8])}

def actual(deep):
    rows=[]
    for w,f,y,z,g in residuals():
        n=y+z;H=sorted(x for x in f if x.bit_count()>=3)
        O={t for t in H if t.bit_count()==4}
        assert not wedge_ann(O,n)
        idx,extra=CERT[w]
        A=[H[i] for i in idx]
        for j in range(n):
            assert sum(x>>j&1 for x in A)<=1+extra.count(j)
        assert sum(x.bit_count()-2 for x in A)-len(extra)==y
        assert all((t>>y).bit_count()<=2 for t in H)
        W=[1<<i for i in range(y,n)]
        C=chart_extension(f,W,n)
        assert canon(W)==canon(C)
        if deep:
            memo=set();branches=Counter();first=Counter()
            for drop in combinations(range(z),2):
                U=[v for i,v in enumerate(W) if i not in drop]
                C=chart_extension(f,U,n)
                first[len(C)-z]+=1
                assert not branch(f,U,C,n,z+1,memo,branches)
            Expected={9:({0:14,1:78,2:124,3:80,4:29},1618),
                      12:({0:11,1:114,2:207,3:160,4:36},2907)}
            # The full sorted first-shell counts are the substantive check.
            assert (dict(first),sum(branches.values()))==Expected[w]
            rows.append((w,y,z,sorted(first.items()),sum(branches.values())))
        else:rows.append((w,y,z))
    return rows

if __name__=="__main__":
    import sys
    assert all(x=="--local-affine" for x in sys.argv[1:])
    print("90 exhaustive affine guard/extension cases:",tested_small(),flush=True)
    print("dense automatically recovered and stuck greedy:",dense_families(),flush=True)
    print("physical echo fixed residual criteria:",actual("--local-affine" in sys.argv),flush=True)
    print("affine quadratic guard recognition: exact PASS")
