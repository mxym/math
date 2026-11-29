#!/usr/bin/env python3
"""Exact small negacyclic-overlap, energy and hypergeometric checks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import cos, pi, prod
from random import Random

rng = Random(0x0DDC1C)

def phase(t, d):
    return (-1 if (t // d) % 2 else 1) if t % d == 0 else 0

def pair_terms(i, j, h, l, d):
    return (phase(i+j-h-l, d), phase(i+h-j-l, d), phase(i+l-j-h, d))

def c_num(i, j, h, l, d):
    a, b, c = pair_terms(i,j,h,l,d)
    return b+c

def gauss_kernel(d, i, h):
    # Conditional covariance entry is (1/d) sum_t ± a_{i-t} a_{h-t}.
    # The dictionary stores the INTEGER numerator of twice the symmetrized
    # quadratic-form matrix; doubled diagonal entries are intentional.
    vals = Counter()
    for t in range(d):
        x, y = i-t, h-t
        sg = 1 if (x < 0) == (y < 0) else -1
        u, v = x % d, y % d
        vals[u, v] += sg
        vals[v, u] += sg
    return vals

cov_count, trig_count = 0, 0
for d in range(2, 15, 2):
    K = {(i,h):gauss_kernel(d, i, h) for i,h in product(range(d), repeat=2)}
    for i,j,h,l in product(range(d), repeat=4):
        v, u = K[i,j], K[h,l]
        dot = sum(x*u.get(z, 0) for z,x in v.items())
        # In Gaussian Wick covariance 2 tr(BB') the doubled unscaled kernels
        # thus give dot/(2d^2) without centering constants.
        assert dot == 2*d*c_num(i,j,h,l,d)
        cov_count += 1
        if rng.randrange(11) == 0:
            angles = [(2*j+1)*pi/d for j in range(d//2)]
            val = sum(cos((i-j)*t)*cos((h-l)*t) for t in angles) / (d//2)**2
            assert abs(val-c_num(i,j,h,l,d)/d) < 2e-14
            trig_count += 1

overlap_count, unique_count, wrapped_count, multi_count = 0, 0, 0, 0
def examine(S, d):
    global overlap_count, unique_count, wrapped_count, multi_count
    k=len(S)
    # Independent definition by circular pair-sum histogram.
    hist=Counter((i+j)%d for i,j in product(S, repeat=2))
    E=sum(v*v for v in hist.values())
    a=sum((x+d//2)%d in S for x in S)
    J=k*k-a*a
    v1=v2=0
    for i,j,h,l in product(S, repeat=4):
        A=c_num(i,j,h,l,d)
        v1+=A*A
        v2+=A*c_num(j,h,l,i,d)
    assert v1==2*E+2*J and v2==E+3*J
    distinct=0
    for i,j,h,l in combinations(S, 4):
        p=pair_terms(i,j,h,l,d)
        n=sum(x!=0 for x in p)
        distinct+=8*n
        wick=(c_num(i,j,h,l,d)+c_num(i,h,j,l,d)+c_num(i,l,j,h,d))
        assert wick==2*sum(p)
        if n==1:
            unique_count+=1
            wrapped_count+=(wick<0)
        if n>1:
            # Two distinct pair-sum conditions -> both antipodal pairs.
            t={i,j,h,l}
            assert {(x+d//2)%d for x in t}==t
            multi_count+=1
    # Direct count of the omitted repeated-index ordered tuples:
    repeat=sum(phase(i+j-h-l,d)!=0 for i,j,h,l in product(S,repeat=4)
               if len({i,j,h,l})<4)
    assert distinct+repeat==E
    assert 0<=repeat<=12*k*k
    if tuple(S)==tuple(range(k)) and 2*(k-1)<d:
        assert E==(2*k**3+k)//3
    # One-coordinate increment; fix the new index in any of four slots.
    if len(S)<d:
        y=next(i for i in range(d) if i not in S)
        SS=list(S)+[y]
        h2=Counter((i+j)%d for i,j in product(SS, repeat=2))
        EE=sum(v*v for v in h2.values())
        assert 0<=EE-E<=4*(k+1)**2
    overlap_count+=1

for d in (2,4,6,8):
    for k in range(d+1):
        for S in combinations(range(d), k):
            examine(S,d)
for d in (10,12,16,24,32,64,80):
    for _ in range(28):
        S=sorted(rng.sample(range(d),rng.randrange(1,min(d,14)+1)))
        examine(S,d)
    for j in (1,2,3,5,7):
        S=sorted({(j*i)%d for i in range(min(d,14))})
        examine(S,d)

def fall(a, k):
    return prod(a-i for i in range(k)) if a>=k else 0

hg_count=0
for d in (4,6,8,10):
    # Compression into unordered supports; weights track ordered tuples.
    supports=Counter(frozenset(a) for a in product(range(d),repeat=4)
                     if len(set(a))==4 and (a[0]+a[1]-a[2]-a[3])%d==0)
    weights_by_union=Counter()
    for A,wa in supports.items():
        for B,wb in supports.items():
            weights_by_union[len(A | B)]+=wa*wb
    for k in range(d+1):
        outcomes=[]
        for si in combinations(range(d),k):
            s=set(si)
            outcomes.append(sum(w for a,w in supports.items() if a<=s))
        a=Fraction(sum(outcomes),len(outcomes))
        b=Fraction(sum(x*x for x in outcomes),len(outcomes))
        incl=lambda j:Fraction(fall(k,j),fall(d,j)) if d>=j else 0
        assert a==sum(supports.values())*incl(4)
        assert b==sum(w*incl(j) for j,w in weights_by_union.items())
        assert incl(8)<=incl(4)**2
        hg_count+=1

print("PASS covariance/Fourier, overlap/unique/wrap/multi, hypergeometric:",
      cov_count,trig_count,overlap_count,unique_count,wrapped_count,multi_count,hg_count)
