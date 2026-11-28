"""Exact chattering, noncommuting reserve and integer repair fixtures."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng=Random(20261129)
labels=((1,0,1),(0,1,0),(1,0,-1),(0,1,2))
def mean(p):return tuple(sum(a*b for a,b in zip(p,c)) for c in zip(*labels))
def flow(v,L,h):
    a,b,u=L;x,y,z=v
    return (x+h*a*y+h*h*a*b*z/2+h**3*a*b*u/6,
            y+h*b*z+h*h*b*u/2,z+h*u)
def step(v,L,h):
    a,b,u=L;x,y,z=v
    return x+h*a*y,y+h*b*z,z+h*u
nstep=npan=0;maxerr=F(0)
for n in (16,24,33,64,97,128):
    h=F(1,n)
    for _ in range(12):
        target=actual=(F(0),)*3
        e=[F(0)]*len(labels)
        for k in range(n):
            w=[rng.randrange(1,13) for _ in labels]
            p=[F(z,sum(w)) for z in w]
            target=flow(target,mean(p),h)
            e=[a+b for a,b in zip(e,p)]
            j=max(range(len(labels)),key=e.__getitem__);e[j]-=1
            assert sum(e)==0 and all(-1<a<len(e)-1 for a in e)
            actual=step(actual,labels[j],h)
            maxerr=max(maxerr,n*max(abs(a-b) for a,b in zip(target,actual)))
            assert max(abs(a-b) for a,b in zip(target,actual))<10*h
            nstep+=1
        npan+=1
print("rational sum-up/Euler panels, steps, max scaled error ceiling:",npan,nstep,maxerr.__ceil__())

I=((1,0,0),(0,1,0),(0,0,1))
A=((1,1,0),(0,1,0),(0,0,1));Am=((1,-1,0),(0,1,0),(0,0,1))
B=((1,0,0),(0,1,1),(0,0,1));Bm=((1,0,0),(0,1,-1),(0,0,1))
def t(A):return tuple(zip(*A))
def mv(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det(A):
    return sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
def solve(G,x):
    W=[list(map(F,r+(a,))) for r,a in zip(G,x)]
    for j in range(3):
        k=next(k for k in range(j,3) if W[k][j])
        W[k],W[j]=W[j],W[k];p=W[j][j];W[j]=[a/p for a in W[j]]
        for k in range(3):
            if k!=j:W[k]=[a-W[k][j]*b for a,b in zip(W[k],W[j])]
    return tuple(w[-1] for w in W)
assert mm(A,B)!=mm(B,A)
for sign in (1,-1):
    AA,BB=(A,B) if sign==1 else (Am,Bm)
    e3=(0,0,1)
    # Collected backwards: e3, BB e3, BB AA BB e3.
    cols=[e3,mv(BB,e3),mv(mm(mm(BB,AA),BB),e3)]
    assert abs(det(t(cols)))==1

nr=ns=0
for neg in (False,True):
    aa,bb=(Am,Bm) if neg else (A,B)
    for k in (15,25,35):
        n=3*k;S=[bb]*k+[aa]*k+[bb]*k
        P=[];Q=I
        for T in reversed(S):
            P.append(Q);Q=mm(Q,T)
        P.reverse()
        H=[mm(A,t(A)) for A in P]
        G=tuple(tuple(sum(A[i][j] for A in H) for j in range(3)) for i in range(3))
        U=(max(1,n**3//6000),max(1,n**2//1000),max(1,n//50))
        for a in product((-1,0,1),repeat=3):
            x=tuple(b*c for b,c in zip(a,U));Z=solve(G,x)
            action=[mv(t(A),Z) for A in P]
            assert max(abs(a) for u in action for a in u)<=1
            exact=(0,0,0);r=exact
            for i,(T,u) in enumerate(zip(S,action)):
                exact=add(mv(T,exact),u)
                rr=x if i==n-1 else tuple(round(v) for v in exact)
                digit=sub(rr,mv(T,r))
                Ao=B if i<k or i>=2*k else A
                original=mv(Ao,tuple(-v for v in digit)) if neg else digit
                assert max(map(abs,original))<=6
                d0=tuple(-v for v in mv(T,original)) if neg else original
                assert d0==digit
                r=rr
            assert exact==x and r==x
            nr+=1;ns+=n
print("noncommuting forward/backward reserve endpoints and integer updates:",nr,ns)

# Macro edges, inverse grouping, and all nonzero remainder lengths.
D={(0,0),(1,0),(0,-1),(1,1)}
def pa(t):
    s=(-1)**abs(t);return ((s,s*t),(0,s))
def sp(A,C):return {mv(A,c) for c in C}
def plus(C,E):return {add(c,e) for c in C for e in E}
def summ(C,n,power):
    out={(0,0)}
    for j in range(n):out=plus(out,sp(power(j),C))
    return out
macro=summ(D,4,pa)
cases=total=0
for n in range(1,17):
    k,r=divmod(n,4)
    ap=summ(D,n,pa)
    bp=plus(summ(macro,k,lambda j:pa(4*j)),sp(pa(4*k),summ(D,r,pa)))
    aq=sp(((-1,0),(0,-1)),summ(D,n,lambda j:pa(-1-j)))
    bm=sp(((-1,0),(0,-1)),sp(pa(-4),macro))
    rem=sp(((-1,0),(0,-1)),summ(D,r,lambda j:pa(-1-j)))
    bq=plus(summ(bm,k,lambda j:pa(-4*j)),sp(pa(-4*k),rem))
    assert ap==bp and aq==bq
    cases+=2;total+=len(ap)+len(aq)
print("exact nonsymmetric alternating macro/remainder panels and states:",cases,total)
