#!/usr/bin/env python3
"""Prime-support fixtures, arithmetic covectors, and full bivector replay."""
from itertools import combinations, product
from math import prod, isqrt

def prime(p):
    return p>1 and all(p%q for q in range(2,isqrt(p)+1))

def bit(a,b):
    return (a&b).bit_count()%2

def xor_rows(L):
    z=0
    for x in L:
        z^=x
    return z

def rows(D,r):
    P=sorted({p for d in D for p in range(1,194) if d%p==0 and prime(p)})
    assert all(p%8==1 for p in P)
    assert all(d==prod(p for p in P if d%p==0)for d in D)
    Q=[]
    for p in P:
        squares={pow(t,2,p) for t in range(1,p)}
        a=sum(int(d%p==0)<<j for j,d in enumerate(D))
        b=sum(int((d//p if d%p==0 else d)%p not in squares)<<j for j,d in enumerate(D))
        assert a and len(Q)<193
        Q.append((p,a,b))
    assert all(any(bit(a,x) for _,a,b in Q) for x in range(1,1<<r))
    return Q

def wedge(a,b,r):
    return sum(((bit(a,1<<i)*bit(b,1<<j))^(bit(a,1<<j)*bit(b,1<<i)))<<k
        for k,(i,j) in enumerate(combinations(range(r),2)))

def apply_bivector(x,theta,r):
    return xor_rows((bit(x,1<<i)<<j)^(bit(x,1<<j)<<i)
                    for k,(i,j) in enumerate(combinations(range(r),2))
                    if theta>>k&1)

def nondegenerate(theta,r):
    return all(apply_bivector(x,theta,r) for x in range(1,1<<r))

def quotient_forms(Q,c,r):
    # Standard coordinate representatives except the least nonzero
    # coordinate of the vector that spans the quotient kernel.
    omit=(c&-c).bit_length()-1
    compress=lambda a: (a&((1<<omit)-1)) | ((a>>(omit+1))<<omit)
    return [wedge(compress(x),compress(y),r-1)
            for _,x,y in Q if bit(x,c)==bit(y,c)==0]

def count(forms,r):
    return sum(nondegenerate(theta,r) and not any(bit(x,theta) for x in forms)
               for theta in range(1<<(r*(r-1)//2)))

def main():
    r21=rows((17,41),2); r22=rows((17,89),2)
    easy=(count([wedge(a,b,2) for _,a,b in r21],2),
          count([wedge(a,b,2) for _,a,b in r22],2))
    assert easy==(0,1)
    assert 19**2-17*4**2==89
    yes=rows((17,41,73*89),3)
    no=rows((787688761,105155857,7081),3)
    assert yes==[(17,1,6),(41,2,5),(73,4,1),(89,4,2)]
    assert [(p,a) for p,a,b in no]==list(zip((17,41,73,97,113,137,193),(1,3,5,6,1,3,2)))
    assert {wedge(a,b,3) for _,a,b in no}==set(range(1,8))
    assert not any(not any(bit(wedge(a,b,3),x) for _,a,b in yes) for x in range(1,8))
    Y=[c for c in range(1,8) if count(quotient_forms(yes,c,3),2)]
    N=[c for c in range(1,8) if count(quotient_forms(no,c,3),2)]
    assert Y==[3,4,7] and not N
    assert prime(257) and 257%8==1
    parts={m for m in range(1,17) if m*m%17==257%17}
    square_units={pow(m,2,17) for m in range(1,17)}
    assert parts=={6,11} and not parts & square_units
    assert {m for m in range(1,17) if m*m%17==16}=={4,13}
    assert {4,13}<=square_units
    obstructed = 0
    for x,y in product(range(1,4),repeat=2):
        if x!=y:
            assert wedge(x,y,2)==1
            obstructed+=1
    assert obstructed==6
    print(f"quartic-plus-quadratic class image: {obstructed} obstructed ordered quotient bases")
    print(f"large-vs-small dimensions: rank 2 witnesses {easy}; rank 3 central lines {Y} and {N}")

if __name__=="__main__":
    main()
