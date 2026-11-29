"""Independent rational checks of the parametric signed-mode construction."""
from fractions import Fraction as Q
from itertools import product

def add(x,y): return [a+b for a,b in zip(x,y)]
def mul(t,x): return [t*a for a in x]
def vm(x,A): return [sum(a*v for a,v in zip(x,row)) for row in zip(*A)]
def plus(A,t,B): return [add(x,mul(t,y)) for x,y in zip(A,B)]

def core(c,l):
    L=(2,-1,0); H=(1,-2)
    z=[Q(1,40)]*3;u=[Q(17,80)]*2;y=[Q(1,40)]*2;v=[Q(3,20)]*3
    Z=[z,add(mul(2,z),mul(l,L)),add(z,mul(-c,L))]
    U=[u,add(add(mul(2,u),[-Q(1,4)]*2),mul(l,H)),add(u,mul(-c,H))]
    V=[add(add(mul(2,v),[-Q(1,6)]*3),mul(l,L)),v]
    Y=[add(mul(2,y),mul(l,H)),y]
    B0=[a+b for a,b in zip(Z,U)]+[[0,0,0,Q(1,4),Q(1,4)]]*2
    B1=[[Q(1,6)]*3+[0,0]]*3+[a+b for a,b in zip(V,Y)]
    C0=[row[:3]+[0,0] for row in Z]+[a+[Q(1,4)]*2 for a in V]
    C1=[[Q(1,6)]*3+a for a in U]+[[0,0,0]+a for a in Y]
    return B0,B1,C0,C1

s=[1,0,-1,0,0];r=[2,-1,0,1,-2]
panels=calcs=0
for c,l in product((Q(1,600),Q(1,200),Q(1,110),Q(1,100)),repeat=2):
    A,B,C,D=core(c,l)
    assert vm(s,A)==mul(c,r) and vm(s,B)==[0]*5
    assert vm(r,A)==mul(-l,r) and vm(r,B)==mul(l,r)
    assert all(sum(x)==Q(1,2) for x in A+B)
    assert all(min(row)>0 for row in plus(A,1,B))
    for eps in (Q(0),Q(1,9),Q(1,4),Q(2,5)):
        for z in (Q(-2),Q(-1,3),Q(0),Q(1,2),Q(1),Q(7,4),Q(2)):
            DD=plus([mul(1-eps+eps*z,row) for row in C],eps+(1-eps)*z,D)
            v=s
            for n in range(1,17):
                v=vm(v,DD)
                assert sum(v)==-c*l**(n-1)*(1-2*eps)**n*(z-1)**n
                calcs+=1
    panels+=1
print("Parametric mode pairs / direct rational generating-function tests:",panels,calcs)
