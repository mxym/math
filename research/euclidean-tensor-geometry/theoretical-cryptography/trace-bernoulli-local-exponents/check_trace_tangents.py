# Exact tangent rank with a separate trace representation and root controls.
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
import random

p=65521
A="abc"
def sig(w,dep):
    return (tuple(w.count(a) for a in A),tuple("".join(c for c in w if c in z) for z in dep))
def mul(u,v):
    return (tuple(a+b for a,b in zip(u[0],v[0])),tuple(a+b for a,b in zip(u[1],v[1])))
def powt(u,j):
    return tuple(j*a for a in u[0]),tuple(j*a for a in u[1])
def mult(X,Y):
    Z=defaultdict(int)
    for u,x in X.items():
        for v,y in Y.items():
            Z[mul(u,v)]=(Z[mul(u,v)]+x*y)%p
    return {u:y for u,y in Z.items() if y}
def rank(columns):
    piv={}
    for X in columns:
        R={k:v%p for k,v in X.items() if v%p}
        while R:
            k=min(R)
            if k not in piv:
                z=pow(R[k],-1,p)
                piv[k]={i:v*z%p for i,v in R.items()}
                break
            z=R[k]
            for i,v in piv[k].items():
                a=(R.get(i,0)-z*v)%p
                if a:
                    R[i]=a
                else:
                    R.pop(i,None)
    return len(piv)
def classes(W,Q):
    g={}
    out=[]
    for i,(w,q) in enumerate(zip(W,Q)):
        a=(w,q)
        if a not in g or any(mul(w,v)!=mul(v,w) for v in W[g[a][-1]+1:i]):
            g[a]=[]
            out.append((a,g[a]))
        g[a].append(i)
    return [(w,q,len(u)) for (w,q),u in out]
def getview(V,mode):
    out=defaultdict(int)
    for (a,w),b in V.items():
        x=b*pow(2,a[0],p)*pow(3,a[1],p)*pow(5,a[2],p)
        key=sum(a) if mode==-4 else (a[-mode-1] if mode<0 else w[mode])
        out[key]=(out[key]+x)%p
    return dict(out)
def algebra(W,Q,dep):
    W=[sig(w,dep) for w in W]
    e=sig("",dep)
    B=classes(W,Q)
    F=[{powt(w,j):comb(m,j)*pow(q,j,p)%p for j in range(m+1)} for w,q,m in B]
    L=[{e:1}]
    for h in F:
        L.append(mult(L[-1],h))
    K=[{e:1}]
    for h in reversed(F):
        K.append(mult(h,K[-1]))
    K=K[::-1]
    D=[]
    for i,(w,q,m) in enumerate(B):
        for j in range(1,m+1):
            D.append(mult(mult(L[i],{powt(w,j):1}),K[i+1]))
    assert rank(D)==len(W)
    V=[{} for d in D]
    for mode in range(-4,len(dep)):
        f=getview(L[-1],mode)
        zero=0 if mode<0 else ""
        z=f[zero]
        assert z
        for i,d in enumerate(D):
            a=getview(d,mode)
            b=a.get(zero,0)
            for k in f.keys()|a.keys():
                num=(z*a.get(k,0)-b*f.get(k,0))%p
                if num:
                    V[i][(mode,k)]=num
    assert rank(V)==len(W)
    return len(B),len(W),len(L[-1])

R=random.Random(46235093)
S=[0,0,0]
for _ in range(320):
    dep=tuple(u for u in ("ab","ac","bc") if R.getrandbits(1))
    core=["".join(R.choice(A) for j in range(R.randint(1,4))) for i in range(4)]
    W=[R.choice(core) for _ in range(R.randint(2,9))]
    O=[R.choice((1,1,7,11)) for _ in W]
    for i,x in enumerate(algebra(W,O,dep)):
        S[i]+=x
def scalar_mult(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            z[i+j]+=u*v
    return z
def ev(a,x):
    y=0
    for u in reversed(a):
        y=y*x+u
    return y
scale_checks=0
for m in range(1,8):
    f=[1]
    for j in range(m):
        f=scalar_mult(f,[-2*j,1])
    v=[(Q(2*j)-Q(1,4),Q(2*j)+Q(1,4)) for j in range(m)]
    eps=min(abs(ev(f,x)) for pair in v for x in pair)/3
    g=f[:]
    g[0]+=eps
    for u,w in v:
        assert ev(f,u)*ev(f,w)<0 and ev(g,u)*ev(g,w)<0
    for i in range(1,5):
        t=Q(1,10**i)
        old=[0]*(m+1)
        new=old[:]
        for j in range(m+1):
            for k in range(j+1):
                a=comb(j,k)*(-Q(2))**(j-k)*t**(m-j)
                old[k]+=a*f[j]
                new[k]+=a*g[j]
        assert [b-a for a,b in zip(old,new)]==[eps*t**m]+[0]*m
        scale_checks+=1
print("tangent trace lists / blocks / independent columns / output rows:",320,*S)
print("real simple root-pair families / exact scaling identities:",7,scale_checks)
print("PASS grouped derivative and root perturbation controls")
