#!/usr/bin/env python3
"""Exact small physical graphs and Q(sqrt(2)) checks of the cubic cap."""
from collections import deque
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import product

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")

@dataclass(frozen=True)
class Q2:
    a: F=F(0)
    c: F=F(0)
    def __add__(x,y):
        y=q(y)
        return Q2(x.a+y.a,x.c+y.c)
    __radd__=__add__
    def __neg__(x): return Q2(-x.a,-x.c)
    def __sub__(x,y): return x+-q(y)
    def __rsub__(x,y): return q(y)+-x
    def __mul__(x,y):
        y=q(y)
        return Q2(x.a*y.a+2*x.c*y.c,x.c*y.a+x.a*y.c)
    __rmul__=__mul__
    def inverse(x):
        s=x.a*x.a-2*x.c*x.c
        return Q2(x.a/s,-x.c/s)
    def __truediv__(x,y): return x*q(y).inverse()
    def __rtruediv__(x,y): return q(y)*x.inverse()
    def sign(x):
        a,c=x.a,x.c
        if a>=0 and c>=0: return int(a>0 or c>0)
        if a<=0 and c<=0: return -int(a<0 or c<0)
        return (1 if a>0 else -1)*(1 if a*a>2*c*c else -1)
    def __lt__(x,y): return (x-y).sign()<0
    def __le__(x,y): return (x-y).sign()<=0
    def __gt__(x,y): return (x-y).sign()>0
    def __ge__(x,y): return (x-y).sign()>=0

def q(x): return x if isinstance(x,Q2) else Q2(F(x))
rt=Q2(F(0),F(1))
b=2*rt

def floor2(x):
    a,d=0,1
    assert x>=0
    while q(d)<=x: d*=2
    while d-a>1:
        c=(a+d)//2
        if q(c)<=x: a=c
        else: d=c
    return a

def g(z,L,sgn):
    h=1/(z-sgn)
    for _ in range(L-1): h=1/(z-h)
    return h

def last_core_pivot(z,R):
    h=z
    for j in range(1,R):
        h=z-(3 if j==1 else 2)/h
        assert h>0
    return h

def scalar(z,R,L,s):
    return z-s-g(z,L,s)-2/last_core_pivot(z,R)

def grad_down(z,R,L,s):
    d=[1/(z-s-g(z,L,s))]
    for _ in range(R-1): d.append(1/(z-2*d[-1]))
    return d

def rooted_inverse(z,R,L,s,j):
    d=grad_down(z,R,L,s)
    if not j: return 1/(z-3*d[R-1])
    u=1/(z-2*d[R-1])
    for k in range(1,j): u=1/(z-u-d[R-k-1])
    return 1/(z-u-2*d[R-j-1])

