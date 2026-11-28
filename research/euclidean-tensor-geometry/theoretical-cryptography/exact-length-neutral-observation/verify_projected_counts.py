"""Exact partial-zero signatures and two-dimensional leading-coefficient fixtures."""
from itertools import product
from fractions import Fraction as F

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mv(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
I=((1,0,0),(0,1,0),(0,0,1))
A=((1,1,0),(0,1,0),(0,0,1));B=((1,1,0),(0,1,1),(0,0,1))
A3=(A,B);D3=list(product((-1,0,1),repeat=3))

def degree(w):
    Q=I;D={0}
    for i in reversed(w):
        s={mv(Q,a)[0] for a in D3}
        D={a+b for a in D for b in s}
        Q=mm(Q,A3[i])
    return Q[0],D
def fixed(w):
    P=I;Z={(0,0,0)}
    for i in w:
        A=A3[i];P=mm(A,P)
        Z={add(mv(A,x),a) for x in Z for a in D3}
    return P,Z
def advances(P):
    return {add(mv(A,x),a) for x in P for A in A3 for a in D3}

modes={m:[degree(w) for w in product(range(2),repeat=m)] for m in (3,4,5)}
checked=alive=diff=0
P={(0,0,0)}
for n in range(1,5):
    P=advances(P)
    for m in modes:
        Q,Z=fixed((1,)*(m-2));small={};collapsed={}
        for x in P:
            q=(x[0]+m*x[1],x[2])
            shifted=[-sum(a*b for a,b in zip(r,x)) for r,_ in modes[m]]
            sig=tuple(z if z in s else None for z,(_,s) in zip(shifted,modes[m]))
            if q in collapsed:assert collapsed[q]==sig
            collapsed[q]=sig;checked+=1
            if tuple(-a for a in mv(Q,x)) in Z:small[q]=sig;alive+=1
        assert len(set(small.values()))==len(small)
        diff+=len(small)
print("exact partial signatures / erasure-tested carries / separations:",checked,alive,diff)

def ranges(n,R,alt=False):
    if alt:
        ly=[-R if i%2==0 else -R-2 for i in range(n)]
        yw=2*R+2
        xl=-sum(R+(i%2) for i in range(n))
        xu=xl+n*(2*R+1)
    else:
        ly=[-R]*n;yw=2*R
        xl=-n*R;xu=n*R
    baseY=sum(ly);baseM=sum(i*v for i,v in enumerate(ly))
    for s in range(n*yw+1):
        q,e=divmod(s,yw)
        low=yw*q*(q-1)//2+e*q
        high=(n-1)*s-low
        yield baseY+s,xl+baseM+low,xu+baseM+high
def merge(items):
    out=[]
    for a,b in sorted(items):
        if out and a<=out[-1][1]+1:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else:out.append((a,b))
    return out
def pref_interval(n,m,R,alt):
    S=[(a+m*y,b+m*y) for y,a,b in ranges(n,R,alt)]
    return merge([(-b,-a) for a,b in S] if alt and m%2 else S)
def suffix_interval(m,R,alt):return merge([(-b,-a) for _,a,b in ranges(m,R,alt)])
def count(a,b):
    i=j=s=0
    while i<len(a) and j<len(b):
        x,y=a[i];z,w=b[j]
        s+=max(0,min(y,w)-max(x,z)+1)
        if y<w:i+=1
        else:j+=1
    return s
def size(S):return sum(b-a+1 for a,b in S)
def brut(n,R,alt):
    D=list(product(range(-R,R+1+int(alt)),range(-R,R+1+2*int(alt))))
    s=-1 if alt else 1;P={(0,0)}
    for _ in range(n):
        P={(s*(x+y)+a,s*y+b) for x,y in P for a,b in D}
    return P
def vals(P,m,alt):return {((-1)**m if alt else 1)*(x+m*y) for x,y in P}
replays=paired=0
for R in (1,2):
 for alt in (False,True):
    P=[brut(n,R,alt) for n in range(1,5)]
    for n,V in enumerate(P,1):
        assert V=={(x,y) for y,a,b in ranges(n,R,alt) for x in range(a,b+1)}
        replays+=len(V)
        for m,W in enumerate(P,1):
            got=count(pref_interval(n,m,R,alt),suffix_interval(m,R,alt))
            assert got==len(vals(V,m,alt)&{-x for x,_ in W})
            paired+=1
print("linear projected integer slice states / split pairs:",replays,paired)
ratios=0
for n in (300,601,902):
    for a,b in ((1,2),(1,1),(2,1),(3,1),(4,1)):
        for alt in (False,True):
            for dm in (0,1):
                m=(n*a)//b+dm;k=n//2 if alt else n;j=m//2 if alt else m
                tau=F(j,k);R=3
                c=(4*(R+1) if alt else R)*min(1+2*tau,tau*tau)
                v=F(count(pref_interval(n,m,R,alt),suffix_interval(m,R,alt)),k*k)
                assert abs(v-c)<F(120,k)
                ratios+=1
print("uniform leading coefficient checks, incl. nonsymmetric sign and remainder:",ratios)
