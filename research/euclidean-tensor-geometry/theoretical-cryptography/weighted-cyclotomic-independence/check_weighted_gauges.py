#!/usr/bin/env python3
"""Exact finite weighted products, rational-gauge tests, and ray specialization."""
from collections import defaultdict
from fractions import Fraction
from random import Random


def trim(f):
    while len(f)>1 and f[-1]==0:
        f.pop()
    return f


def multiply(a,b,cap=None):
    n=len(a)+len(b)-1
    if cap is not None:
        n=min(n,cap)
    c=[0]*n
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in enumerate(b[:n-i]):
                if y:
                    c[i+j]+=x*y
    return trim(c)


def fold_weighted(es,b,t):
    groups={}
    for m,e in es:
        h=0
        while m%b==0:
            m//=b
            h+=1
        g=groups.setdefault(m,defaultdict(int))
        g[h]+=e
    out=[]
    for m,g in groups.items():
        c=0
        for h in range(max(g)+1):
            c=t*c+g[h]
            if c:
                out.append((m*b**h,c))
        if c:
            return None
    return sorted(out)


def factor_list_poly(m,e,cap=None):
    if cap is not None:
        k=(cap-1)//m
        if e>=0:
            k=min(e,k)
    else:
        assert e>=0
        k=e
    f=[0]*(k*m+1)
    f[0]=u=1
    for j in range(1,k+1):
        u=-(u*(e-j+1))//j
        f[j*m]=u
    return f


def dense_label(es):
    p=q=[1]
    for m,e in es:
        if e>0:
            p=multiply(p,factor_list_poly(m,e))
        if e<0:
            q=multiply(q,factor_list_poly(m,-e))
    return p,q


def dense_prefix(es,b,t,length):
    v=[1]
    for m,e in es:
        while m<length:
            v=multiply(v,factor_list_poly(m,e,length),length)
            m*=b
            e*=t
    return v+[0]*(length-len(v))


def solve(rs,n):
    a=0
    pivots=[]
    for k in range(n):
        i=next((j for j in range(a,len(rs)) if rs[j][k]),None)
        if i is None:
            continue
        rs[a],rs[i]=rs[i],rs[a]
        x=rs[a][k]
        rs[a]=[v/x for v in rs[a]]
        for j in range(len(rs)):
            if j!=a and rs[j][k]:
                c=rs[j][k]
                rs[j]=[u-c*v for u,v in zip(rs[j],rs[a])]
        pivots.append(k)
        a+=1
    if any(row[-1] for row in rs[a:]):
        return
    vs=[0]*n
    for i,j in enumerate(pivots):
        vs[j]=rs[i][-1]
    return vs


def pull_power(a,b,t):
    u=[0]*((len(a)-1)*b+1)
    for j,v in enumerate(a):
        u[b*j]=v
    f=[1]
    for _ in range(t):
        f=multiply(f,u)
    return f


def check(A,R,b,t):
    a,c=A
    u,v=R
    return multiply(multiply(a,v),pull_power(u,b,t))==multiply(multiply(c,u),pull_power(v,b,t))


def pade_test(es,b,t):
    A=dense_label(es)
    h=(max(map(len,A))-1)//(b*t-1)
    run=dense_prefix(es,b,t,2*h+1)
    rows=[[Fraction(run[i-j]) for j in range(1,h+1)]+[Fraction(-run[i])]
          for i in range(h+1,2*h+1)]
    v=solve(rows,h)
    if v is None:
        return False
    v=trim([1]+v)
    u=trim(multiply(run,v,h+1))
    return check(A,(u,v),b,t)


def strip(e,b):
    h=0
    while all(x%b==0 for x in e):
        h+=1
        e=tuple(x//b for x in e)
    return e,h


def sig(es,b,t):
    a=defaultdict(Fraction)
    for e,z in es:
        u,h=strip(e,b)
        a[u]+=Fraction(z,t**h)
    return {u:z for u,z in a.items() if z}


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def check_specialization():
    rng=Random(32102)
    panels=slots=0
    for d in (2,3,4):
        for b in (2,3,6,7):
            for t in (1,2,5):
                for _ in range(5):
                    labels=[]
                    allcores=set()
                    for _ in range(4):
                        lab=[]
                        for j in range(7):
                            a=tuple(rng.randrange(5) for _ in range(d))
                            if not any(a):
                                a=(1,)+a[1:]
                            h=rng.randrange(3)
                            e=tuple(x*b**h for x in a)
                            lab.append((e,rng.choice([-2,-1,1,2])))
                            allcores.add(strip(e,b)[0])
                        labels.append(lab)
                    for _ in range(1000):
                        w=tuple(rng.randrange(800,1601) for _ in range(d))
                        im={u:strip((dot(u,w),),b) for u in allcores}
                        if len({a for a,h in im.values()})==len(im):
                            break
                    else:
                        raise AssertionError("could not find generic fixture")
                    for lab in labels:
                        expected={im[u][0]:v/Fraction(t)**im[u][1]
                                  for u,v in sig(lab,b,t).items()}
                        actual=sig([((dot(e,w),),v) for e,v in lab],b,t)
                        assert actual==expected
                    panels+=1
                    slots+=len(allcores)
    return panels,slots


def mobius(n):
    sign=1
    for p in range(2,n+1):
        if p*p>n:
            break
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            sign=-sign
    return -sign if n>1 else sign


def all_div(m):
    return [d for d in range(1,m+1) if m%d==0]


def finite_cyclotomic_identity():
    C=53
    panels=0
    for b in (2,3,4,6,8,10):
        for t in (1,2,4):
            for k in (1,2,3,7):
                m=b*k
                prod_m=prod_b=[1]
                for d in all_div(m):
                    f=dense_prefix([(j,mobius(d//j)) for j in all_div(d)],b,t,C)
                    prod_m=multiply(prod_m,f,C)
                    if k%d==0:
                        prod_b=multiply(prod_b,f,C)
                ans=[1]
                for _ in range(t):
                    ans=multiply(ans,prod_m,C)
                ans=multiply(ans,[1]+[0]*(k-1)+[-1],C)
                assert ans==prod_b,(b,t,k)
                panels+=1
    return panels


def main():
    rng=Random(893117)
    panels=rat=0
    for b in (2,3,4,6,7,10):
        for t in (1,2,3,4,5):
            for i in range(20):
                es=[(rng.randrange(1,6),rng.choice([-2,-1,1,2]))
                    for _ in range(rng.randrange(1,4))]
                if i%2:
                    es=es+[(m*b,-e*t) for m,e in es]
                r=fold_weighted(es,b,t)
                assert pade_test(es,b,t)==(r is not None),(b,t,es,r)
                if r is not None:
                    assert check(dense_label(es),dense_label(r),b,t)
                    rat+=1
                panels+=1
    print("Exact weighted Padé panels / rational gauges:",panels,rat)
    print("Monomial-specialization panels / injective ray slots:",*check_specialization())
    print("Whole-family telescoping panels:",finite_cyclotomic_identity())


if __name__=="__main__":
    main()
