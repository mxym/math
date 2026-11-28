#!/usr/bin/env python3
"""Replay the inert prime example in finite fields and small Galois rings."""
from itertools import product

# Lift explicit irreducible mod-3 polynomials, low-to-high.
P = {1: [0,1], 2: [1,0,1], 3: [1,2,0,1], 4: [2,1,0,0,1]}

def rem_3(a,b):
    a=list(a)
    for j in range(len(a)-1,len(b)-2,-1):
        lead=a[j]
        for i,t in enumerate(b):
            a[j-len(b)+1+i]=(a[j-len(b)+1+i]-lead*t)%3
    return a[:len(b)-1]

for f,p in P.items():
    for e in range(1,f//2+1):
        for tail in product(range(3),repeat=e):
            assert any(rem_3(p,list(tail)+[1])), (f,tail)

def operations(f,k):
    p=P[f];m=3**k
    zero=(0,)*f
    def cn(g): return (g%m,)+(0,)*(f-1)
    def add(a,b): return tuple((x+y)%m for x,y in zip(a,b))
    def sub(a,b): return tuple((x-y)%m for x,y in zip(a,b))
    def mul(a,b):
        w=[0]*(2*f-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                w[i+j]+=x*y
        for j in range(2*f-2,f-1,-1):
            for i in range(f):
                w[j-f+i]-=w[j]*p[i]
        return tuple(x%m for x in w[:f])
    def val(a):
        a=list(a);j=0
        while j<k and all(x%3==0 for x in a):
            a=[x//3 for x in a];j+=1
        return j
    return cn,add,sub,mul,val,list(product(range(m),repeat=f))

# A direct ring check at precision two probes truncation, not just visibility.
ring_combinations=0
for f in (1,2):
    cn,add,sub,mul,val,xs=operations(f,2)
    root_values={val(sub(mul(x,x),cn(2))) for x in xs}
    assert root_values == (set(range(3)) if f==2 else {0})
    for x in xs:
        h=sub(mul(mul(x,x),x),x)
        low=any(val(sub(x,cn(a)))>=1 for a in (0,1,2))
        gatevals=set()
        for u in xs:
            gatevals.add(val(sub(mul(h,u),cn(1))))
            ring_combinations+=1
        assert gatevals == ({0} if low else {0,1,2})

# For higher exponents compress the exact valuation ranges of independent
# variables, confirmed at the residue layer and by simple root lifts.
count=0
sizes=[]
for f in (1,2,3,4):
    cn,add,sub,mul,val,xs=operations(f,1)
    h_unit=0; roots=0
    for x in xs:
        h=sub(mul(mul(x,x),x),x)
        h_unit+=(h!=cn(0))
        if sub(mul(x,x),cn(2))==cn(0):
            roots+=1
            assert mul(cn(2),x)!=cn(0)
    assert h_unit==3**f-3 and roots==2*int(f%2==0)
    for cap in (2,3,4,5):
        e=set()
        small={0:(1,0),1:(0,2),2:(0,2)}
        for x in xs:
            mod_labels=[a for a in range(3) if x==cn(a)]
            if mod_labels:
                extra=small[mod_labels[0]]
                e.add(tuple(min(cap,1+a) for a in extra))
                count+=1
                continue
            e.add((1,1))  # set the large gate U=0
            if not roots:
                continue
            # Matching binary tag, arbitrary independent permitted valuations
            # of the two address gates, the field selector, and both ray variables.
            for u,j,w,y1,y2 in product(range(cap+1),repeat=5):
                active=min(u,j)
                dx,dy=(1,2) if active else (0,0)
                a=min(active,w,y1);b=min(active,w,y2)
                e.add((min(cap,1+dx+a+2*b),min(cap,1+dy+a)))
                count+=1
        target={(min(cap,2),1),(1,min(cap,3))}
        if f>1: target.add((1,1))
        if f%2==0:
            target|={(min(cap,2+a+2*b),min(cap,3+a))
                     for a,b in product(range(cap+1),repeat=2)}
        assert e==target, (f,cap,e,target)
        if cap==5: sizes.append(len(e))
print("finite ring gate pairs:",ring_combinations)
print("exact truncated fixture panels / signature combinations / cap 5 sizes:",
      16,count,sizes)
