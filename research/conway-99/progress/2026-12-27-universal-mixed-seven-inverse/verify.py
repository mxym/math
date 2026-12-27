#!/usr/bin/env python3
"""Zhang, Yongxian. Exact inverse packing for a true121/016 product-seven receipt."""
from itertools import combinations_with_replacement as wr, product
from math import comb as C
from collections import Counter

def balanced(total,v):
    q,r=divmod(total,v)
    return (v-r)*C(q,2)+r*C(q+1,2)

def pack(sizes,v,lamb):
    a=sorted(sizes,reverse=True)
    # Apply the point-degree second moment to the j largest blocks.
    return all(balanced(sum(a[:j]),v)<=lamb*C(j,2) for j in range(2,len(a)+1))

def sizes(h,neg=False,res=0):
    return [(9-i if neg else i)-res for i,k in enumerate(h,1) for _ in range(k)]

def hists(n,e):
    for rr in wr(range(1,7),n):
        h=tuple(rr.count(k)for k in range(1,7))
        p=sizes(h);m=sizes(h,True)
        if sum(C(z,3) for z in p)>20-4*e:continue
        # Negative edge count is 1+e. Two incident negative edges rule out
        # 29 triples; disjoint ones rule out 30. Use 29 for both.
        if sum(C(z,3)for z in m)>665-14*e:continue
        if pack(p,6,2)and pack(m,17,2):yield h

def split(h,incident):
    for a in product(*(range(k+1)for k in h)):
        b=tuple(i-j for i,j in zip(h,a))
        if incident:
            # Sources containing the center of a two-edge negative path avoid
            # its two neighbors; all others contain BOTH leaves and not the center.
            if pack(sizes(a,True,1),14,1)and sum(sizes(b,True,2))<=14:return True
        else:
            if a>b:continue
            if pack(sizes(a,True,1),15,1)and pack(sizes(b,True,1),15,1):return True
    return False

def scan(n,e,incident):
    base=list(hists(n,e))
    survivors=[h for h in base if split(h,incident)]
    return len(base),survivors

if __name__=='__main__':
    for n,e,adj in [(14,0,False),(13,1,False),(10,1,True)]:
        b,g=scan(n,e,adj)
        print('tested',n,e,adj,'global histograms',b,'surviving edge split',g)
        assert not g
    h=scan(13,0,False)[1]
    assert h==[(0,0,11,2,0,0)]
    # The next weaker layer is a surviving abstract packing only, not a graph.
    h=scan(12,1,False)[1]
    assert set(h)=={(0,0,11,1,0,0),(0,0,12,0,0,0)}
    print('PASS: per ordinary 123 at most 13, 12, or 9 sources; no existence claim.')