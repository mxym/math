#!/usr/bin/env python3
"""Exact small shared-map distances and numerical tilted-tail checks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, lgamma, log, pi, sqrt
from random import Random

rng=Random(0xBC0FFE)
ML=range(4)

def mul_split(r,x):
    return r & x

def mul_mat2(r,x):
    a,b,c,d=(r>>j&1 for j in range(4))
    u,v=x&1,x>>1&1
    return (a*u^b*v)|((c*u^d*v)<<1)

def add(X):
    z=0
    for x in X: z^=x
    return z

def apply(rows,x,mul):
    return tuple(add(mul(a,b) for a,b in zip(r,x)) for r in rows)

def span_mask(v, R, mul):
    s={0}
    for x in v:
        s={z^mul(r,x) for z in s for r in range(R)}
    return len(s)

def grouped(p,pr):
    out=defaultdict(F)
    for x,v in p.items():
        out[tuple(pr[a] for a in x)]+=v
    return dict(out)

def outlaw(rows,p,mul):
    out=defaultdict(F)
    for x,v in p.items():
        out[apply(rows,x,mul)]+=v
    return dict(out)

def joint_TV(Q,P,B):
    # Under Q accumulate the exact distribution of the product likelihood.
    h=defaultdict(F)
    for y,q in Q.items():
        h[P.get(y,F(0))/q]+=q
    g={F(1):F(1)}
    for _ in range(B):
        z=defaultdict(F)
        for r,a in g.items():
            for s,b in h.items():
                z[r*s]+=a*b
        g=z
    return sum(w*abs(t-1) for t,w in g.items())/2

case_counts=[]
for R,mul,ideals,m,n,reps,B in (
    (4,mul_split,((0,),(0,1),(0,2)),1,1,6,4),
    (4,mul_split,((0,),(0,1),(0,2)),2,1,5,3),
    (4,mul_split,((0,),(0,1),(0,2)),2,2,3,2),
    (16,mul_mat2,((0,),),2,1,4,3)):
    mats=[tuple(v[j*m:(j+1)*m] for j in range(n))
          for v in product(range(R),repeat=m*n)]
    zero=(0,)*n
    outputs=list(product(ML,repeat=n))
    allx=list(product(ML,repeat=m))
    eps=[]
    for x in allx:
        z=sum(apply(A,x,mul)==zero for A in mats)
        assert F(z,len(mats))==F(1,span_mask(x,R,mul)**n)
        eps.append(z)

    pp=[{x:F(1,len(allx)) for x in allx} for _ in range(3)]
    maps_checked=0
    for _ in range(reps):
        for y in range(3):
            w=[rng.randrange(9) for _ in allx]
            w[0]+=1
            pp[y]={x:F(v,sum(w)) for x,v in zip(allx,w) if v}
        qy=(F(1,2), F(1,3), F(1,6))
        baseline={(y,z):qy[y]/len(outputs) for y in range(3) for z in outputs}
        bs,cs=F(0),F(0)
        valid=[set(p) for p in pp]
        for J in ideals:
            pr={x:min(x^t for t in J) for x in ML}
            card=(len(ML)//len(J))**n
            for y,p in enumerate(pp):
                q=grouped(p,pr)
                H={x for x,w in q.items() if w*card>=1}
                bs+=qy[y]*len(H)/card
                cs+=qy[y]*card*sum(w*w for x,w in q.items() if x not in H)
                valid[y]={x for x in valid[y] if tuple(pr[j] for j in x) not in H}
        light=[{x:p[x] for x in valid[y]} for y,p in enumerate(pp)]
        py=[1-sum(z.values()) for z in light]
        p=sum(w*v for w,v in zip(qy,py))
        a=1-(1-p)**B
        C=F(0)
        for mat in mats:
            first={}
            chi=F(0)
            for y,p0 in enumerate(pp):
                P=outlaw(mat,p0,mul)
                V=outlaw(mat,light[y],mul)
                chi+=qy[y]*(len(outputs)*sum(t*t for t in V.values())-(1-py[y])**2)
                for z,w in P.items():
                    first[(y,z)]=qy[y]*w
            C+=chi
            D=joint_TV(baseline,first,B)
            assert D>=a-B*bs
            assert max(F(0),D-a)**2<=B*chi
            maps_checked+=1
        assert C/len(mats)<=cs
    case_counts.append((len(eps),maps_checked))

# Exact normalized-score tie fixtures over the split regular module.
p=F(3,11)
score={0:-log(1-float(p))/log(2),1:-log(float(p))/log(2)}
tied=[(a,b,(a+b)/2) for a,b in product(score.values(),repeat=2)]
assert any(abs(a-b)>1e-6 for a,b,c in tied)
assert all(min(a,b)<=c<=max(a,b) for a,b,c in tied)

weights=[F(-1),F(3),F(-3),F(1)]
assert [sum(w*F(j,3)**k for j,w in enumerate(weights)) for k in range(4)]==[0,0,0,F(2,9)]

def binom_column(m,p):
    cp=lgamma(m+1)
    up,down=log(p),log(1-p)
    return [cp-lgamma(k+1)-lgamma(m-k+1)+k*up+(m-k)*down for k in range(m+1)]

def logsum(a):
    v=max(a)
    return v+log(sum(exp(x-v) for x in a))

def psi(t,p):
    return log(1-p+p*exp(t))

def approx(m,x,p):
    p0=x/m
    th=log(p/(1-p))-log(p0/(1-p0))
    I=-th*p0-psi(-th,p)
    return -m*I-log(th*sqrt(2*pi*m*p0*(1-p0))),th

n_tail=0
for p in (.33,.47):
    ell=log(2)
    for m in (200,2000,20000,75000):
        th=1.6*m**(-.25)
        pt=p*exp(-th)/(1-p+p*exp(-th))
        x=int(m*pt)
        ap,theta=approx(m,x,p)
        L=binom_column(m,p)
        P=logsum(L[:x+1])
        BB=logsum([L[j]+ell*(j-x) for j in range(x+1)])
        CC=logsum([L[j]-ell*(j-x) for j in range(x+1,m+1)])
        assert abs(P-ap)<.38
        assert exp(BB-P)<3*theta and exp(CC-P)<3*theta
        n_tail+=1

# A saddlepoint displacement with log B above the elementary normal range.
cal_count=0
for m in (8000,32000,128000):
    p=.37
    b=m**.42
    lo=m*p-3*sqrt(m*b)
    hi=m*p-.1*sqrt(m*b)
    for _ in range(80):
        mid=(lo+hi)/2
        if approx(m,mid,p)[0]+b>0:
            hi=mid
        else:
            lo=mid
    v=(lo+hi)/2
    theta=(m*p-v)/(m*p*(1-p))
    L=binom_column(m,p)
    for z in (-2.,0.,1.,2.):
        n=round(v-z/theta)
        assert abs(b+logsum(L[:n+1])+z)<.63
        cal_count+=1

print("PASS differential rows / seed-block distances:",case_counts,
      "weighted tilt checks:",n_tail,"calibration:",cal_count)
