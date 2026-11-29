#!/usr/bin/env python3
"""Exact synthetic arc arithmetic, positive gate error, and core reductions."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng=Random(932117)


def d_q(x,q):
    y=x%q
    return min(y,q-y)


def count_arcs(q,r,s,d):
    if r==q//2:return q if s==q//2 else 2*s+1
    if s==q//2:return 2*r+1
    line=lambda z:max(0,min(2*r+1,2*s+1,r+s+1-abs(z)))
    return line(d)+line(q-d)


def arcs():
    k=0
    for q in range(2,34):
        for r,s in product(range(q//2+1),repeat=2):
            prev=q
            for d in range(q//2+1):
                a=count_arcs(q,r,s,d)
                ex=sum(d_q(i,q)<=r and d_q(d-i,q)<=s for i in range(q))
                assert a==ex<=prev
                prev=a
                k+=1
    q=2**303-17
    assert count_arcs(q,q//3,q//4,0)==2*(q//4)+1
    assert count_arcs(q,q//3,q//2,7)==2*(q//3)+1
    return k


def radial(q,R=50):
    h=[F(1)]+sorted((F(rng.randrange(R+1),R) for j in range(q//2)),reverse=True)
    return tuple(h[d_q(z,q)] for z in range(q))


def step(f,q):
    return [(i,f[i]-(f[i+1] if i<q//2 else 0))
            for i in range(q//2+1)
            if f[i]!=(f[i+1] if i<q//2 else 0)]


def conv(f,g,q):
    a,b=step(f,q),step(g,q)
    val=tuple(sum((u*v*count_arcs(q,r,s,d_q(x,q)) for r,u in a for s,v in b),F(0))/q
              for x in range(q))
    assert val==tuple(sum(f[y]*g[(x-y)%q] for y in range(q))/q for x in range(q))
    return val


def approx(f,q,rr,delta,noisy=False):
    lv=F(1)
    out=[F(0)]*q
    while True:
        l,h=-1,q//2+1
        while h-l>1:
            m=(h+l)//2
            x=f[m]
            if noisy:x*=1+(rr-1)*F(rng.randrange(-1,2),30)
            if x>=lv:l=m
            else:h=m
        for x in range(q):
            if d_q(x,q)<=l:out[x]=max(out[x],lv/rr)
        if lv<=delta:break
        lv/=rr
    assert all(a/rr**3-delta<=b<=a for a,b in zip(f,out))
    return tuple(out)


def eval_direct(q,un,ed):
    return (sum(prod((f[x[i]] for i,f in un.items()),start=F(1))*
                prod((Ff[(x[i]-s*x[j])%q] for i,j,s,Ff in ed),start=F(1))
                for x in product(range(q),repeat=max(max(un,default=0),max(max(i,j) for i,j,s,f in ed))+1))
            /q**(max(max(un,default=0),max(max(i,j) for i,j,s,f in ed))+1))


def trees():
    ct=0
    for q,n in product(range(2,7),range(2,6)):
        par={i:rng.randrange(i) for i in range(1,n)}
        e={i:(rng.choice((-1,1)),radial(q)) for i in par}
        u={i:radial(q) for i in range(n)}
        exact=eval_direct(q,u,[(i,par[i],s,g) for i,(s,g) in e.items()])
        rr=F(9,8);dd=F(1,100*q**n)
        a={i:approx(f,q,rr,dd,noisy=True) for i,f in u.items()}
        b={i:approx(g,q,rr,dd,noisy=True) for i,(s,g) in e.items()}
        gates=2*n-1
        for i in range(n-1,0,-1):
            mm=approx(conv(a[i],b[i],q),q,rr,dd)
            p=par[i]
            a[p]=approx(tuple(t*z for t,z in zip(a[p],mm)),q,rr,dd)
            gates+=2
        v=sum(a[0])/q
        assert exact>=F(1,q**n)
        assert exact/rr**(3*gates)-gates*dd<=v<=exact
        ct+=1
    return ct


def core_count(q,d,fs):
    ss=F(0)
    for xyz in product(*(step(f,q) for jj,f in fs)):
        # Independent modular arc table: each small affine form lands in
        # one of finitely many disjoint integer slabs for a proper arc.
        cnt=0
        for x in product(range(q),repeat=d):
            ok=True
            for (lin,f),(r,v) in zip(fs,xyz):
                y=sum(a*b for a,b in zip(lin,x))
                if r!=q//2:
                    z=sum(-r<=y-h*q<=r for h in range(-2,4))
                    assert z==int(d_q(y,q)<=r) and z<=1
                    ok &= z==1
            cnt+=ok
        ss+=prod((v for r,v in xyz),start=F(1))*cnt
    return ss/q**d


def cores():
    ct=0
    for q in (2,3,4,5,6):
        for s,t in product((-1,1),repeat=2):
            g,h,p,j,z=[radial(q) for m in range(5)]
            u={0:radial(q),1:radial(q),4:radial(q)}
            ed=[(0,2,1,g),(2,1,s,h),(0,3,1,p),(3,1,t,j),(0,4,-1,z)]
            E=eval_direct(q,u,ed)
            a=tuple(v*w for v,w in zip(u[0],conv(u[4],z,q)))
            b=u[1]
            c,d0=conv(g,h,q),conv(p,j,q)
            fs=[((1,0),a),((0,1),b),((1,-s),c),((1,-t),d0)]
            assert E==core_count(q,2,fs)
            ct+=1
    for q in range(2,10):
        for s in (-1,1):
            a,b,c,u=[radial(q) for m in range(4)]
            v=eval_direct(q,{0:u},[(0,1,1,a),(1,2,1,b),(0,2,s,c)])
            z=conv(conv(a,b,q),c,q)
            assert v==core_count(q,1,[((1,),u),((1-s,),z)])
            ct+=1
    return ct


if __name__=="__main__":
    print("PASS circular overlaps / compressed positive trees / signed cores =",
          arcs(),trees(),cores())
