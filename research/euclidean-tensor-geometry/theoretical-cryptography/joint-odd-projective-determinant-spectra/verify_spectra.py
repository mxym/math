#!/usr/bin/env python3
"""Independent joint and small-excess integer and cyclotomic checks."""
from itertools import product,combinations_with_replacement
from fractions import Fraction
from math import prod,lcm

def reachable(gens,N):
    # Expanding a finite product of geometric series and extracting support.
    coeff=[1]+[0]*N
    for g in sorted(set(gens)):
        for j in range(g,N+1):
            coeff[j]+=coeff[j-g]
    return {j for j in range(1,N+1) if coeff[j]}

def e_piece(p,L,B):
    return (p**L,(p-1)*p**(L-B))

def main():
    one=e_piece(3,2,1);two=e_piece(5,2,1)
    gens=sorted(prod(choice) for choice in product(one,two))
    assert gens==[120,150,180,225]
    J=reachable(gens,2000)
    J2={120*a+150*b+180*c+225*d for a,b,c,d in product(range(17),repeat=4)
        if 0<120*a+150*b+180*c+225*d<=2000}
    assert J==J2
    assert 165 in reachable(one,2000)&reachable(two,2000) and 165 not in J
    assert 345 in J and not any(x*y==345 for x,y in product(reachable(one,345),reachable(two,345)))
    assert min(J)==120
    print(f"joint generators {gens}: {len(J)} positive members through 2000; 165 no, 345 yes but not a product")

    # Recheck small-excess p-packet scalar weights from the integer
    # divisibility model, independently across profiles and multiplicities.
    cards=0
    for p in (3,5,7,11):
        for r in range(2,6):
            for e in combinations_with_replacement(range(1,5),r):
                e=e[::-1];L=sum(e);B=1+sum(e[3::2]);w=L-B
                for m in range(1,p):
                    for j in range(1,sum(e)+1):
                        M=sum(min(j,z) for z in e[1::2])
                        choice=(p-1)*p**(L-M+j-1)
                        d=m*(p-1)*p**w
                        assert choice== (p-1)*p**w or choice>d
                        cards+=1
                    dl=m*(p-1)
                    assert all((dl-x*p**B)%(p-1)!=0
                               for x in range(1,dl//(p**B)+1))
    # Independent Gaussian-ring identity modulo Z^2+Z+1.
    def mul(a,b):
        x,y=a;z,w=b
        return (x*z-y*w,x*w+y*z-y*w)
    assert mul((1,2),(1,2))==(-3,0)
    def shape(q,r):
        # magnitude exponents mod Z, supported at 3 and the other prime 5.
        H={(Fraction(0),Fraction(0)),(Fraction(1,2),Fraction(0))}
        k=1
        while ((q*k)%1,(r*k)%1) not in H:k+=1
        return k
    assert shape(Fraction(1,4),Fraction(0))==2
    assert shape(Fraction(0),Fraction(1,4))==4
    print(f"small-excess packet arithmetic: {cards} panels; quarter-root quotient orders 2 and 4")

if __name__=="__main__":
    main()
