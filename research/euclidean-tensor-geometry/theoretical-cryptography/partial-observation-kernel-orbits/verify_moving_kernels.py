"""Exact residual witnesses for partial zero and a periodic block/noise model."""
from itertools import product

def run(A,w,z=(0,0)):
    for d in w:
        z=tuple(sum(a*b for a,b in zip(row,z))+v for row,v in zip(A,d))
    return z
def base(x,k):
    if x==0:return [0]
    y=[]
    while x:x,r=divmod(x,k);y.append(r)
    return y[::-1]
def padded(a,b):
    n=max(len(a),len(b))
    return list(zip([0]*(n-len(a))+a,[0]*(n-len(b))+b))
T=((2,0),(0,3));zero=(0,0)
a=[]
for j in range(101):
    z=(3**j,-2**j)
    p=padded(base(z[0],2),[-v for v in base(-z[1],3)])
    assert run(T,p)==z
    assert len(p)<=2*j+3
    a.append(z)
tests=0
for i,z in enumerate(a):
    for j in range(len(a)):
        assert (sum(run(T,[zero]*j,z))==0)==(i==j)
        tests+=1
J=((2,1),(0,2))
b=[]
for j in range(66):
    z=(-j,2);x,y=z;p=[]
    while max(abs(x),abs(y))>4:
        ny,dy=divmod(y,2)
        nx,dx=divmod(x-ny,2)
        assert max(abs(nx),abs(ny))<max(abs(x),abs(y))
        p.append((dx,dy));x,y=nx,ny
    assert run(J,[(x,y)]+p[::-1])==z
    b.append(z)
jtests=0
for i,z in enumerate(b):
    for j in range(len(b)):
        assert (run(J,[zero]*j,z)[0]==0)==(i==j)
        jtests+=1

D=[(0,0,0,0),(1,0,1,0),(0,1,0,1),(-1,0,1,1),(1,-1,0,-1),(0,0,1,0)]
s=good=0
for n in range(7):
    for w in product(D,repeat=n):
        u=v=a=b=0
        for x,y,c,d in w:
            u,v,a,b=2*u+x,-2*v+y,b+c,d
        q=w[0][0]+w[0][1] if n%2 else 0
        for i in range(n%2,n,2):
            x,y,_,_=w[i];x2,y2,_,_=w[i+1]
            q=4*q+2*x-2*y+x2+y2
        tail=w[-1][2] if n else 0
        if n>=2:tail+=w[-2][3]
        assert q==u+v and tail==a
        s+=1;good+=q+tail==0
print("fixed expanding-digit residual panels:",tests,"; exact Jordan residual panels:",jtests)
print("period-two quotient plus finite-output-tail words:",s,"; exact accepted:",good)

# A genuinely finite-place obstruction with one real contracting coordinate.
from fractions import Fraction as Q
from math import floor
F=((Q(1,2),Q(0)),(Q(0),Q(3,2)))
pairs=[]
psteps=0
for j in range(73):
    m=(3**j).bit_length()
    z=(Q(3**j,2**m),Q(-1,2**m));x,y=z
    back=[]
    while x.denominator>1 or y.denominator>1:
        dx=floor(x+Q(1,2))
        ry=y.numerator*pow(y.denominator,-1,3)%3
        dy=ry+3*floor((y-ry)/3+Q(1,2))
        x2=2*(x-dx);y2=Q(2,3)*(y-dy)
        assert abs(x2)<=1 and abs(y2)<=1 and max(abs(dx),abs(dy))<=3
        assert max(x2.denominator,y2.denominator)==max(x.denominator,y.denominator)//2
        x,y=x2,y2
        back.append((dx,dy));psteps+=1
    assert run(F,[(x,y)]+back[::-1])==z and len(back)==m
    pairs.append(z)
ptests=0
for i,z in enumerate(pairs):
    for j in range(len(pairs)):
        v=(Q(1,2)**j*z[0],Q(3,2)**j*z[1])
        assert (sum(v)==0)==(i==j)
        ptests+=1

# The global kernel still moves in this regular case. Exact arithmetic
# nevertheless puts every productive prefix in {-1,0,1}^2.
G=((Q(2),Q(0)),(Q(0),Q(1,2)))
digits=list(product(range(-1,2),repeat=2))
small={tuple(map(Q,z)) for z in digits}
rc=accepted=0
for n in range(6):
    for word in product(digits,repeat=n):
        x=y=Q(0);keep=True
        for dx,dy in word:
            x,y=2*x+dx,y/2+dy
            keep=keep and (x,y) in small
        raw=x+y==0
        assert raw==(keep and x+y==0)
        rc+=1;accepted+=raw
print("finite-place-only exact residuals:",len(pairs),"; digit steps:",psteps,"; paired tests:",ptests)
print("regular moving-global-kernel word/box comparisons:",rc,"; exact accepted:",accepted)

# An observed Archimedean unit root: each suffix erases one quotient state,
# but the partial readout needs one extra zero for a vertical difference.
C=((0,-1),(1,0))
neutral=[]
for m in range(47):
    pref=([zero]*3+[(0,1)])*m
    erase=([zero]*3+[(0,-1)])*m
    z=run(C,pref)
    assert z==(0,m) and run(C,erase,z)==zero
    neutral.append((z,erase))
nt=0
for i,(z,_) in enumerate(neutral):
    for j,(_,erase) in enumerate(neutral):
        assert run(C,erase,z)[0]==0
        assert (run(C,erase+[zero],z)[0]==0)==(i==j)
        nt+=1

# A unit-modulus root that is not a root of unity: (3+4i)/5.
# Select bounded integral digits in one 5Z[i] coset on each inverse step.
def ginverse(z,s):
    out=[]
    x,y=z
    while x*x+y*y>1600:
        tx,ty=((15 if x>0 else -15),0) if abs(x)>=abs(y) else (0,(15 if y>0 else -15))
        dx=tx+(x-tx+2)%5-2
        dy=ty+(y-ty+2)%5-2
        a,b=(x-dx)//5,(y-dy)//5
        x2,y2=3*a+4*s*b,3*b-4*s*a
        assert x2*x2+y2*y2<x*x+y*y and max(abs(dx),abs(dy))<=17
        out.append((dx,dy));x,y=x2,y2
    return [(x,y)]+out[::-1]
def grun(s,word,z=zero):
    x,y=map(Q,z)
    for a,b in word:x,y=(3*x-4*s*y)/5+a,(4*s*x+3*y)/5+b
    return x,y
gcount=gsteps=0
for m in range(-80,81):
    z=(7*m,3*(m%11)-15)
    p=ginverse(z,1)
    q=ginverse(z,-1)
    erase=[(-Q(3*a-4*b,5),-Q(4*a+3*b,5)) for a,b in q[::-1]]
    assert grun(1,p)==z and grun(-1,q)==z and grun(1,erase,z)==zero
    gcount+=1;gsteps+=len(p)+len(q)
print("neutral partial residual comparisons:",nt,"; nontorsion neutral reach/erase points:",gcount,"; both direction steps:",gsteps)
