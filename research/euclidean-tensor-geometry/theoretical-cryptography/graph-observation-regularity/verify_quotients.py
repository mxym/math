"""Hyperbolic fixture arithmetic over Q(sqrt(5)), no floating-point tests."""
from itertools import product
from math import gcd

def sign(a,b):
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return (a>0)-(a<0)
    return ((a*a>5*b*b)-(a*a<5*b*b))*((a>0)-(a<0))
def absle(q,M):
    a,b=q
    return sign(a-10*M,b)<=0 and sign(a+10*M,b)>=0
def ascend(z):
    x,y=z
    return 2*x+y,x+y
def back(z):
    x,y=z
    return x-y,2*y-x
def unstable(z):
    x,y=z
    return ((5*x,x+2*y),(5*y,2*x-y))
def stable(z):
    x,y=z
    return ((5*x,-x-2*y),(5*y,y-2*x))
def infle(qs,M):return all(absle(q,M) for q in qs)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(c,x):return tuple(c*a for a in x)
def nearest(q):
    a,b=q
    n=2+(abs(a)+3*abs(b))//10
    lo,hi=-n,n
    while hi-lo>1:
        mid=(hi+lo)//2
        if sign(a-10*mid+5,b)>=0:lo=mid
        else:hi=mid
    assert sign(a-10*lo+5,b)>=0 and sign(a-10*lo-5,b)<0
    return lo
def roundU(z):return tuple(map(nearest,unstable(z)))

def strip_roll(x):
    assert infle(stable(x),1)
    z=x;chain=[]
    while not infle(unstable(z),1):
        chain.append(z);z=back(z)
    # At start choose zero; even if the backward list is empty the
    # final correction is bounded in ordinary coordinates.
    state=(0,0)
    n=0
    for y in chain[-1:0:-1]:
        q=roundU(y);a=sub(q,ascend(state))
        assert max(map(abs,a))<=4
        state=add(ascend(state),a);assert state==q;n+=1
    a=sub(x,ascend(state));assert max(map(abs,a))<=4
    state=add(ascend(state),a);assert state==x
    return n+1

strip=[x for x in product(range(-60,61),repeat=2) if infle(stable(x),1)]
x=(1,0)
for _ in range(140):
    if infle(stable(x),1):strip.extend((x,scale(-1,x)))
    x=ascend(x)
ns=sum(strip_roll(x) for x in strip)
print("fixed-box rounded strip targets/update steps:",len(strip),ns)

# Keep a block (the exact quotient by the other copy) if its unstable
# norm is at most 8.  Signed-coordinate labels choose old blocks,
# advance each by B, and add the appropriate input block.
labels=(((0,1),(1,1)),((1,1),(0,1)),((0,-1),(1,1)))
digit2=((0,0),(1,0),(-1,0),(0,1),(0,-1))
digits=tuple(product(digit2,digit2))
def cap(x):return x if infle(unstable(x),8) else None
def precise(x,P,a):
    return tuple(add(scale(s,ascend(x[i])),aa) for (i,s),aa in zip(P,a))
def capped(q,P,a):
    return tuple(None if q[i] is None else cap(add(scale(s,ascend(q[i])),aa))
                 for (i,s),aa in zip(P,a))
state={((0,0),(0,0))}
ncheck=nouts=nfinal=0
raw=[]
for _ in range(5):
    follow=set()
    for x in state:
        assert all(infle(stable(a),4) for a in x)
        q=tuple(map(cap,x));nouts+=q.count(None)
        for P in labels:
            for a in digits:
                if _>=3 and a[0]!=(0,0):continue
                xx=precise(x,P,a);qq=capped(q,P,a)
                assert tuple(map(cap,xx))==qq
                assert (xx[0][0]==0)==(qq[0] is not None and qq[0][0]==0)
                if xx[0][0]==0:nfinal+=1
                follow.add(xx);ncheck+=1
    state=follow
