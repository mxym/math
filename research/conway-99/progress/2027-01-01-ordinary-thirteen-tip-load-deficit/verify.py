"""Exact local profiles and incidence-count bounds, using only integers."""
from itertools import combinations_with_replacement as cr
from math import comb
from functools import lru_cache
if not __debug__:raise RuntimeError("Run with assertions enabled.")

def states(p):
    for c in range(2,13-p):
        for n in cr(range(1,6),c):
            if p and n.count(5)>1:continue
            for r in range(13-p-c):
                if (sum(n)+r)%3: continue
                a=(sum(n)+r)//3
                if not 1<=a<=23 or r>a:continue
                L=lambda q:comb(q,2)-max(0,q-6)
                if 3*a-2*r>L(c) or 3*a>L(r+c):continue
                if any(2*i>c-1+min(i,r) for i in n):continue
                need=sum(max(0,2*i-c+1)for i in n)+max(0,2*(c-6)-sum(2*i<c-1 for i in n))
                if need>2*r:continue
                yield a+8-2*c-r,a,r,c,n

def low_and_high():
    low=set();above=[0,9,18,21,24];sizes=[]
    for p in (0,1):
        ct=0
        for score,a,r,c,n in states(p):
            if score<=0:continue
            ct+=1
            # The excess is the sum of max(load-3,0) over incident full pairs.
            excess=sum(max(i-3,0)for i in n)
            if a>=13:
                assert score in range(1,5) and (not p or score==1)
                assert excess>=above[score]
            else:
                x=lambda i: i if a==r else max(0,2*i-c+1)
                low.add((score,n.count(1),n.count(2),n.count(1)*x(1),n.count(2)*x(2)))
        sizes.append(ct)
    assert sizes==[45,11]
    print('positive rows lone,paired:',sizes)
    return tuple(sorted(low))

LOW=low_and_high()
print('low columns:',LOW)

@lru_cache(None)
def lowcap(n1,n2):
    # (positive deviation, #load1, #load2, #private on 1, #private on 2) 
    types=LOW
    C=[t for t in types if t[1]<=n1 and t[2]<=n2]
    @lru_cache(None)
    def rec(x,a,b,c,d,t):
        if x==len(C) or not t:return 0
        v,i,j,u,w=C[x]
        best=rec(x+1,a,b,c,d,t)
        if i<=a and j<=b and u<=c and w<=d:best=max(best,v+rec(x,a-i,b-j,c-u,d-w,t-1))
        return best
    return rec(0,2*n1,2*n2,n1,2*n2,13)

def highcap(positive):
    ans=0
    for h in range(1,7):
        for delta,price in enumerate([0,9,18,21,24]):
            if not delta:continue
            req=9*(h-1)+price
            if req<=2*positive and req-comb(h,2)-(h-1)<=positive:
                ans=max(ans,h-1+delta)
    return ans

def check(m,s,price):
    # Include every histogram below the claimed price (also those exactly at it).
    need=8*13+2*m-4*s
    seen=0
    rmax=price-15*m+6*s
    assert rmax>=0
    for n1 in range(1+rmax//3):
        for n2 in range(rmax-3*n1+1):
            for n5 in range(rmax-3*n1-n2+1):
                n4=5*m-3*s+2*n1+n2-2*n5
                n3=s-n1-n2-n4-n5
                if min(n4,n3)<0:continue
                n=[0,n1,n2,n3,n4,n5]
                p=sum(comb(i,2)*n[i]for i in range(1,6))
                assert p==15*m-6*s+3*n1+n2+n5
                if p==price:continue
                seen+=1
                assert lowcap(n1,n2)+highcap(n4+2*n5)<need
    print('PASS',m,s,'P >=',price,'histograms strictly below',seen)
TABLE=[[17,29,[104,93,84,76]],[18,29,[120,111,101,93,83]],[19,30,[126,117,108,99,90]],[20,31,[132,124,114,107,96]],[21,32,[140,132,123,114]],[22,33,[147,138,129,120]],[23,34,[153,146,137,126]]]
for m,start,prices in TABLE:
    for s,p in enumerate(prices,start):
        check(m,s,p)

