#!/usr/bin/env python3
"""Exact small checks of two-sided copy-syndrome sketches and paired bins."""
from fractions import Fraction as F
from itertools import product


def dot(x,y):
    return (x&y).bit_count()%2


def sign(x):
    return 1-2*(x%2)


def H(v,j):
    w=v[:]
    for i,a in enumerate(v):
        k=i^(1<<j)
        if i<k:
            w[i],w[k]=a+v[k],a-v[k]
    return w


def walsh(v):
    w=v[:]
    q=1
    while q<len(w):
        for i in range(0,len(w),2*q):
            for j in range(i,i+q):
                x,y=w[j],w[j+q]
                w[j],w[j+q]=x+y,x-y
        q*=2
    return w


def expose(ports,s):
    return sum(((s>>j)&1)<<p for j,p in enumerate(ports))


def execute(n,word,mask,expand=False):
    out=[1]+[0]*((1<<n)-1)
    k=0
    for kind,p in word:
        if kind=="H":
            out=H(out,p)
        else:
            a=(mask>>k)&((1<<len(p))-1)
            k+=len(p)
            s=expose(p,a)
            if expand:
                out=[v*sign(dot(x,s)) for x,v in enumerate(out)]
            else:
                full=sum(1<<j for j in p)
                out=[-v if ((x^s)&full)==full else v for x,v in enumerate(out)]
    return out


def beta(r,t):
    return F(t==0)-F(sign(t.bit_count()),1<<(r-1))


def jac(r,d,l):
    if not l:
        return F(d==0)
    return F(d==0)-F(sign(d.bit_count())*(1+sign(dot(d,l))),1<<(r-1))


def getmask(x,p):
    return sum(((x>>a)&1)<<j for j,a in enumerate(p))


def causal(word,target,d,m):
    x,z=0,1<<target
    value=F(1)
    k=m
    for op,p in reversed(word):
        if op=="H":
            a,b=(x>>p)&1,(z>>p)&1
            value*=sign(a*b)
            x^=(a^b)<<p
            z^=(a^b)<<p
        else:
            r=len(p)
            k-=r
            part=(d>>k)&((1<<r)-1)
            value*=jac(r,part,getmask(x,p))
            z^=expose(p,part)
    assert k==0
    return value if not x else F(0)


def physical():
    leaf=[("H",0),("H",1),("H",2),("D",(0,1,2)),("H",2),("H",0)]
    word=leaf+[("H",3),("D",(2,3)),("H",3),
               ("H",4),("D",(3,4)),("H",4)]
    widths=[len(p) for op,p in word if op=="D"]
    m=sum(widths)
    num=1<<m
    scale=1<<sum(op=="H" for op,p in word)
    decom=lambda u: [(u>>sum(widths[:j]))&((1<<r)-1) for j,r in enumerate(widths)]
    state=[execute(5,word,s) for s in range(num)]
    zed=[sign((x>>4)&1) for x in range(32)]
    def off(v,w):
        return sum(x*y*z for x,y,z in zip(v,w,zed))
    raw=[off(state[s],state[t]) for t,s in product(range(num),repeat=2)]
    co=walsh(raw)
    assert all(x%(scale*64)==0 for x in co)
    di=walsh([off(v,v) for v in state])
    assert all(di[d]*num==sum(co[u|((u^d)<<m)] for u in range(num))
               for d in range(num))
    assert sum(co[u|(u<<m)] for u in range(num))==0

    # Factorwise coefficient product plus independent direct Clifford overlap.
    Ks=[execute(5,word,s,expand=True) for s in range(num)]
    wt=[]
    for u in range(num):
        y=F(1)
        for r,a in zip(widths,decom(u)):
            y*=beta(r,a)
        wt.append(y)
    for u,v in product(range(num),repeat=2):
        assert F(co[u|(v<<m)],scale*num*num)==wt[u]*wt[v]*F(off(Ks[u],Ks[v]),scale)
    for d,b in enumerate(di):
        assert causal(word,4,d,m)==F(b,scale*num)
    # Matched CCZ, fixed mismatch on control b of last two-port gate.
    t=1<<5
    for u in (0,1):
        assert abs(off(Ks[u],Ks[u^t]))==scale
    assert sum(F(x,scale*num)**2 for x in di)<=1
    # Check the small input table lattice under actual corrected sketches.
    for k in (1,2,3):
        for rows in (tuple(range(1,k+1)),tuple((1<<(m+i)) for i in range(k))):
            val=F(0)
            for h in range(1,1<<k):
                xi=0
                for i,r in enumerate(rows):
                    xi^=r*((h>>i)&1)
                val+=F(co[xi],scale)
            val/=(1<<k)-1
            assert (val*((1<<k)-1)/64).denominator==1
    print("exact native two-copy word: all 16,384 coefficients, matched sector, and 128 causal bins")


def locals_and_variance():
    for r in (2,3):
        for l in range(1<<r):
            row=[]
            for d in range(1<<r):
                z=(1<<r)-1
                explicit=F(sum(sign(int(y==z)+int(y^l==z)+dot(y,d))
                               for y in range(1<<r)),1<<r)
                j=jac(r,d,l)
                assert j==explicit
                assert j==sum(beta(r,v)*beta(r,v^d)*sign(dot(v,l))
                              for v in range(1<<r))
                row.append(j*j)
            assert sum(row)==1
    for k in (1,2,3):
        q=1<<k
        g=[F(1,3),F(-2,7),F(1,2),F(1),F(-1),F(3,8),F(2,11),F(-1,5)]
        sketches=[]
        for L in product(range(8),repeat=k):
            vals=sum(g[z] for z in range(8) if not any(dot(z,r) for r in L))
            sketches.append((q*vals-sum(g))/(q-1))
        assert sum(sketches)/len(sketches)==g[0]
        assert sum((x-g[0])**2 for x in sketches)/len(sketches)==sum(t*t for t in g[1:])/(q-1)
    print("exact local autocorrelations, squared-law normalization and exhaustive sketch variance")


if __name__=="__main__":
    physical()
    locals_and_variance()
