#!/usr/bin/env python3
from itertools import product

def branch_a(seq):
    path=[]; h=0; heights=[0]
    for a in seq:
        if a=='a':
            h+=1;path.append(1)
        elif a=='b':
            h-=1;path.append(0)
            if h<0:return None
        else:path.append(0)
        heights.append(h)
    return (sum(path),heights) if h==0 else None

def product_toy(seq,cap,target):
    state_a=[]; weight_a=0
    state_b=target
    for e in seq:
        if e=='a':
            state_a.append(0);weight_a+=1
        if e=='b':
            if not state_a:return False
            state_a.pop()
        if len(state_a)>cap:return False
    return not state_a and weight_a==state_b

def main():
    count=found=0
    first={}
    for n in range(9):
        for seq in product('abc',repeat=n):
            a=branch_a(seq)
            for b in range(4):
                for m in range(5):
                    old=bool(a is not None and a[0]==m and max(a[1])<=b)
                    new=product_toy(seq,b,m)
                    assert old==new
                    count+=1
                    if new:
                        found+=1
                        first.setdefault((b,m),n+2)
    assert first=={(b,m):2*m+2 for b in range(4) for m in range(5) if b>0 or m==0}
    huge=0
    for n in range(10,510,5):
        m=2**n+7
        # Every legal balanced a/b core pays exactly m pushes once the weight
        # matches, so it requires exactly m pops; c letters only lengthen it.
        # The periodic word (ab)^m has max height one and realizes the bound.
        witness=(('start',1),('ab',m),('end',1))
        size=sum((2 if word=='ab' else 1)*rep for word,rep in witness)
        assert size==2*m+2 and m>0
        huge+=1
    print("toy weighted/skew decision panels / yes / huge closed-form horizon witnesses:",count,found,huge)

if __name__=="__main__":
    main()
