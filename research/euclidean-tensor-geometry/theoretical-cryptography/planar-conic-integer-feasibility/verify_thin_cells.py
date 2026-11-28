"""Pell normalization and square-root thin slices checked independently."""
from math import isqrt
from itertools import product


def mul(a,b,D):
    x,y=a
    u,v=b
    return x*u+D*y*v,x*v+y*u


def norm(a,D):
    x,y=a
    return x*x-D*y*y


def sign(a,D):
    x,y=a
    if y==0:
        return (x>0)-(x<0)
    if x==0 or (x>0)==(y>0):
        return (y>0)-(y<0)
    return ((x*x>D*y*y)-(x*x<D*y*y))*((x>0)-(x<0))


def seeds(D,eps,H):
    p,q=eps
    R=p+D*q+H+2
    ans=[]
    for u,v in product(range(-R,R+1),repeat=2):
        if abs(norm((u,v),D))>H or (u,v)==(0,0):
            continue
        s=sign((u,v),D)
        p0,q0=s*u,s*v
        if sign((p0-1,q0),D)>=0 and sign((p0-p,q0-q),D)<0:
            ans.append((u,v))
    return ans


def inv(U,V):
    if U%2!=1 or V%3!=1:
        return None
    return (V-1)//3,(U-1)//2


def good(x,y,N,mode):
    return abs(x)<=N and ((x+2*y)%5 in (1,3)) and (y>=-x if mode else y<=2*x+3)


def orbit(a,eps,D,n):
    unit=eps if n>=0 else (eps[0],-eps[1])
    for _ in range(abs(n)):
        a=mul(a,unit,D)
    return a


tests=0
for D,eps in [(2,(3,2)),(3,(2,1)),(5,(9,4)),(6,(5,2)),(7,(8,3))]:
    assert norm(eps,D)==1
    for H,N,mode in product((3,9),(17,39,80),(0,1)):
        seed=seeds(D,eps,H)
        raw={(x,y) for x in range(-N,N+1) for y in range(-400,401)
             if abs(norm((2*y+1,3*x+1),D))<=H and good(x,y,N,mode)}
        recovered=set()
        for a in seed:
            for j in range(-14,15):
                U,V=orbit(a,eps,D,j)
                point=inv(U,V)
                if point is not None and good(*point,N,mode):
                    recovered.add(point)
        assert recovered==raw
        tests+=1


def sqgood(x,y,n,mode):
    return 0<=x<=n and (x+2*y)%6 in (1,4) and (mode or 3*y>=x+2)


p_tests=0
for H,N,mode in product(range(0,12),(31,57,99),(0,1)):
    raw={(x,y) for x in range(N+1) for y in range(-50,N+70)
         if abs(2*(3*y-x-2)**2-5*x)<=H and sqgood(x,y,N,mode)}
    derived=set()
    lim=isqrt((5*N+H)//2)
    for V,h in product(range(-lim,lim+1),range(-H,H+1)):
        j=2*V*V-h
        if j%5:
            continue
        x=j//5
        if (V+x+2)%3:
            continue
        y=(V+x+2)//3
        if sqgood(x,y,N,mode):
            derived.add((x,y))
    assert raw==derived
    p_tests+=1
print("%d shifted Pell norm and residue fixtures, %d parabolic thin-slice fixtures PASS"%(tests,p_tests))
