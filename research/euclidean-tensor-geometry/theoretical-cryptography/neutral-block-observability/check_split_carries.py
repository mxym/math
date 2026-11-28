#!/usr/bin/env python3
"""Direct matrix observations against exact split carry control."""
from itertools import product
from fractions import Fraction as F

def mv(A,x):
    return tuple(sum(a*b for a,b in zip(r,x)) for r in A)

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def neg(x):
    return tuple(-a for a in x)

def head(M,w):
    """Horner evaluation from the high end, independent of constraints."""
    h=(0,)*len(M)
    for d in reversed(w):
        h=add(mv(M,h),d)
    return h

def check(words,A,C,Z,AI,q,nu,bound):
    za,zp,zz = (0,)*len(A),(0,)*len(C),(0,)*len(Z)
    c=za
    phased=zp
    short=zz
    allowed=True
    for i,(a,p,z) in enumerate(words):
        c=mv(AI,add(c,a))
        if any(x.denominator!=1 or abs(x)>bound for x in c):
            allowed=False
        for _ in range(i % q):
            p=mv(C,p)
        phased=add(phased,p)
        if i<nu:
            for _ in range(i):
                z=mv(Z,z)
            short=add(short,z)
    allowed = allowed and (c,phased,short)==(za,zp,zz)
    truth=(head(A,[d[0] for d in words]),
           head(C,[d[1] for d in words]),
           head(Z,[d[2] for d in words]))==(za,zp,zz)
    assert allowed==truth
    return int(truth)

def main():
    panels = [
      (((2,),),((-1,),),((0,),),((F(1,2),),),2,1,4,
       [((0,),(0,),(0,)),((1,),(1,),(1,)),((-1,),(-1,),(-1,)),
        ((2,),(-1,),(1,))]),
      (((2,1),(1,1)),((0,-1),(1,0)),((0,1),(0,0)),
       ((F(1),F(-1)),(F(-1),F(2))),4,2,4,
       [((0,0),(0,0),(0,0)),((1,0),(0,1),(0,1)),
        ((-1,0),(0,-1),(0,-1)),((1,-1),(1,0),(0,0))]),
      (((0,-2),(2,0)),(),(),
       ((F(0),F(1,2)),(F(-1,2),F(0))),1,0,4,
       [((0,0),(),()),((1,0),(),()),((0,2),(),())]),
      ((),((1,),),((0,1),(0,0)),(),1,2,0,
       [((),(0,),(0,0)),((),(1,),(1,0)),((),(-1,),(-1,0)),
        ((),(0,),(0,1))]),
    ]
    words=zeros=0
    for *data,digits in panels:
        for n in range(8):
            for w in product(digits,repeat=n):
                zeros+=check(w,*data)
                words+=1
    # A rational-block coordinate check: x+y and y diagonalize a
    # triangular mixed operator. An integer shear is not needed in general.
    M=((2,1),(0,1))
    for n in range(7):
        for w in product(((0,0),(1,-1),(-2,1)),repeat=n):
            result=head(M,w)
            u=head(((2,),),[(a+b,) for a,b in w])[0]
            v=head(((1,),),[(b,) for a,b in w])[0]
            assert result==(u-v,v)
    print("split digit words / zero words:",words,zeros)

if __name__=="__main__":
    main()
