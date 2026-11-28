"""Prime-local strips using exact CRT, then exact finite zero words."""
from fractions import Fraction as Q
from math import floor
from itertools import product

J=((Q(2,3),Q(0)),(Q(0),Q(1,2))) # A^{-1}
A=((Q(3,2),Q(0)),(Q(0),Q(2)))
Jb=((Q(1,2),Q(-1,10)),(Q(0),Q(1,5))) # B^{-1}
B=((Q(2),Q(1)),(Q(0),Q(5)))
P=((Q(1,3),Q(1)),(Q(0),Q(1)))
Z=(Q(0),Q(0))
def mv(M,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in M)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-v for v in x)
def run(M,ds,x=Z):
    for d in ds:x=add(mv(M,x),d)
    return x
def den2(z):
    if not z:return 0
    u,v=abs(z.numerator),z.denominator
    def exp(t):return (t&-t).bit_length()-1
    return exp(v)-exp(u)
def inR2(x):
    return all(a.denominator&(a.denominator-1)==0 for a in x)
def mod(a,m):
    if m==1:return 0
    return (a.numerator*pow(a.denominator,-1,m))%m
def nearer(z,a,m):
    # Closest point to z having class a modulo m, with a fixed tie convention.
    return Q(a+m*floor((z-a)/m+Q(1,2)))
def controllable(z,inv,stable,odd_mod):
    x=z;back=[]
    while any(den2(c)>0 for c in x):
        s=stable(x)
        assert all(den2(c)<=0 for c in s) and inR2(x)
        ds=[]
        for curr,y in zip(x,s):
            r=mod(y,4)
            if odd_mod!=1:r+=4*((mod(curr,odd_mod)-r)*pow(4,-1,odd_mod)%odd_mod)
            ds.append(nearer(curr,r,4*odd_mod))
        d=tuple(ds)
        y=mv(inv,sub(x,d))
        u=sub(x,s);uu=sub(y,stable(y))
        assert inR2(y) and all(den2(c)<=0 for c in stable(y))
        assert max(den2(c) for c in uu)<=max(0,max(den2(c) for c in u)-1)
        assert max(map(abs,y))<=10
        x=y;back.append(d)
    assert all(c.denominator==1 for c in x)
    return [x]+back[::-1]

seen=steps=matches=0
for m in range(1,9):
    data=[]
    for a in range(1<<m):
        c=Q(a,1<<m)-floor(Q(a,1<<m)+Q(1,2))
        z=(3*c,Q(1));right=mv(P,z)
        p=controllable(z,J,lambda x:(Q(0),x[1]),3)
        q_rev=controllable(right,B,lambda x:(x[1]/3,x[1]),1)
        s=[neg(mv(B,d)) for d in q_rev[::-1]]
        assert run(A,p)==z and run(Jb,q_rev)==right and run(B,s,right)==Z
        seen+=1;steps+=len(p)+len(s)
        data.append((z,s))
    # Distinguish against another represented residue by a true common suffix.
    for i,(z,s) in enumerate(data):
        assert run(B,s,mv(P,data[i^1][0]))!=Z
        matches+=1
    assert len(set(z for z,_ in data))==1<<m
    assert all(len(s)<=m+2 for _,s in data)

# Test exact bridge-subspace intersection for two bases on each side using the
# determinant criterion in Q. This covers an additional nonidentity bridge.
Vec=[(Q(x),Q(y)) for x,y in product(range(-2,3),repeat=2) if x or y]
def det(u,v):return u[0]*v[1]-u[1]*v[0]
pans=0
for u,v in product(Vec,repeat=2):
    a,b=mv(P,u),mv(P,v)
    assert (det(a,b)==0)==(det(u,v)==0)
    assert det(a,b)==det(u,v)/3
    pans+=1
print("finite-place residue carries:",seen,"; exact steps:",steps,"; distinct-suffix comparisons:",matches)
print("bridge subspace rank panels:",pans)
