#!/usr/bin/env python3
from collections import Counter
from itertools import product
from math import comb
from random import Random

def bounded(u,t):
    if t<0:return 0
    val=0;m=len(u)
    for x in product((0,1),repeat=m):
        j=sum(x);r=t-sum((v+1)*b for v,b in zip(u,x))
        if r>=0:val+=(-1)**j*comb(r+m-1,m-1)
    return val

def sub_count(w,T):
    m=len(w);M=1+sum(w);u=[M+x-1 for x in w];ans=0
    for k in range(m+1):
        ans+=(-1)**k*sum((-1)**j*comb(m,j)*bounded(u,k*M+T-j) for j in range(m+1))
    return ans

targets=small_comp=0
for w in list(product(range(4),repeat=3))+[(2**100+1,7,13,0),(13,13,17,5,3)]:
    h=Counter(sum(a*b for a,b in zip(w,x)) for x in product((0,1),repeat=len(w)))
    ts=(sorted(h) if sum(w)>100 else range(sum(w)+1))
    for t in ts:
        assert sub_count(w,t)==h[t]
        targets+=1
for cap in product(range(5),repeat=3):
    hist=Counter(sum(x) for x in product(*(range(a+1) for a in cap)))
    for t in range(-1,sum(cap)+2):
        assert bounded(cap,t)==hist[t]
        small_comp+=1

rnd=Random(20131)
panels=components=factor_entries=0
for n in range(3,6):
    for tr in range(14):
        l=[rnd.randint(-1,0) for _ in range(2*n)]
        A=[tuple(range(x,x+2)) for x in l[:n]]
        H=[tuple(range(x,x+2)) for x in l[n:]];H.append((0,))
        def node(y,a,t):
            return y[t]-a[t]+(a[t-1] if t else 0)
        pilot=[rnd.choice(k) for k in A]+[0]
        y0=[rnd.choice(H[t])+pilot[t]-(pilot[t-1] if t else 0) for t in range(n+1)]
        retain=[(u,u+1) for u in y0]
        E=set(rnd.sample(range(n),rnd.randrange(1,n+1)))
        groups=[]
        for e in sorted(E):
            if groups and e==groups[-1][-1]+1:groups[-1].append(e)
            else:groups.append([e])
        groups=[tuple(k) for k in groups]
        components+=len(groups)
        near={G:{t for t in range(n+1) if t in G or t-1 in G} for G in groups}
        residual=set(range(n+1)).difference(*near.values())
        aR=[(None,) if i in E else A[i] for i in range(n)]
        total=0
        for a0 in product(*aR):
            for y in product(*retain):
                a=list(a0)+[0]
                if any(node(y,a,t) not in H[t] for t in residual):continue
                val=1
                for G in groups:
                    z=0
                    for x in product(*(A[i] for i in G)):
                        for i,v in zip(G,x):a[i]=v
                        if all(node(y,a,t) in H[t] for t in near[G]):z+=1
                    factor_entries+=1
                    val*=z
                total+=val
        brute=0
        for a0 in product(*A):
            a=a0+(0,)
            for h in product(*H):
                y=[h[t]+a[t]-(a[t-1] if t else 0) for t in range(n+1)]
                if all(y[t] in retain[t] for t in range(n+1)):brute+=1
        assert total==brute
        panels+=1

print("signed-difference coefficients / bounded-composition cells:",targets,small_comp)
print("inverse-overlap panels / components / weighted factor entries:",panels,components,factor_entries)