calibrations=0
for L in range(1,4):
    delta=g(b,L,1)-(rt-1)
    nu=rt/delta
    R=floor2(nu)-4
    assert R>=3
    a=nu-(R+3)
    assert a>=1 and a<2
    h=scalar(b,R,L,1)
    assert h==rt*a/((R+3)*(R+3+a))
    assert scalar(b-F(1,(R+3)**3),R,L,1)>0
    assert scalar(b-F(24,(R+3)**3),R,L,1)<0
    assert rooted_inverse(b,R,L,1,0)==rt*R/(R+3)+6/((R+3)**2*h)
    avg=lambda j:(rooted_inverse(b,R,L,1,j)+rooted_inverse(b,R,L,-1,j))/2
    assert avg(0)-avg(R//2)>F(1,2)
    calibrations+=1

def assert_spd(A):
    A=[list(row) for row in A]
    n=len(A)
    for j in range(n):
        p=A[j][j]
        assert p>0
        for i in range(j+1,n):
            for k in range(i,n):
                A[k][i]-=A[k][j]*A[i][j]/p
                A[i][k]=A[k][i]

for L in range(1,9):
    B={}
    def edge(x,y,h):
        assert x!=y and (x,y) not in B
        B[x,y]=B[y,x]=q(h)
    keys=[(A,l,w) for A in (0,1) for l in range(L+1) for w in (0,1) if l or not w]
    for A in (0,1):
        for j in range(L):
            edge((A,j,0),(A,j+1,0),1-2*A)
            edge((A,j+1,0),(A,j+1,1),rt)
    for j in range(1,L+1): edge((0,j,1),(1,j,1),1)
    edge((0,0,0),(1,0,0),1)
    edge((0,L,0),(1,L,0),-1)
    z=b-F(1,100*(L+2)**2)
    assert_spd([[(z if x==y else q(0))-B.get((x,y),q(0)) for y in keys] for x in keys])

# Construct actual signed edges, independently compare all root/interior moments
# to the two collapsed symmetric sectors expanded on full leaf addresses.
def addresses(R):
    return [()]+[(j,)+w for d in range(1,R+1)
                 for j in range(3) for w in product((0,1),repeat=d-1)]

def physical(R,L):
    D=addresses(R)
    S=[x for x in D if len(x)==R-1]
    A={}
    def edge(x,y,s=1):
        assert x!=y and y not in A.get(x,{})
        A.setdefault(x,{})[y]=s
        A.setdefault(y,{})[x]=s
    for copy in (0,1):
        for x in D:
            if x: edge((copy,"t",x),(copy,"t",x[:-1]))
    for x in S:
        for a in (0,1):
            edge((0,"t",x+(a,)),(1,"t",x+(a,)))
            edge((0,"v",x,L,a),(1,"v",x,L,a^1))
            for j in range(1,L+1):
                for c in (0,1):
                    # longitudinal edge carries a labeling swap only in copy B
                    v=(c,"v",x,j,a^c)
                    u=(c,"t",x+(a,)) if j==1 else (c,"v",x,j-1,a)
                    edge(u,v)
                    edge((c,"v",x,j,a),(c,"w",x,j),1-2*a)
                if a==0: edge((0,"w",x,j),(1,"w",x,j))
    assert all(len(adj)==3 for adj in A.values())
    def color(t):
        c,kind,x,*q=t
        return (c+len(x)+(0 if kind=="t" else 1+q[0]+int(kind=="w")))%2
    assert all(color(x)!=color(y) for x,adj in A.items() for y in adj)
    v=list(A)[0]
    seen={v};k=deque([v])
    while k:
        for y in A[k.popleft()]:
            if y not in seen: seen.add(y);k.append(y)
    assert len(seen)==len(A)
    assert len(A)==(12+9*L)*2**(R-1)-4
    return A

def sector(R,L,s):
    D=addresses(R)
    A={}
    def edge(x,y,h):
        A.setdefault(x,{})[y]=h
        A.setdefault(y,{})[x]=h
    for x in D:
        if x: edge(("t",x),("t",x[:-1]),1)
        if len(x)==R:
            A["t",x]["t",x]=s
            old=("t",x)
            for j in range(1,L+1):
                new=("v",x,j)
                edge(old,new,1)
                old=new
            A[old][old]=s
    return A

def moments(A,a,q):
    f={a:1}
    out=[]
    for t in range(q):
        out.append(f.get(a,0))
        g={}
        for x,v in f.items():
            if v:
                for y,z in A[x].items(): g[y]=g.get(y,0)+v*z
        f=g
    return out

physical_count=vertices=walks=0
for R,L in [(3,1),(3,2),(4,2),(5,1),(6,1)]:
    A=physical(R,L)
    Sp,Sm=sector(R,L,1),sector(R,L,-1)
    for x in [(),(0,)+(0,)*(R//2-1)]:
        for h,pp,mm in zip(moments(A,(0,"t",x),2*R+2*L+7),
                           moments(Sp,("t",x),2*R+2*L+7),
                           moments(Sm,("t",x),2*R+2*L+7)):
            assert 2*h==pp+mm
            walks+=1
    physical_count+=1
    vertices+=len(A)

print("PASS calibrated exact Q(sqrt(2)) models",calibrations,"anti SPD blocks",8)
print("PASS physical cubic bipartite graphs, vertices, exact marked moments",
      physical_count,vertices,walks)
