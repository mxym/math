#!/usr/bin/env python3
"""Balanced shear interfaces by exact meet in the middle and a weight oracle."""
from itertools import product
from random import Random

def exact(H,m):
    digits=tuple(product(range(-H,H+1),repeat=2))
    left=right={(0,0)}
    for _ in range(m):
        left={(x+a-y-b,y+b) for x,y in left for a,b in digits}
        right={(x+y-a,y-b) for x,y in right for a,b in digits}
    return left & right

def formula(H,m):
    d={}
    for y in range(-H*m,H*m+1):
        b=H*m-abs(y)
        h,r=divmod(b,2*H)
        d[y]=max(0,2*H*m+1+(m+1)*b-2*H*h*(h+1)-2*r*(h+1)-m*abs(y))
    return d

def main():
    panels=interfaces=0
    for H,maxm in ((1,23),(2,12),(3,8)):
        for m in range(maxm+1):
            both=exact(H,m)
            observed={y:0 for y in range(-H*m,H*m+1)}
            for x,y in both:
                observed[y]+=1
            assert observed==formula(H,m)
            panels+=1
            interfaces+=len(both)
    r=Random(8447)
    tests=0
    for _ in range(100):
        H,m=r.randint(1,3),r.randint(1,6)
        a=r.randint(-H*m,H*m)
        vals={sum((i+1)*x for i,x in enumerate(v)) for v in
              product(range(-H,H+1),repeat=m) if sum(v)==a}
        assert len(vals)==max(vals)-min(vals)+1
        tests+=1
    # Rigorous integer bracket for the exact asymptotic constant at m=5000.
    # 1414213/10**6 < sqrt(2) < 1414214/10**6.
    num=sum(formula(1,5000).values())
    assert 2180*5000**3 < num*10000 < 2210*5000**3
    print("shear width panels / total interfaces / weight slices / m5000:",panels,
          interfaces,tests,num)

if __name__=="__main__":
    main()
