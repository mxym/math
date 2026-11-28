"""Exact arithmetic for one fixed Fibonacci/Heisenberg certificate."""
from fractions import Fraction as Q

# Two coordinates encode a+b*phi in Q(phi), phi^2=phi+1.
def add(x,y):
    return tuple(i+j for i,j in zip(x,y))

def s(x,c):
    return tuple(c*i for i in x)

def mul(x,y):
    a,b=x
    c,d=y
    return a*c+b*d,a*d+b*c+b*d

def sg(x):
    # Twice the value is A + B*sqrt(5).
    a,b=x
    A,B=2*a+b,b
    if A>=0 and B>=0:
        return int(A>0 or B>0)
    if A<=0 and B<=0:
        return -int(A<0 or B<0)
    cmp=(A*A>5*B*B)-(A*A<5*B*B)
    return cmp if A>0 else -cmp

def step_A(v):
    x,y,z,u,w=v
    return x+y,x,z+2*u,u,w

def step_B(v):
    x,y,z,u,w=v
    return 2*x+y,x+y,z,u+w,w

def field_dot(row,v):
    out=(0,0)
    for a,b in zip(row,v):
        out=add(out,mul(a,b))
    return out

v=(3,2,-2,0,1)
w=((1,0),(-1,1),(0,0),(0,0),(0,0))
phi=(0,1)
# lambda(x,y,..)=(phi*x+y)/(2*phi-1).
inv=(Q(-1,5),Q(2,5))
lam=(mul(phi,inv),inv,(0,0),(0,0),(0,0))
assert field_dot(lam,w)==(1,0)
tau=field_dot(lam,tuple((x,0) for x in v))
assert sg(add(tau,(-1,0)))>0
assert all(sg(add((2,0),s(add((x,0),s(y,-v[0])), sign)))>=0
           for x,y in zip(v,w) for sign in (-1,1))
Aw=(add(w[0],w[1]),w[0],*w[2:])
Bw=(add(s(w[0],2),w[1]),add(w[0],w[1]),*w[2:])
assert tuple(mul(phi,z) for z in w)==Aw
assert tuple(mul(mul(phi,phi),z) for z in w)==Bw
for p in range(5):
    e=tuple(int(i==p) for i in range(5))
    for step,alpha in ((step_A,phi),(step_B,mul(phi,phi))):
        got=field_dot(lam,tuple((x,0) for x in step(e)))
        assert got==mul(alpha,lam[p])

obs=lambda x: x[0]+x[2]
a,ab,ba=obs(step_A(v)),obs(step_A(step_B(v))),obs(step_B(step_A(v)))
assert (a,ab,ba)==(3,13,11)
assert all(p>=2 and all(p%j for j in range(2,p) if j*j<=p) for p in (a,ab,ba))
N=a*a*ab*ba
scale=(1,0)
for _ in range(8):
    scale=mul(scale,phi)
assert sg(add((N,0),s(scale,-2**4)))>=0
assert sg(add((N,0),s(scale,-3**4)))<0
# Exact, negative and positive comparisons in the fixed field.
assert sg((0,0))==0 and sg((-2,1))<0 and sg((2,-1))>0
print("PASS: Fibonacci eigenline and both left spectra are exact")
print("PASS: order-sensitive prime observations =", (a,ab,ba), "with N =",N)
print("PASS: exact aggregate floor = 2 in Q(phi)")
