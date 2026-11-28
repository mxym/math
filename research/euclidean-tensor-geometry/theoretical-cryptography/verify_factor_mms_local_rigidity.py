#!/usr/bin/env python3
"""Exact reference regimes and local-rigidity incidence certificates for MMS goods."""
from collections import Counter
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run in normal mode, not -O")

A = (1,17,3,10,1,10,7,7,7,3,18)
B = (1,14,5,10,1,9,6,7,7,5,19)
FST = ((1,16,23,26,4,10,12,19,9),
       (1,16,22,26,4,9,13,20,9),
       (1,15,23,25,4,10,13,20,9))

EG_A = (6,40,76,100,140,164,268,292,514,584,608,648,672,776,800,1041)
EG_B = (7,22,41,56,389,404,448,515,524,530,897,912,1025,1040)
FST_S = ((6,73,84,146,306,417),
         (7,56,72,84,280,323,417),
         (7,56,73,146,416))

def sv(row):
    out = [0]*(1<<len(row))
    for s in range(1,len(out)):
        least=s&-s
        out[s]=out[s^least]+row[least.bit_length()-1]
    return out

def pairs(vals,threshold):
    N=len(vals);out=[[] for _ in range(N)]
    good=[s for s in range(N) if vals[s]>=threshold]
    for i,a in enumerate(good):
        for b in good[i+1:]:
            if not a&b:
                out[a|b].append((a,b))
    return out

def four_partitions(vals,threshold):
    D=pairs(vals,threshold);M=len(D)-1
    return sorted({tuple(sorted(q+r)) for s in range(len(D)) if s<M^s
                   for q in D[s] for r in D[M^s]})

def rank(masks,d):
    rows=[[Fraction((s>>j)&1) for j in range(d)] for s in masks]
    k=0
    for j in range(d):
        piv=next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if piv is None:continue
        rows[k],rows[piv]=rows[piv],rows[k]
        for i in range(k+1,len(rows)):
            if rows[i][j]:
                a=rows[i][j]/rows[k][j]
                rows[i]=[x-a*y for x,y in zip(rows[i],rows[k])]
        k+=1
    return k

def check_dual(d,S,P,w,z,h,g):
    assert min(w+z)>0 and sum(w)==h and sum(z)==g
    for j in range(d):
        assert sum(a for s,a in zip(S,w) if (s>>j)&1)==sum(
                   b for p,b in zip(P,z) if (p>>j)&1)
    assert rank(S+P,d)==d

av,bv=sv(A),sv(B)
assert sum(A)==sum(B)==84
PA,PB=pairs(av,20),pairs(bv,20)
M=len(av)-1
T=set();S=set();cnt=Counter()
for u in range(M+1):
    for p in PA[u]:
        for q in PB[M^u]:
            X=tuple((i,j) for i,(G,Y) in enumerate(((p,av),(q,bv)))
                    for j in G if Y[j]==20)
            assert X
            cnt[len(X)]+=1;T.add(X)
            if len(X)==1:S.add(X[0])
assert cnt=={1:158,2:475,3:205} and len(T)==375
assert S=={(0,a) for a in EG_A}|{(1,b) for b in EG_B}
assert all(set(X)&S for X in T)
a_parts=four_partitions(av,21);b_parts=four_partitions(bv,21)
assert a_parts==[(7,56,448,1536),(22,41,448,1536),
                 (41,448,530,1028),(56,448,515,1028)]
assert b_parts==[(76,130,800,1041),(76,258,672,1041),
                 (130,292,584,1041),(164,258,584,1041)]
eg_w=(6,6,1,1,1,1,1,1,6,1,1,1,1,1,1,12)
for P in a_parts:
    check_dual(11,EG_A,P,eg_w,tuple(4 if s==448 else 12 for s in P),42,40)
print("PASS EG: 838 allocations, 30 unique-bottleneck bundles, four full-rank certificates")

values=tuple(sv(r) for r in FST)
assert all(sum(r)==120 for r in FST)
Ps=[set() for _ in range(3)];T=set();nopt=0
for same in product(range(3),repeat=9):
    p=tuple(sum(1<<j for j,b in enumerate(same) if b==i) for i in range(3))
    for i,Y in enumerate(values):
        if min(Y[s] for s in p)==40:Ps[i].add(tuple(sorted(p)))
    ss=[Y[s] for Y,s in zip(values,p)]
    assert min(ss)<=39
    if min(ss)==39:
        nopt+=1
        T.add(tuple((i,s) for i,s in enumerate(p) if ss[i]==39))
assert Ps==[{(7,56,448)},{(73,146,292)},{(10,84,417)}]
S={X[0] for X in T if len(X)==1}
assert S=={(i,s) for i,G in enumerate(FST_S) for s in G} and len(T)==52
assert sorted(X for X in T if not set(X)&S)==[
    ((0,280),(1,99)),((0,280),(2,99))]
check_dual(9,FST_S[1],(73,146,292),(8,3,13,4,2,1,9),(18,9,12),40,39)
print("PASS FST:",nopt,"allocations, 18 singleton bundles, full-rank certificate, two residual clauses")