w=(1,0)
for _ in range(70):
    a,b=w;g=gcd(a,b);raw.append((a//g,b//g));w=ascend(w)
assert len(set(raw))==70
print("finite envelopes/cap transitions/outside/final hits/distinct full pulls:",
      2,ncheck,nouts,nfinal,len(set(raw)))

# The first-block readout is zero only along the matching shear suffix.
# All prefixes are legal: initialize second block by e_1, then use
# inverse copy-shear, advance by B, zero digits. Only zero digit suffixes.
x=(1,0);L=[]
for i in range(48):
    L.append((scale(-i,x),x))
    x=ascend(x)
shear=0
for i,(a,b) in enumerate(L):
    for j in range(len(L)):
        assert (a==(0,0))==(i==j)
        a,b=ascend(add(a,b)),ascend(b);shear+=1
print("exact nonregular all-pairs shear witnesses:",shear)

# Neutral 3x3 Jordan block. Use an exact Gramian to select bounded
# rational controls, then round intermediate states and keep endpoints.
from fractions import Fraction as F
J=((1,1,0),(0,1,1),(0,0,1))
Jinv=((1,-1,1),(0,1,-1),(0,0,1))
Id=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
def mat(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def tr(A):return tuple(zip(*A))
def mv(A,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def msum(A,B):return tuple(add(a,b) for a,b in zip(A,B))
def linsolve(G,v):
    A=[list(map(F,r+(x,))) for r,x in zip(G,v)]
    for j in range(3):
        i=next(k for k in range(j,3) if A[k][j])
        A[i],A[j]=A[j],A[i];p=A[j][j];A[j]=[x/p for x in A[j]]
        for i in range(3):
            if i!=j:A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
    return tuple(A[j][-1] for j in range(3))
def powers(B,N):
    P=Id;ans=[]
    for _ in range(N+1):
        ans.append(P);P=mat(P,B)
    return ans
P=powers(J,500);Pinv=powers(Jinv,500)
def grams(P,a,b):
    G=tuple(tuple(0 for _ in r) for r in Id)
    for C in P[a:b]:G=msum(G,mat(C,tr(C)))
    return G

def calc(x0,x1,erase):
    assert (x1==(0,0,0)) if erase else (x0==(0,0,0))
    for n in range(4,501,4):
        C=tuple(Pinv[1:n+1]) if erase else tuple(P[n-1::-1])
        G=grams(Pinv,1,n+1) if erase else grams(P,0,n)
        v=scale(-1,x0) if erase else x1
        y=linsolve(G,v)
        u=tuple(mv(tr(A),y) for A in C)
        if all(abs(z)<=1 for a in u for z in a):break
    else:raise AssertionError("fixture horizon")
    x=tuple(map(F,x0));r=x0;ds=[]
    for j,a in enumerate(u):
        x=add(mv(J,x),a)
        rr=x1 if j==n-1 else tuple(round(b) for b in x)
        digit=sub(rr,mv(J,r))
        assert max(map(abs,digit))<=3
        r=add(mv(J,r),digit);assert r==rr
        ds.append(digit)
    assert x==x1 and r==x1
    return ds

jtargets=[(0,0,i) for i in range(-30,31)]+[(i,-11,17) for i in range(-4,5)]
step1=step2=0;erasers=[]
for x in jtargets:
    d0=calc((0,0,0),x,False);d1=calc(x,(0,0,0),True)
    assert len(d0)%4==len(d1)%4==0
    step1+=len(d0);step2+=len(d1);erasers.append(d1)
ncomp=0
# Here the effective R is the invariant kernel of the last coordinate,
# so the entire R-family has just one member; N is still visible.
for i,d1 in enumerate(erasers[:61]):
    for j,x in enumerate(jtargets[:61]):
        y=x
        for a in d1:y=add(mv(J,y),a)
        assert (y[2]==0)==(i==j)
        assert y==mv(P[len(d1)],sub(x,jtargets[i]))
        ncomp+=1
# An invisible neutral factor can have unbounded powers without
# affecting the hyperbolic quotient or the readout.
for t in range(1,100):
    x=mv(P[t],(0,0,1))
    assert x==(t*(t-1)//2,t,1)
print("neutral Jordan forward/erase steps, pairs, invisible power controls:",
      len(jtargets),step1,step2,ncomp,99)
