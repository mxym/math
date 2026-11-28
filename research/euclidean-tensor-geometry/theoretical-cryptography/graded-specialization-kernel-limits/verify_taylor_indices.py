#!/usr/bin/env python3
"""Independent exact coefficient ranks for the Taylor-packet index laws."""
from fractions import Fraction as Q
from math import factorial
from random import Random


def trim(xs):
    v=list(map(Q,xs))
    while len(v)>1 and not v[-1]:
        v.pop()
    return tuple(v) if any(v) else (Q(0),)


def poly_mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim(c)


def deg_diff(a,b):
    z=trim((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
           for i in range(max(len(a),len(b))))
    assert any(z)
    return len(z)-1


def div_powers(P,e):
    raw=(Q(1),)
    powers=[]
    for j in range(e):
        powers.append(tuple(c/factorial(j) for c in raw))
        raw=poly_mul(raw,P)
    return powers


def add_col(v,B):
    while v:
        i=max(v)
        c=v[i]
        if i not in B:
            B[i]={j:x/c for j,x in v.items()}
            return
        for j,x in B[i].items():
            v[j]=v.get(j,Q(0))-c*x
            if not v[j]:
                del v[j]


def kernel_dim(starts,e,H):
    if H<0:
        return 0
    K=(e-1)*max(len(a)-1 for a in starts)+H+1
    B={}
    for P in starts:
        powers=div_powers(P,e)
        for k in range(e):
            for d in range(H+1):
                v={(d+j)+K*l:x for l in range(k,e)
                   for j,x in enumerate(powers[l-k]) if x}
                add_col(v,B)
    return (H+1)*e*len(starts)-len(B)


def linear_formula(e,s,H):
    return sum(max(0,s*min(m,H+1)-m) for m in range(1,e+1))+sum(
        max(0,s*min(e,a)-e) for a in range(1,H+1))


def parts(e,s):
    if s==1:
        yield (e,)
        return
    for a in range(e+1):
        for b in parts(e-a,s-1):
            yield (a,)+b


def total_formula(starts,e):
    s=len(starts)
    D={(i,j):deg_diff(starts[i],starts[j]) for i in range(s) for j in range(i+1,s)}
    return max(sum(a[i]*a[j]*d for (i,j),d in D.items()) for a in parts(e,s))


def spectral(starts,e,maxH):
    a=b=0
    out=[]
    for H in range(maxH+1):
        c=kernel_dim(starts,e,H)
        mult=c-2*b+a
        assert mult>=0
        out.extend([H]*mult)
        a,b=b,c
        if len(out)==e*(len(starts)-1):
            return out
    raise AssertionError("basis degree bound failed")


def fixed_shapes():
    cases=ranks=0
    for e in range(1,8):
        for s in range(2,6):
            expected=(e+s-2)//s
            for slopes in (list(range(s)),[Q((-1)**i*(i+1),i+2) for i in range(s)]):
                starts=[trim([0,a]) for a in slopes]
                for H in range(expected+2):
                    assert kernel_dim(starts,e,H)==linear_formula(e,s,H)
                    ranks+=1
                d=spectral(starts,e,max(0,e-1))
                assert d[-1]==expected and sum(d)==total_formula(starts,e)
                cases+=1
    return cases,ranks


def multiscale():
    rng=Random(202617)
    cases=indices=0
    for i in range(32):
        e=1+i%4
        s=2+(i//2)%3
        starts=[]
        while len(starts)<s:
            P=trim(rng.randint(-3,4) for _ in range(rng.randint(1,4)))
            if P not in starts:
                starts.append(P)
        maxH=(e-1)*max(deg_diff(a,b) for i,a in enumerate(starts) for b in starts[i+1:])
        d=spectral(starts,e,maxH)
        assert sum(d)==total_formula(starts,e)
        indices+=len(d)
        cases+=1
    P=[trim([0]),trim([0,0,0,0,1]),trim([0,0,0,0,0,1])]
    QP=P[:2]+[trim([0,0,0,1,0,1])]
    assert spectral(P,2,5)==[0,0,1,4]
    assert spectral(QP,2,5)==[0,0,2,3]
    return cases,indices,2


if __name__=="__main__":
    print("shape profiles and independent coefficient ranks:",*fixed_shapes())
    print("multiscale profiles, indices, and same-gap-degree separation:",*multiscale())
