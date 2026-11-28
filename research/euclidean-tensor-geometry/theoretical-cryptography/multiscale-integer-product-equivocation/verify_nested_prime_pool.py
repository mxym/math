"""Exact finite tests of nested prime pooling, bins and layer coefficients."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import product
from math import prod

def compositions(b,m):
    if m == 1:
        yield (b,)
    else:
        for x in range(b+1):
            for t in compositions(b-x,m-1):
                yield (x,) + t

def vp(n,p):
    b=0
    while n%p==0:
        n//=p
        b+=1
    return b

def bin_index(n,num,den):
    h,a,b=0,num,den
    while n*b>=a:
        h+=1
        a*=num
        b*=den
    return h

def allocate(P, eligible, totals, k):
    for rows in product(*(tuple(compositions(b,len(A))) for A,b in zip(eligible,totals))):
        small=[1]*k
        for p,A,parts in zip(P,eligible,rows):
            for i,b in zip(A,parts):
                small[i]*=p**b
        yield tuple(small),rows

def verify_boxes():
    panels=(((3,12),((0,1),)),((10,27,35),((0,1,2),(1,2))),
            ((2,23,33),((1,2),(1,2))),((9,11,21),((0,1,2),(1,2),(1,2))),
            ((2,3,13,17),((2,3),(2,3))),((32,35),((0,1),(0,1))))
    bcs=as_=vis=0
    num,den=5,4
    for H,eligible in panels:
        k=len(H)
        possible=(2,3,5)[:len(eligible)]
        assert all(eligible[j+1][-1] == k-1 and set(eligible[j+1]) <= set(eligible[j])
                   for j in range(len(eligible)-1))
        live={i for A in eligible for i in A}
        x=tuple(h*den**(k-1)//num**(k-1) if i in live else h for i,h in enumerate(H))
        for X in product(*(range(1,h+1) for h in x)):
            own=tuple(prod(p**vp(X[i],p) for p,A in zip(possible,eligible) if i in A)
                      for i in range(k))
            residual=tuple(a//b for a,b in zip(X,own))
            totals=tuple(sum(vp(X[i],p) for i in A) for p,A in zip(possible,eligible))
            key=tuple(bin_index(v,num,den) for v in own[:-1])
            count=0
            for Y,rows in allocate(possible,eligible,totals,k):
                as_+=1
                if tuple(bin_index(v,num,den) for v in Y[:-1])==key:
                    count+=1
                    Z=tuple(a*b for a,b in zip(residual,Y))
                    assert prod(Z)==prod(X) and all(z<=h for z,h in zip(Z,H))
                    vis+=1
            assert count
            bcs+=1
    assert (bcs,as_,vis)==EXPECTED_BOXES,(bcs,as_,vis)
    print("compressed boxes / sampled tuples / eligible allocations / valid same-bin allocations:",
          len(panels),bcs,as_,vis)

def verify_model_and_layers():
    cases=rows_count=cells=layer_count=0
    for k in (2,3,4):
        P=(2,3,5)
        A=(tuple(range(k)),tuple(range(1 if k>2 else 0,k)),tuple(range(k-2,k)))
        for totals in product(range(4),repeat=3):
            pmf=defaultdict(Fraction)
            counts=Counter()
            rows_count+=1
            for small,rows in allocate(P,A,totals,k):
                v=prod((Fraction(p-1,p)**len(r))/p**sum(r) for p,r in zip(P,rows))
                key=tuple(bin_index(x,9,8) for x in small[:-1])
                counts[key]+=1
                pmf[key]+=v
                cases+=1
            assert all(pmf[z]/counts[z]==next(iter(pmf.values()))/next(iter(counts.values()))
                       for z in counts)
            assert sum(pmf[z]/counts[z] for z in counts)/sum(pmf.values())==Fraction(len(counts),sum(counts.values()))
            cells+=len(counts)
        for h in product(range(5),repeat=k):
            if tuple(sorted(h)) != h:
                continue
            layer_count+=1
            layers=[sum(x>=s for x in h) for s in range(1,h[-1]+1)]
            assert sum(max(0,m-1) for m in layers)==sum(h[:-1])
            coefficient=Counter({m:m*layers.count(m) for m in range(2,k+1)})
            reverse=Counter()
            for i,H in enumerate(h):
                if k-i>1:
                    reverse[k-i]+=(H-(h[i-1] if i else 0))*(k-i)
            assert coefficient==reverse
            move=h[:-1]+(h[-1]+8,)
            assert [m for m in layers if m>=2]==[m for m in (sum(x>=s for x in move) for s in range(1,move[-1]+1)) if m>=2]
    assert (rows_count,cases,cells,layer_count)==EXPECTED_MODEL,(rows_count,cases,cells,layer_count)
    print("conditional pool specifications / compositions / bins / height-model layers:",
          rows_count,cases,cells,layer_count)

EXPECTED_BOXES=(4293,46439,4352)
EXPECTED_MODEL=(192,10000,9824,120)
if __name__=="__main__":
    verify_boxes()
    verify_model_and_layers()
