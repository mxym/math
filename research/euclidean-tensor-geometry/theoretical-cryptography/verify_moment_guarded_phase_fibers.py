#!/usr/bin/env python3
"""Finite exact checks for conditional-variance modular phase estimation."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with normal Python, not -O")
rnd = Random(100848)
ZERO=(Q(0),Q(0))

def ga(x,y): return (x[0]+y[0],x[1]+y[1])
def gx(x,c): return (c*x[0],c*x[1])
def conj(x): return (x[0],-x[1])
def gm(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def g2(x): return x[0]**2+x[1]**2
def vn(x): return sum(g2(z) for z in x.values())
def word(rs): return product(*(range(r) for r in rs))
def shift(x,y,rs): return tuple((a+b)%r for a,b,r in zip(x,y,rs))
def va(x,y,c=Q(1)):
    out=dict(x)
    for k,z in y.items():
        out[k]=ga(out.get(k,ZERO),gx(z,c))
    return out
def vmean(xs):
    a={}
    for x in xs: a=va(a,x,Q(1,len(xs)))
    return a
def vsecond(xs):
    return sum(vn(x) for x in xs)/len(xs)
def bias_mixture(rs,delta):
    words=list(word(rs))
    return [(a,(1-delta)/len(words)+(delta if not any(a) else 0)) for a in words]

def moment_path(rs,B,s,f,lab,eps):
    xs=list(word(rs))
    n=len(rs)
    delta=eps/(16*B*(n+1))
    c0=eps**2/(256*(n+1))
    tau=c0/(4*(n+1))
    L=bias_mixture(rs,delta)
    W=len(L)*B**s
    lam=c0/(1+W)
    G={}
    for x in xs:
        v={}
        for a,wt in L:
            y=shift(x,a,rs)
            k=lab[y]
            v[k]=ga(v.get(k,ZERO),gx(f[y],wt))
        G[x]=v

    def M(prefix):
        j=len(prefix)
        tail=list(word(rs[j:]))
        return sum(sum(g2(f[shift(prefix,a[:j],rs[:j])+x])**(s//2) for x in tail)/len(tail)
                   for a,wt in L)
    def sm(v,tailrs,delta2):
        tail=list(word(tailrs))
        l=bias_mixture(tailrs,delta2)
        out=[]
        for x in tail:
            d={}
            for a,wt in l:
                d=va(d,v[shift(x,a,tailrs)],wt)
            out.append(d)
        return out

    assert sum(g2(x)**(s//2) for x in f.values())/len(xs)<=B**s
    root=vmean(list(G.values()))
    mean={}
    for x in xs:
        k=lab[x]
        mean[k]=ga(mean.get(k,ZERO),gx(f[x],Q(1,len(xs))))
    assert not vn(va(root,mean,-1))
    V0=vsecond(list(G.values()))-vn(root)
    assert 0<=V0<=delta**2*sum(g2(x) for x in f.values())/len(xs)
    pref=()
    inc=Q(0)
    children=inner=0
    for j,r in enumerate(rs):
        tails=list(word(rs[j+1:]))
        C=[{x:G[pref+(b,)+x] for x in tails} for b in range(r)]
        means=[vmean(list(v.values())) for v in C]
        avg=vmean(means)
        P=vsecond([z for q in C for z in q.values()])-vn(avg)+lam*M(pref)
        assert P+inc<=2*c0+2*j*tau
        th=4*max(rs)*(1+W)
        delta2=tau/(100*th)
        scored=[]
        for b,v in enumerate(C):
            child=pref+(b,)
            mc=M(child)
            assert mc<=r*M(pref) and mc<=3*r*(1+W)
            dv={x:va(v[x],vmean([z[x] for z in C]),-1) for x in tails}
            est=vsecond(list(v.values()))-vsecond(sm(v,rs[j+1:],delta2))+vsecond(sm(dv,rs[j+1:],delta2))+lam*mc
            D=vn(va(means[b],avg,-1))
            truth=vsecond(list(v.values()))-vn(means[b])+D+lam*mc
            assert abs(truth-est)<tau
            scored.append((est,b,D,truth))
            children+=1

            # Individual inner-product coefficient calculation, directly from
            # shifted offsets versus the two one-hot vectors.
            a,aa=rnd.choice(L)[0],rnd.choice(L)[0]
            z=rnd.randrange(r)
            sample_tail=rnd.choice(tails)
            xa=shift(pref+(b,)+sample_tail,a,rs)
            xb=shift(pref+(z,)+sample_tail,aa,rs)
            product_term=gm(f[xa],conj(f[xb]))
            term=product_term if lab[xa]==lab[xb] else ZERO
            ae={lab[xa]:f[xa]}
            be={lab[xb]:f[xb]}
            assert term==gm(ae[lab[xa]],conj(be.get(lab[xa],ZERO)))
            inner+=1
        assert sum(q[3] for q in scored)/r==P
        _,b,D,_=min(scored)
        inc+=D
        pref+=(b,)
    assert inc<3*c0
    assert vn(va(G[pref],mean,-1))<=n*inc<eps**2/4
    return children,inner

paths=children=products=0
for rs in [(2,2,2),(3,2),(2,3,2),(3,3)]:
    for case in range(10):
        labels=[[rnd.randrange(13) for _ in range(r)] for r in rs]
        weights=[[(Q(rnd.randrange(-6,7),4),Q(rnd.randrange(-6,7),4)) for _ in range(r)]
                 for r in rs]
        f,lab={},{}
        for x in word(rs):
            j=sum(x[i]*x[k] for i in range(len(rs)) for k in range(i))%4
            z=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))][j]
            for c,u in zip(x,weights): z=gm(z,u[c])
            f[x]=z
            lab[x]=sum(g[c] for c,g in zip(x,labels))%13
        x,y = moment_path(rs,12,8,f,lab,Q(2,9))
        paths+=1
        children+=x
        products+=y

def peval(f,x,m):
    return sum(c*prod(a**e for a,e in zip(x,vec)) for vec,c in f.items())%m

def conv(f,g,m):
    a=defaultdict(int)
    for i,x in f.items():
        for j,y in g.items(): a[i+j]=(a[i+j]+x*y)%m
    return dict(a)

def cardinal_poly(k,p,m):
    out={0:1}
    for j in range(p):
        if k!=j:
            u=pow(k-j,-1,m)
            out=conv(out,{0:-j*u,1:u},m)
    return out

def wrap_poly(f,p,b,u,v):
    m=p**b
    n=len(u)
    top=defaultdict(int)
    low=defaultdict(int)
    for ex,c in f.items():
        for e in product(*(range(q+1) for q in ex)):
            d=c*prod(comb(k,l) for k,l in zip(ex,e))
            top[e]=(top[e]+d*(prod(z**(k-l) for z,k,l in zip(u,ex,e))-
                             prod(z**(k-l) for z,k,l in zip(v,ex,e))))%m
        if b==1: continue
        # Independent multivariate interpolation of one monomial's carry.
        S=[i for i,k in enumerate(ex) if k]
        for x in word([p]*len(S)):
            X=[0]*n
            for i,z in zip(S,x): X[i]=z
            cyc=c*(prod(((xx+zz)%p)**j for xx,zz,j in zip(X,u,ex))-
                   prod(((xx+zz)%p)**j for xx,zz,j in zip(X,v,ex)))
            ordinary=c*(prod((xx+zz)**j for xx,zz,j in zip(X,u,ex))-
                        prod((xx+zz)**j for xx,zz,j in zip(X,v,ex)))
            assert (cyc-ordinary)%p==0
            coeff=((cyc-ordinary)//p)%(m//p)
            if not coeff: continue
            for pows in product(*(cardinal_poly(k,p,m//p).items() for k in x)):
                E=[0]*n
                for i,(d,_) in zip(S,pows): E[i]=d
                E=tuple(E)
                low[E]=(low[E]+coeff*prod(c for d,c in pows))%(m//p)
    return {g:c for g,c in top.items() if c},{g:c for g,c in low.items() if c}

grades=cubes=0
for p,b in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,2)]:
    m=p**b
    for D in (1,2,3):
        for _ in range(8):
            n=3
            f={e:rnd.randrange(m) for e in product(range(D+1),repeat=n) if sum(e)<=D}
            u,v=rnd.choice(list(word([p]*n))),rnd.choice(list(word([p]*n)))
            a,c=wrap_poly(f,p,b,u,v)
            assert all(p**(b-1)*sum(e)<p**(b-1)*D for e in a)
            if b>1: assert all(p**(b-2)*sum(e)<p**(b-1)*D for e in c)
            for x in word([p]*n):
                assert (peval(f,shift(x,u,[p]*n),m)-peval(f,shift(x,v,[p]*n),m)-
                        peval(a,x,m)-p*peval(c,x,m//p))%m==0
                cubes+=1
            grades+=1

prunings=0
for _ in range(20):
    n,G=6,131
    trans=[[(rnd.randrange(G),(Q(rnd.randrange(-3,4),12),Q(rnd.randrange(-3,4),12)))
            for c in range(2)] for j in range(n)]
    exact={0:(Q(1),Q(0))}
    t=dict(exact)
    h=Q(1,100000)
    for layer in trans:
        def step(v):
            z={}
            for a,x in v.items():
                for b,y in layer:
                    g=(a+b)%G
                    z[g]=ga(z.get(g,ZERO),gm(x,y))
            return z
        exact=step(exact)
        y=step(t)
        t={g:d for g,d in y.items() if g2(d)>=h*h}
        assert vn(va(y,t,-1))<=h
    assert vn(va(exact,t,-1))<=n*n*h
    prunings+=1

# Moment budget for normalized rational examples with coefficients above one.
moment_cases=0
for _ in range(100):
    # Mean squared <=1, magnitudes dyadic and upper bounded by sqrt(d) <=2.
    a=[Q(rnd.randrange(9),4) for i in range(4)]
    if sum(x*x for x in a)>len(a): continue
    C=sum(a)/len(a)
    for s in (2,4,8,16):
        K=Q(s*(s-1),2)*2**(s-2)
        assert sum(x**s for x in a)/len(a) <= 1+2*K*(1-C)
        moment_cases+=1
assert moment_cases

print("PASS Hilbert paths, tested scores, label-difference checks",paths,children,products)
print("PASS graded derivatives, exact evaluations, pruned chains, moment budgets",
      grades,cubes,prunings,moment_cases)
