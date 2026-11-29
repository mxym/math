#!/usr/bin/env python3
"""Compare remainder ranks with evaluation/Hermite data; check actual Lie kernel."""
import itertools as it
import math
import random
from fractions import Fraction as Q

def rank(cols):
    if not cols:
        return 0
    basis={}
    for col in cols:
        v=[Q(x) for x in col]
        for j in sorted(basis):
            if v[j]:
                a=v[j]
                v=[x-a*y for x,y in zip(v,basis[j])]
        j=next((i for i,x in enumerate(v) if x),None)
        if j is not None:
            basis[j]=[x/v[j] for x in v]
    return len(basis)

def times(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def rem(a,P):
    n=len(P)-1
    r=list(a)+[0]*max(0,n-len(a))
    for j in range(len(r)-1,n-1,-1):
        top=r[j]
        for i,p in enumerate(P):
            r[j-n+i]-=top*p
    return r[:n]

def stack_rem(v,P):
    return [a for f in v for a in rem(f,P)]

def jet(f,x,r): # (r!)^(-1) times derivative
    return sum(math.comb(i,r)*a*x**(i-r) for i,a in enumerate(f) if i>=r)

def check_profiles():
    rng=random.Random(52614)
    families=[[[tuple(rng.randint(-2,2) for _ in range(7))
                for _ in range(2)] for _ in range(s)] for s in range(1,9) for _ in range(3)]
    distinct=multiple=0
    for fam in families:
        for n in range(1,7):
            for k in range(6):
                pts=rng.sample(range(-12,13),n) if k<3 else rng.choices(range(-3,4),k=n)
                P=[1]
                for x in pts:
                    P=times(P,[-x,1])
                obs=[stack_rem(v,P) for v in fam]
                herm=[[jet(f,x,j) for f in v for x in sorted(set(pts))
                       for j in range(pts.count(x))] for v in fam]
                assert rank(obs)==rank(herm)
                if len(set(pts))==n:
                    distinct+=1
                else:
                    multiple+=1
    panels=0
    for a,b in it.product(range(1,10),repeat=2):
        fam=[]
        for j in range(1,a+1):
            fam.append([(0,)*j+(1,), (0,)])
        for j in range(1,b+1):
            fam.append([(0,), (0,)*j+(1,)])
        for n in range(1,max(a,b)+2):
            # irreducible Eisenstein witness, and generic distinct rational matrix
            obs=[stack_rem(v,[-2]+[0]*(n-1)+[1]) for v in fam]
            vals=[[jet(f,x,0) for f in v for x in range(1,n+1)] for v in fam]
            assert rank(obs)==rank(vals)==min(a,n)+min(b,n)
            panels+=1
    print("Rank profiles / distinct CRT cases / repeated Hermite cases / two-channel panels:",
          len(families),distinct,multiple,panels)

def prod(x,y):                    # matrix unitriangular coordinates
    a,b,c=x
    u,v,w=y
    return (a+u,b+v,c+w+a*v)

def inv(x):
    a,b,c=x
    return (-a,-b,a*b-c)

def powg(x,n):
    if n<0:
        x,n=inv(x),-n
    g=(0,0,0)
    for _ in range(n):
        g=prod(g,x)
    return g

def check_nonabelian():
    count=0
    for n in range(-4,5):
        for k in range(-4,5):
            for x in range(-4,5): # evaluate independent word coordinates even at bad t=0
                A,B,C=(x,0,0),(0,x,0),(0,0,x**3)
                com=prod(prod(prod(powg(A,n),powg(B,k)),powg(A,-n)),powg(B,-k))
                assert com==(0,0,n*k*x*x)
                # The third generator and commutator are central; their rational log span
                # is t^2 E_13, t^3 E_13, not the span of all three generator logs.
                for j in range(-2,3):
                    g=prod(com,powg(C,j))
                    assert g==(0,0,n*k*x*x+j*x**3)
                    count+=1
    print("Paired unipotent-kernel class-two evaluations:",count)

if __name__=="__main__":
    check_profiles()
    check_nonabelian()
