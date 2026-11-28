#!/usr/bin/env python3
"""Exact ideals in small original and augmented truncated tensor rings."""
from fractions import Fraction as F
from itertools import product
from math import comb

def mono(degs): return tuple(product(*(range(e) for e in degs)))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def trmul(p,a,degs):
    out={}
    for b,c in p.items():
        s=plus(a,b)
        if c and all(v<d for v,d in zip(s,degs)): out[s]=c
    return out

def irank(polys,degs):
    # Sparse rational elimination of all monomial multiples of the generators.
    rows={}
    for p in polys:
        for a in mono(degs):
            row=trmul(p,a,degs)
            while row:
                pivot=max(row)
                val=row[pivot]
                if pivot not in rows:
                    rows[pivot]={b:F(c)/val for b,c in row.items()}
                    break
                for b,c in rows[pivot].items():
                    t=row.get(b,0)-val*c
                    if t: row[b]=t
                    elif b in row: del row[b]
    return len(rows)

def pow_sum(deg_x,deg_y,px,py,a,b,k):
    return {(px*i,py*(k-i)):comb(k,i)*a**i*b**(k-i)
            for i in range(k+1) if px*i<deg_x and py*(k-i)<deg_y}

def cyl(deg_x,deg_y,px,py,a,b):
    # Left/right observed nilpotent values are a*x**px, b*y**py.
    M=(deg_x-1)//px+(deg_y-1)//py+1
    dims=(deg_x,deg_y,M,M,M); under=(deg_x,deg_y)
    u=(0,0,1,0,0);v=(0,0,0,1,0);T=(0,0,0,0,1)
    equations=[{u:1,(px,0,0,0,0):-a},
               {v:1,(0,py,0,0,0):-b},
               {T:1,u:-1,v:-1}]
    # If an exponent is truncated at the input ring, multiplication drops it.
    E=0; amax=deg_x*deg_y
    for d in dims[2:]: amax*=d
    lengths=[0]
    for j in range(1,M+1):
        p=pow_sum(deg_x,deg_y,px,py,a,b,j)
        ground=deg_x*deg_y-irank([p],under)
        aug=amax-irank(equations+[{(0,0,0,0,j):1}],dims)
        assert aug==ground,(dims,j,aug,ground)
        lengths.append(ground); E+=1
    lengths.append(lengths[-1])
    profile={j:2*lengths[j]-lengths[j-1]-lengths[j+1]
             for j in range(1,M+1)}
    assert all(v>=0 for v in profile.values())
    assert sum(v*k for k,v in profile.items())==deg_x*deg_y
    return E,{j:k for j,k in profile.items() if k}

def main():
    cases=[(2,2,1,1,1,1),(3,2,1,1,2,-3),(2,3,1,1,-3,2),
           (3,3,2,2,1,1),(3,3,1,2,1,-2),(2,2,1,1,1,0),
           (4,2,2,1,-1,2),(2,4,1,2,3,2),(2,2,2,2,0,0)]
    results=[cyl(*v) for v in cases]
    assert results[0][1]=={1:1,3:1} and results[1][1]=={2:1,4:1}
    assert results[-1][1]=={1:4}
    # Same visible support and the same total dimension need not determine block data.
    assert results[0][1]!=results[5][1] and results[5][1]=={2:2}
    print(len(cases),"tensor fixtures,",sum(e for e,b in results),
          "augmented ideal quotients, two equal-length different Jordan laws PASS")
if __name__=="__main__":main()
