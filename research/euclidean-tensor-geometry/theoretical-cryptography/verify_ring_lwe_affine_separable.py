#!/usr/bin/env python3
"""Synthetic exact chord/bin checks; no external integer-programming library."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

import mpmath as mp

rng=Random(289104)


def convexification():
    seen=0
    for k in range(160):
        U=10+rng.randrange(15)
        eta=F(1,100)
        h=F(1,1 << ((1600*U*U).bit_length()))
        f={}
        f[-U+1]=F(rng.randrange(-100,100),79)
        slope=F((-1)**k*2**71,13)
        for j in range(-U+2,U):
            slope+=F(rng.choice((0,0,0,1,3)),43)
            f[j]=f[j-1]+slope
        g={}
        for j,x in f.items():
            noise=F(rng.randrange(-4,5),16)*h
            g[j]=round((x+eta*j*j/(U*U)+noise)/h)*h
            assert abs(g[j]-x)<=2*eta
        for j in range(-U+2,U-1):
            assert g[j-1]+g[j+1]>=2*g[j]
            seen+=1
    return seen


def interp(v,x):
    j=x.numerator//x.denominator
    return v[j] if x==j else (j+1-x)*v[j]+(x-j)*v[j+1]


def endpoints(lo,hi,pred):
    l,r=lo-1,hi+1
    while r-l>1:
        m=(l+r)//2
        if pred(m):r=m
        else:l=m
    return r


def phase_boxes():
    seen=counts=parities=0
    for z in range(90):
        d=2+z%2
        r=1+z%d
        upper=5+z%3
        mid=[rng.randrange(-2,3) for i in range(d)]
        if r==d:
            B=[[rng.randrange(-1,2) if j<i else ((i+2) if j==i else 0)
                for j in range(r)] for i in range(d)]
            lin=[rng.randrange(-4,5) for i in range(d)]
        else:
            B=[[1]+[int(i==j) for j in range(1,r)] for i in range(d)]
            lin=[2**77]+[0]*(d-2)+[-2**77]
        w=[]
        for i in range(d):
            a={-upper:F(0)}
            v=F(lin[i])-rng.randrange(3)
            for j in range(-upper+1,upper+1):
                v+=F(rng.choice((0,0,0,1,5)),13)
                a[j]=a[j-1]+v
            w.append(a)
        oracle={}
        for k in product(range(-2*upper-5,2*upper+6),repeat=r):
            x=tuple(a+sum(b*c for b,c in zip(e,k)) for a,e in zip(mid,B))
            if max(map(abs,x))<=upper:
                assert x not in oracle
                oracle[x]=(k,sum(wi[j] for wi,j in zip(w,x)))
        assert oracle and len(oracle)<(2*upper+1)**d+1
        m=min(g for _,g in oracle.values())
        L=F(4)
        delta=F(1,23)
        classes=defaultdict(list)
        for x,(k,g) in oracle.items():
            classes[tuple(i%2 for i in k)].append((x,g))
        for cp,X in classes.items():
            assert all(tuple(v%2 for v in oracle[x][0])==cp for x,g in X)
            good=[x for x,g in X if g<=m+L]
            if not good:continue
            parities+=1
            coords=list(zip(*good))
            A=[min(c) for c in coords]
            Z=[max(c) for c in coords]
            C=[]; R=[]; interval=[]
            for i,(a,b) in enumerate(zip(A,Z)):
                fa=next(p for p in good if p[i]==a)
                fb=next(p for p in good if p[i]==b)
                half=tuple((v+t)//2 for v,t in zip(fa,fb))
                assert all((v+t)%2==0 for v,t in zip(fa,fb)) and half in oracle
                deficit=[(wi[v]+wi[t])/2-wi[h] for wi,v,t,h in zip(w,fa,fb,half)]
                assert all(v>=0 for v in deficit) and sum(deficit)<=L
                def ch(x,wi=w[i],a=a,b=b):
                    return wi[a] if a==b else wi[a]+F(x-a,b-a)*(wi[b]-wi[a])
                G={j:ch(j)-w[i][j] for j in range(a,b+1)}
                for j in range(2*a,2*b+1):
                    x=F(j,2)
                    assert 0<=ch(x)-interp(w[i],x)<=2*L
                    seen+=1
                mode=endpoints(a,b-1,lambda j:G[j+1]-G[j]<=0)
                I={}
                for lo,hi,sm in ((a,mode,1),(mode+1,b,-1)):
                    if lo>hi:continue
                    val=lambda j:G[j if sm==1 else hi+lo-j]
                    for j in range(1+int(2*L/delta)):
                        lb=endpoints(lo,hi,lambda k:val(k)>=j*delta)
                        ub=endpoints(lo,hi,lambda k:val(k)>=(j+1)*delta)
                        for t in range(lb,ub):
                            u=t if sm==1 else hi+lo-t
                            assert u not in I
                            I[u]=j
                assert I=={x:int(y//delta) for x,y in G.items()}
                C.append(ch);R.append(G);interval.append(I)
            exact=Counter()
            binned=Counter()
            for x,g in X:
                if not all(a<=t<=b for t,a,b in zip(x,A,Z)):
                    assert g>m+L
                    continue
                h=sum(c(j) for c,j in zip(C,x))-m
                if h>(1+2*d)*L:
                    assert g>m+L
                    continue
                assert h>=0
                rs=tuple(I[xi] for I,xi in zip(interval,x))
                bin=(int(h//delta),)+rs
                assert abs((bin[0]-sum(bin[1:]))*delta-(g-m))<=(d+1)*delta
                exact[bin]+=1
                if g<=m+L: assert tuple(gx[xj]//delta for gx,xj in zip(R,x))==rs
                counts+=1
            # Reverse loop, build explicit affine-bin counts within coordinate products.
            for nb in exact:
                c,rest=nb[0],nb[1:]
                for x,g in X:
                    if not all(a<=t<=b and I[t]==k for t,a,b,I,k in zip(x,A,Z,interval,rest)):
                        continue
                    h=sum(ch(t) for ch,t in zip(C,x))-m
                    if c*delta<=h<(c+1)*delta and h<=(1+2*d)*L:
                        binned[nb]+=1
            assert exact==binned
    return seen,counts,parities


def convolve(A,B,q,r):
    assert all(len(t)==r for t in A) and all(len(t)==r for t in B)
    C=defaultdict(mp.mpf)
    for a,pa in A.items():
        for b,pb in B.items():
            C[tuple((x+y)%q for x,y in zip(a,b))]+=pa*pb
    return dict(C)


def gaussian_grouping():
    seen=0
    for q in (2,4,5,7,8):
        for i in range(5):
            vs=[(1,0),(1,1),(2%q,1)]
            rs=[0,2,2,1,0,1,2,0] if i%2 else [0,0,1,1,2,2,0]
            ds=[(-1)**(i*(j+2)+j//3) for j in range(len(rs))]
            A={(0,0):mp.mpf(1)}
            groups=[{(0,):mp.mpf(1)} for v in vs]
            for j,(h,z) in enumerate(zip(rs,ds)):
                s=mp.mpf(2+j+i%3)/3
                c=mp.mpf((j+2*i)%7)/7
                p=[mp.exp(-(k-c)**2/s) for k in range(-30,31)]
                den=sum(p)
                B=defaultdict(mp.mpf);G=defaultdict(mp.mpf)
                for k,v in zip(range(-30,31),p):
                    B[tuple(z*k*u%q for u in vs[h])]+=v/den
                    G[(z*k%q,)]+=v/den
                A=convolve(A,B,q,2)
                groups[h]=convolve(groups[h],G,q,1)
            D=defaultdict(mp.mpf)
            for xx in product(*(g.items() for g in groups)):
                ii,pp=zip(*xx)
                s=tuple(sum(a*b[0] for a,b in zip(col,ii))%q for col in zip(*vs))
                D[s]+=mp.fprod(pp)
            assert set(A)==set(D)
            for s in A:
                assert abs(mp.log(A[s]/D[s]))<mp.mpf("1e-41")
                seen+=1
    return seen


if __name__=="__main__":
    mp.mp.dps=48
    print("PASS convex seconds / midpoint/bin/parities / overlapping forward =",
          convexification(),phase_boxes(),gaussian_grouping())
