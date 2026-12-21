#!/usr/bin/env python3
from itertools import product
from collections import Counter
v=(1,2,0,0,0,0)
u=(0,4,0,0,1,3)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
V=[x for x in product(range(7),repeat=6) if dot(x,x)==5]
assert len(V)==16856 and dot(v,v)==dot(u,u)==5 and dot(v,u)==1
V=[x for x in V if dot(x,v)==1 and dot(x,u) in (1,6)]
assert len(V)==651
A=[sum(1<<j for j,y in enumerate(V) if dot(x,y) in (1,6)) for x in V]
assert Counter(a.bit_count() for a in A)=={182:350,196:300,0:1}
order=sorted(range(len(A)),key=lambda i:(A[i].bit_count(),i))
A=[sum(((A[i]>>j)&1)<<q for q,j in enumerate(order)) for i in order]
counts=Counter()
full=(1<<len(A))-1
def visit(path,P):
    if len(path)==7:
        common=full
        for i in path: common &= A[i]
        counts[common.bit_count()] += 1
        return
    Q=[];C=[];Z=P;k=0
    while Z:
        R=Z;k+=1
        while R:
            bit=R&-R;i=bit.bit_length()-1
            Q.append(i);C.append(k)
            Z^=bit; R&=~(bit|A[i])
    for i,k in zip(reversed(Q),reversed(C)):
        if len(path)+k<7: return
        visit(path+[i],P&A[i]); P^=1<<i
visit([],full)
assert counts=={1:3528000}

print(counts)
