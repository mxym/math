"""Exact distinct outputs versus canonical integer pairs."""
from fractions import Fraction as F
from itertools import product


def canon(b,t,z):
    assert z
    while z%b==0:
        t+=1
        z//=b
    return t,z


def exact(b,t,z):
    return F(z)*F(b)**t


def solve(v,columns,costs,d,n,t,z):
    (a,c),(b,e)=columns
    x,y=t-v[0],z-v[1]
    det=a*e-b*c
    p,q=x*e-y*b,a*y-c*x
    if p%det or q%det:
        return False
    p,q=p//det,q//det
    return p>=0 and q>=0 and d+costs[0]*p+costs[1]*q<=n


signed=[
    ((1,-2),((1,2),(2,-1)),(1,2),3),
    ((-1,4),((-1,2),(1,1)),(2,1),1),
]


def finite_raw(n,sectors):
    out=set()
    for v,((a,c),(b,e)),(w1,w2),d in sectors:
        for p in range(1+(n-d)//w1):
            for q in range(1+(n-d-w1*p)//w2):
                out.add((v[0]+a*p+b*q,v[1]+c*p+e*q))
    return out


def reverse_layers(points,n,b):
    if not points:
        return set()
    lo=min(t for t,z in points)
    hi=max(t for t,z in points)
    lim=max(abs(z) for t,z in points)
    out=set()
    power=1
    k=0
    while power<=lim:
        for T in range(lo+k,hi+k+1):
            for u in range(-(lim//power),lim//power+1):
                if u%b and any(solve(*s,n,T-k,power*u) for s in signed):
                    out.add((T,u))
        k+=1
        power*=b
    return out


for b,n in product((2,3,4,6,10),range(3,29)):
    points=finite_raw(n,signed)
    raw={exact(b,t,z) for t,z in points}
    canonical={canon(b,t,z) for t,z in points if z}
    assert canonical==reverse_layers(points,n,b)
    assert {exact(b,T,u) for T,u in canonical}|({0} if any(z==0 for t,z in points) else set())==raw
    assert len(canonical)==len(raw)-int(0 in raw)


for b,n in product((2,3,4,8),(24,48,72,96,120)):
    A={(t,z) for t in range(n+1) for z in range(n-t+1)}
    B={(u+v,2*u+v) for u in range(n//2+1) for v in range(n-2*u+1)}
    points=A|B
    raw={z*b**t for t,z in points}
    assert len(raw)==len({canon(b,t,z) for t,z in points if z})+1
    c=F(2*(b-1),3*b)-F(1,2*(b+1))+F(b-1,2*b)*sum(
        F(1,b**j+1) for j in range(1,31))
    assert abs(len(raw)-c*n*n) < 4*n
print("130 signed and noncoprime-phase horizons, 20 irrational-coefficient budget checks PASS")
