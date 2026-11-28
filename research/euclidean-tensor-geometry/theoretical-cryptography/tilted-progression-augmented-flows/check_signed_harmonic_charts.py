from fractions import Fraction as F
from collections import Counter,defaultdict
from math import comb
from random import Random

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

def powc(z,k):
    a=(1,0)
    for _ in range(k):
        a=mul(a,z)
    return a

def ip(xs,ys):
    out=[F(0)]*len(xs)
    for i,x in enumerate(xs):
        p=[F(1)]
        for j,v in enumerate(xs):
            if i==j:
                continue
            q=[F(0)]*(len(p)+1)
            for b,e in enumerate(p):
                q[b]-=v*e/(x-v); q[b+1]+=e/(x-v)
            p=q
        for j,k in enumerate(p):
            out[j]+=k*ys[i]
    return out

def state(edges,rng):
    out=defaultdict(list)
    for s,r,m in edges:
        z=s+F(rng.randint(-10,10),10009); t=r+F(rng.randint(-10,10),10007)
        out[s,r].append((-1,t/z,1/z))
        out[m*s,m*r].append((1,t/z,1/(m*z)))
    return out

def moments(state,i,a,b):
    return sum(sign*R**a*I**b for sign,R,I in state[i])

rng=Random(7752)
panels=values=cancels=shared=0
for v in range(24):
    s=F(v+1,3); r=F(v%3-1,2)
    # Distinct coarse-to-fine radix chains with same observed product,
    # and added longer or fractional-ratio terms common to both.
    E=[(s,r,2),(2*s,2*r,3)]
    F0=[(s,r,3),(3*s,3*r,2)]
    extra=[(F(7,3)*s,F(7,3)*r,3),(F(4)*s,F(4)*r,3)]
    if v%2:
        extra+=[(2*s,2*r+1,2)]  # same step, different reference real part
    E+=extra
    F0+=extra
    A=state(E,rng); B=state(F0,rng)
    keys=sorted(set(A)|set(B),reverse=True)
    Q=1
    for x,y in keys:
        assert moments(A,(x,y),0,0)==moments(B,(x,y),0,0)
        cancels+=not moments(A,(x,y),0,0)
        for z,w in keys:
            Q*=(z/x).denominator
    H=6
    labels=[1+j*Q for j in range(H+1)]
    mixed={}
    for x,y in keys:
        sharing=[((z,w),z/x) for z,w in keys if w/z==y/x and (z/x).denominator==1]
        shared+=len(sharing)-1
        for h in range(H+1):
            out=[[],[]]
            for ell in labels:
                c=[F(0),F(0)]
                for u,v in keys:
                    ratio=ell*u/x
                    if ratio.denominator!=1 or v/u!=y/x:
                        continue
                    for sign,state0 in ((1,A),(-1,B)):
                        for f,R,I in state0[u,v]:
                            z=powc((R,I*ratio),h)
                            for j in (0,1):
                                c[j]+=sign*f*z[j]
                for j in (0,1):
                    out[j].append(c[j])
            coeff=[ip(labels,v) for v in out]
            assert all(x==0 for row in coeff for x in row[h+1:])
            for b in range(h+1):
                assert coeff[1-b%2][b]==0
                M=coeff[b%2][b]/((-1)**(b//2)*comb(h,b))
                for uv,q in sharing:
                    if uv!=(x,y):
                        M-=q**b*mixed[uv,h-b,b]
                assert M==moments(A,(x,y),h-b,b)-moments(B,(x,y),h-b,b)
                mixed[(x,y),h-b,b]=M
                values+=1
    panels+=1
print("signed paired charts / isolated mixed moment differences / canceling groups / shared harmonics:",panels,values,cancels,shared)
