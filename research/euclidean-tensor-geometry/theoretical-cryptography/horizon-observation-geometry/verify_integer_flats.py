"""Exact integer-flat signature counts for small two-dimensional recurrences."""
from itertools import product, combinations
from fractions import Fraction
from math import gcd

zero=(0,0)
D=tuple(product(range(-3,4),repeat=2))
DS=set(D)
def mul(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def trans(A): return tuple(zip(*A))
def step(A,z,d): return add(mul(A,z),d)
def recover(A,z):
    a,b=A[0]; c,d=A[1]; det=a*d-b*c; adj=((d,-b),(-c,a))
    initial=z;p=[]
    for _ in range(30):
        if z in DS: break
        # Exact lattice residue, independently of the affine-flat count.
        for digit in sorted(D,key=lambda x:(sum(t*t for t in x),x)):
            y=mul(adj,sub(z,digit))
            if y[0]%det==y[1]%det==0:
                z=tuple(v//det for v in y);p.append(digit);break
        else: raise AssertionError("missing digit residue")
    assert z in DS
    word=[z]+p[::-1]
    x=zero
    for digit in word:x=step(A,x,digit)
    assert x==initial
    return len(word)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def line(row,val):
    a,b=row;g=gcd(a,b)
    if val%g:return None
    s=1 if (a or b)>0 else -1
    return tuple(s*k//g for k in (a,b,val))
def eg(a,b):
    if b==0:return abs(a),1 if a>=0 else -1,0
    g,x,y=eg(b,a%b);return g,y,x-a//b*y
def canonical_witnesses(lines):
    points=set()
    for (a,b,c),(d,e,f) in combinations(sorted(lines),2):
        det=a*e-b*d
        if det and (c*e-b*f)%det==0 and (a*f-c*d)%det==0:
            points.add(((c*e-b*f)//det,(a*f-c*d)//det))
    witnesses=set(points)
    for a,b,c in lines:
        g,u,v=eg(a,b)
        assert g==1 and a*u+b*v==1
        for t in range(len(lines)+1):
            z=(c*u+b*t,c*v-a*t)
            if z not in points:
                witnesses.add(z);break
        else: raise AssertionError("no integer point on isolated line")
    for t in range(2*len(lines)+1):
        z=(t,t*t)
        if all(a*z[0]+b*z[1]!=c for a,b,c in lines):
            witnesses.add(z);break
    else: raise AssertionError("no ambient witness")
    assert len(witnesses)==1+len(lines)+len(points)
    return witnesses,len(points)
panels=lines_total=points_total=replayed=longest=0
for A,L,depth in [
    (((2,0),(0,3)),(1,1),3),
    (((2,1),(0,2)),(1,0),3),
    (((3,-4),(4,3)),(1,0),2),
    (((2,0),(0,-2)),(2,2),3),
]:
    Y={zero};row=L;groups=[]
    for n in range(depth+1):
        groups.append((row,{dot(L,y) for y in Y}))
        for low in [0,1] if n else [0]:
            if n==0 and A!=((2,0),(0,3)):continue
            line_set={line(rr,-v) for rr,V in groups[low:] for v in V}-{None}
            witnesses,pcount=canonical_witnesses(line_set)
            profiles=set()
            for z in witnesses:
                sig=tuple(v if -v in V else None for rr,V in groups[low:]
                          for v in [dot(rr,z)])
                profiles.add(sig)
                longest=max(longest,recover(A,z))
                replayed+=1
            assert len(profiles)==len(witnesses)
            panels+=1;lines_total+=len(line_set);points_total+=pcount
        if n<depth:
            Y={add(mul(A,y),d) for y in Y for d in D}
            row=mul(trans(A),row)
print("exact horizon-flat panels:",panels,"; distinct line rows:",lines_total,
      "; integral crossed flats:",points_total)
print("integer witnesses replayed through digits:",replayed,"; greatest prefix length:",longest)
