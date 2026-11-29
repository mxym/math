#!/usr/bin/env python3
"""Exhaustive low-cap weighted geometry templates and prefix budget checks."""
from functools import reduce
from itertools import combinations, product
from math import gcd

def primitive(z):
    g = reduce(gcd, z, 0)
    return [x//g for x in z] if g else z

def reduce_against(v, basis):
    v=list(v)
    for j,w in basis:
        if v[j]:
            a,b=w[j],v[j]
            g=gcd(a,b)
            v=primitive([(a//g)*x-(b//g)*y for x,y in zip(v,w)])
    return v

def echelon(rows):
    basis=[]
    for v in rows:
        u=reduce_against(v,basis)
        j=next((i for i,x in enumerate(u) if x),None)
        if j is not None:
            basis.append((j, primitive(u)))
            basis.sort()
    return basis

def eqrows(t, groups, denominators):
    rows=[]
    for partition, den in zip(groups,denominators):
        for block in partition:
            a=block[0]
            for b in block[1:]:
                v=[0]*(2*t)
                v[2*a],v[2*a+1],v[2*b],v[2*b+1]=den,1,-den,-1
                rows.append(v)
    return rows

def tight(t, rows):
    basis=echelon(rows)
    for a,b in combinations(range(t),2):
        z=[0]*(2*t)
        y=z[:]
        z[2*a],z[2*b]=1,-1
        y[2*a+1],y[2*b+1]=1,-1
        if not any(reduce_against(z,basis)) and not any(reduce_against(y,basis)):
            return True
    return False

def partitions(a,b):
    yield (tuple(range(a+b)),)
    if a==2:
        for tag in product((0,1),repeat=b):
            if 0 in tag and 1 in tag:
                yield tuple((side,)+tuple(2+i for i,t in enumerate(tag) if t==side)
                            for side in (0,1))

def geometry():
    menus=0
    panels={1:[0,0],2:[0,0],3:[0,0]}
    for m in (1,2,3):
        M=1+m
        for a in (1,2):
            for c in range(1,M+1):
                t=a+c
                N=2*t
                B=pow(2,1+N*N.bit_length())
                den=[pow(B,t**i) for i in range(m)]
                menus+=1
                for groups in product(tuple(partitions(a,c)),repeat=m):
                    rows=eqrows(t,groups,den)
                    forced=tight(t,rows)
                    # Check that d=2,m=3 excludes *every* balanced rank
                    # template, even when some mass equations are infeasible.
                    if m==3:
                        assert forced
                    if m==1:
                        assert not forced
                    panels[m][0]+=1
                    panels[m][1]+=forced
    assert 0<panels[2][1]<panels[2][0]
    # Actual mass-feasible two-direction rectangle at d=2.
    den=(4,9)
    p=[(0,0),(1,-4),(1,-9),(2,-13)]
    projection=lambda x,d:d*x[0]+x[1]
    for d in den:
        assert sorted(projection(p[i],d) for i in (0,3)) == sorted(
            projection(p[i],d) for i in (1,2))
    assert len(set(p))==4
    print("Dyadic rank menus / balanced templates / forced collisions by views:",
          menus, tuple((n,c) for n,c in panels.values()))

def staging():
    trials=0
    for d in (2,3,6,33,1024):
        total=roots=0
        old=1
        for j in range(13):
            n=2**(2**j)
            m=2**(j+4)*d*(j+3)
            r=1+2**j
            total+=m
            roots+=m*(d-1)*r
            assert m==2*d*(2**(j+3)*(j+3))
            assert total<=2**(j+5)*d*(j+3)
            assert roots<=2*m*(d-1)*r
            assert 2**r==2*n<=2*max(2,(old+1)**2)
            assert old<n
            old=n
            trials+=1
    print("Exact capacity / prefix-length / symbolic-size panels:", trials)

if __name__=="__main__":
    geometry()
    staging()
