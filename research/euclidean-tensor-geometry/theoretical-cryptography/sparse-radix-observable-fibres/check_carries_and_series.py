#!/usr/bin/env python3
"""Definition-side series coefficients vs structural carries / digit sections."""
from itertools import product
from random import Random

def zero(a):
    return tuple([0]*len(a))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def div(a,b):
    return tuple(x//b for x in a)

def rem(a,b):
    return tuple(x%b for x in a)

def accum(dst,src,mul,p):
    for x,v in enumerate(src):
        dst[x]=(dst[x]+mul*v)%p

def act(m,x,p):
    return tuple(sum(a*b for a,b in zip(row,x))%p for row in m)

def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p

def carry_sets(seeds,edges,b):
    q=list(dict.fromkeys(seeds))
    ss=set(q)
    for i,u in q:
        for j,l,_ in edges[i]:
            y=j,div(add(u,l),b)
            if y not in ss:
                q.append(y)
                ss.add(y)
    return q

def boxes(seeds,edges,b,s):
    lo=[None]*len(edges)
    hi=lo[:]
    def enter(a,i,v,fun):
        a[i]=v if a[i] is None else tuple(map(fun,a[i],v))
    for i,u in seeds:
        enter(lo,i,u,min)
        enter(hi,i,u,max)
    H=max([1,*(max(u) for _,u in seeds),*(max(l) for e in edges for _,l,_ in e)])
    steps=0
    for L in range(2*len(edges)+H.bit_length()+3):
        ln,hn=lo[:],hi[:]
        for i,es in enumerate(edges):
            if lo[i] is not None:
                for j,l,_ in es:
                    enter(ln,j,div(add(lo[i],l),b),min)
                    enter(hn,j,div(add(hi[i],l),b),max)
        if (ln,hn)==(lo,hi):
            return lo,hi,steps
        lo,hi=ln,hn
        steps+=1
    raise AssertionError("endpoint iteration bound")

def direct(p,b,s,f,edges,forcing,c,N):
    origin=(0,)*s
    J={origin:c}
    for n in sorted(product(range(N+1),repeat=s),key=lambda x:(sum(x),x)):
        if n==origin:
            continue
        row=[]
        for i,es in enumerate(edges):
            y=list(forcing[i].get(n,(0,)*f))
            for j,l,A in es:
                d=sub(n,l)
                if min(d)>=0 and rem(d,b)==origin:
                    accum(y,act(A,J[div(d,b)][j],p),1,p)
            row.append(tuple(y))
        J[n]=row
    return J

def digit_value(n,sensors,edges,forcing,c,p,b):
    # Expands labelled carry rows forward; monomials are counted on paths
    # directly at their full exponent rather than entering suffix chains.
    origin=zero(n)
    ans=0
    def cofactor(u,rr,i):
        row={}
        for j,l,A in edges[i]:
            w=add(u,l)
            if rem(w,b)==rr:
                st=(j,div(w,b))
                if st not in row: row[st]=[]
                row[st].append(A)
        return row
    states={}
    for i,u,m in sensors:
        t=states.setdefault((i,u),[0]*len(m))
        accum(t,m,1,p)
    while n!=origin:
        rr=rem(n,b)
        out={}
        for (i,u),v in states.items():
            for l,f in forcing[i].items():
                if add(u,l)==n:
                    ans=(ans+dot(v,f,p))%p
            for j,matrices in cofactor(u,rr,i).items():
                y=out.setdefault(j,[0]*len(v))
                for A in matrices:
                    yw=tuple(sum(v[k]*A[k][h] for k in range(len(v)))%p for h in range(len(v)))
                    accum(y,yw,1,p)
        states=out
        n=div(n,b)
    for (i,u),v in states.items():
        if u==origin:
            ans=(ans+dot(v,c[i],p))%p
    return ans

def random_panels():
    rng=Random(4529201)
    cases=checks=constants=0
    for s in (1,2):
        for trial in range(72):
            p=rng.choice((2,3,5))
            b=rng.choice((2,3,5,8))
            d=rng.randrange(1,5)
            f=rng.randrange(1,3)
            rvec=lambda: tuple(rng.randrange(p) for _ in range(f))
            expon=lambda: tuple(rng.randrange(7) for _ in range(s))
            origin=(0,)*s
            edges=[]
            forcing=[]
            for i in range(d):
                keys=set((rng.randrange(d),expon()) for _ in range(rng.randrange(6)))
                if trial%3==0:
                    keys.add((rng.randrange(d),origin))
                mm=[(j,l,tuple(rvec() for _ in range(f))) for j,l in sorted(keys)]
                es=[(j,l,A) for j,l,A in mm if any(map(any,A))]
                edges.append(es)
                forcing.append({expon():rvec() for _ in range(3)})
            for i in range(d):
                if trial%5==0:   # Provide free constants in some systems.
                    edges[i]=[(j,l,A) for j,l,A in edges[i] if l!=origin]
                    edges[i].append((i,origin,tuple(tuple(int(a==j) for j in range(f)) for a in range(f))))
            c=[rvec() for _ in range(d)]
            for i,es in enumerate(edges):
                # Make selected constants admissible.
                y=list(c[i])
                for j,l,A in es:
                    if l==origin:
                        accum(y,act(A,c[j],p),-1,p)
                forcing[i][origin]=tuple(y)
            sensors=[(rng.randrange(d),expon(),rvec()) for _ in range(3)]
            seeds=[(i,u) for i,u,_ in sensors]
            q=carry_sets(seeds,edges,b)
            lo,hi,_=boxes(seeds,edges,b,s)
            for i in range(d):
                x=[u for j,u in q if i==j]
                assert lo[i]==(tuple(map(min,zip(*x))) if x else None)
                assert hi[i]==(tuple(map(max,zip(*x))) if x else None)
            J=direct(p,b,s,f,edges,forcing,c,12)
            for n in J:
                result=0
                for i,u,m in sensors:
                    w=sub(n,u)
                    if min(w)>=0:
                        result=(result+dot(m,J[w][i],p))%p
                assert digit_value(n,sensors,edges,forcing,c,p,b)==result,(p,b,n)
                checks+=1
            constants+=sum(any(l==origin for _,l,_ in es) for es in edges)
            cases+=1
    return cases,checks,constants

def huge_panels():
    h=2**396+7
    n0=(h+17,h+83)
    counts=comp=0
    for b in (2,3,17,10**97+13):
        for dif in (0,1,2,7):
            P=(n0,div(add(n0,(1,1)),2),n0)
            edges=[]
            for i in range(3):
                j=(i+1)%3
                e=tuple(b*P[j][k]-P[i][k] for k in range(2))
                assert min(e)>=0
                edges.append([(j,e,((1,),)),(j,add(e,(dif,0)),((2,),))] if dif else [(j,e,((1,),))])
            q=carry_sets([(0,P[0])],edges,b)
            lo,hi,_=boxes([(0,P[0])],edges,b,2)
            assert len(q)<=3*(2*dif+1)**2
            for i in range(3):
                exact=[u for j,u in q if j==i]
                assert lo[i]==tuple(map(min,zip(*exact))) and hi[i]==tuple(map(max,zip(*exact)))
                comp+=len(exact)
            if dif==0: assert len(q)==3
            counts+=1
    # Zero-edge chain puts information at a high index, not in a dense prefix.
    for b in (2,3,97,2**95+9):
        L=35
        c=[(7,)]+[(0,)]*L
        E=[[(0,(0,),((1,),))],[(0,(1,),((1,),))]]+[
            [(i-1,(0,),((1,),))] for i in range(2,L+1)]
        f=[{} for _ in E]
        x=b**(L-1)
        assert [digit_value((x+j,),[(L,(0,),(1,))],E,f,c,11,b) for j in (-1,0,1)]==[0,7,0]
    return counts,comp,4

if __name__=="__main__":
    print("Small systems / exact direct coefficients / vertices with constant edges:",*random_panels())
    print("Huge-degree translated boxes / exact sparse carries / delayed readings:",*huge_panels())
