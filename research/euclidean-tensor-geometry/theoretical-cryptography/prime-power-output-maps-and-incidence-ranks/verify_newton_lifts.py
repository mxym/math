#!/usr/bin/env python3
"""Check full and Boolean kernel ranks and integer Newton state lifts."""
from itertools import product
from math import comb, prod
from random import Random


def rank(M,p):
    if p==2:
        piv={}
        for line in M:
            r=sum((a&1)<<j for j,a in enumerate(line))
            while r:
                j=r.bit_length()
                if j not in piv:
                    piv[j]=r
                    break
                r^=piv[j]
        return len(piv)
    piv={}
    for row in M:
        line=[a%p for a in row]
        for j,v in enumerate(line):
            if not line[j]:
                continue
            if j not in piv:
                c=pow(line[j],-1,p)
                piv[j]=[x*c%p for x in line[j:]]
                break
            c=line[j]
            line[j:]=[(x-c*y)%p for x,y in zip(line[j:],piv[j])]
    return len(piv)


def delta(f,p):
    f=list(f)
    out=[]
    while f:
        out.append(f[0])
        f=[(y-x)%p for x,y in zip(f,f[1:])]
    return out


def ip(x,y):
    return sum(a*b for a,b in zip(x,y))


def basis(x,A,p):
    return [prod(comb(h,i) for h,i in zip(x,a))%p for a in A]


def step(x,T,q):
    return [ip(x,y)%q for y in zip(*T)]


def lift(T,A,p,q):
    C=[]
    for a in A:
        true=basis(step(a,T,q),A,p)
        row=basis(a,A,p)
        j=len(C)
        assert row[j]==1 and not any(row[j+1:])
        C.append([(y-sum(row[i]*C[i][k] for i in range(j)))%p
                  for k,y in enumerate(true)])
    return C


def test():
    rng=Random(6595943)
    full=0
    boolean=0
    wrapped=0
    state=0
    incidence=0
    for p,k in ((2,2),(2,3),(3,2),(5,1)):
        q=p**k
        data=[[int(x==0) for x in range(q)],[comb(x,q//p)%p for x in range(q)]]
        data += [[rng.randrange(p) for x in range(q)] for _ in range(5)]
        for f in data:
            co=delta(f,p)
            nz=[m for m,a in enumerate(co) if a]
            ell=max(nz,default=0)
            for n in (1,2):
                X=list(product(range(q),repeat=n))
                r=rank([[f[ip(x,y)%q] for y in X] for x in X],p)
                assert sum(comb(n,m) for m in nz)<=r<=comb(n+ell,ell)
                full+=1
            for n in (1,3,5,q+1 if p==2 else 5):
                B=list(product(range(2),repeat=n))
                r=rank([[f[ip(x,y)%q] for y in B] for x in B],p)
                assert r==sum(comb(n,m) for m in nz)
                boolean+=1
            for _ in range(15):
                x=rng.randrange(100*q)
                m=rng.randrange(q)
                assert comb(x,m)%p==comb(x%q,m)%p
                wrapped+=1
        for d,m in ((1,min(5,q-1)),(2,min(5,q-1)),(3,min(3,q-1))):
            args=sorted((a for a in product(range(m+1),repeat=d) if sum(a)<=m),
                        key=lambda a:(sum(a),a))
            assert len(args)==comb(d+m,m)
            T=[[[rng.randrange(q) for _ in range(d)] for _ in range(d)] for _ in range(4)]
            L=[lift(A,args,p,q) for A in T]
            row=[rng.randrange(q) for _ in range(d)]
            x=basis(row,args,p)
            for _ in range(60):
                j=rng.randrange(len(T))
                row=step(row,T[j],q)
                x=step(x,L[j],p)
                assert x==basis(row,args,p)
                state+=1
        for n in (1,2,3) if q==4 else (1,2):
            X=list(product(range(q),repeat=n))
            dirs=[]
            seen=set()
            units=[u for u in range(1,q) if u%p]
            for x in X:
                if any(t%p for t in x) and x not in seen:
                    dirs.append(x)
                    seen.update(tuple(t*u%q for t in x) for u in units)
            lower=sum(comb(n,m) for m in range(q))
            upper=comb(n+q-1,q-1)
            rw=rank([[int(ip(x,y)%q==0) for y in X] for x in X],p)
            rh=rank([[int(ip(x,y)%q==0) for y in X] for x in dirs],p)
            ra=rank([[int(ip(x,y)%q==a) for y in X] for x in dirs for a in range(q)],p)
            assert lower<=rw<=upper and lower-1<=rh<=min(rw,ra) and ra<=upper
            incidence+=3
    p=q=3
    X=list(product(range(3),repeat=2))
    D=[(1,0),(0,1),(1,1),(1,2)]
    assert rank([[int(ip(x,y)%3==0) for y in X] for x in D],3)==4
    assert rank([[int(ip(x,y)%3==a) for y in X] for x in D for a in range(3)],3)==6
    print(f"full prime-power kernel sandwiches {full}; exact Boolean kernels {boolean}")
    print(f"periodicity checks {wrapped}; compatible linear state lift steps {state}; incidence ranks {incidence}")
    print("published homogeneous/affine rank distinction fixture 4/6")



def delta_panel(q,s,f,affine):
    X=list(product(range(1,q),repeat=s))
    offsets=range(q) if affine else (0,)
    def ent(x,y,z):
        pairs=tuple(a*b for a,b in zip(x,y))
        return sum((-1)**(s-mask.bit_count()) *
                   f[(z+sum(v for j,v in enumerate(pairs) if mask>>j&1))%q]
                   for mask in range(1<<s))
    return [[ent(x,y,z) for y in X] for x in X for z in offsets]


def exact_rank_polynomials():
    local=0
    raw=0
    primitive=0
    q4=None
    for p,q in ((2,4),(3,3)):
        f=[int(z==0) for z in range(q)]
        c=[rank(delta_panel(q,s,f,False),p) for s in range(q)]
        a=[rank(delta_panel(q,s,f,True),p) for s in range(q)]
        assert c[-1]==a[-1]==1
        local+=2*q
        if q==4:
            q4=c,a
        for n in range(1,5):
            X=list(product(range(q),repeat=n))
            estimates=[sum(comb(n,s)*u for s,u in enumerate(k)) for k in (c,a)]
            H=[[f[ip(x,y)%q] for y in X] for x in X]
            Z=[[f[(ip(x,y)+b)%q] for y in X] for x in X for b in range(q)]
            assert [rank(H,p),rank(Z,p)]==estimates
            raw+=2
            D=[x for x in X if any(t%p for t in x)]
            if (p-1)*n>q-1:
                HP=[[f[ip(x,y)%q] for y in X] for x in D]
                ZP=[[f[(ip(x,y)+b)%q] for y in X] for x in D for b in range(q)]
                assert [rank(HP,p),rank(ZP,p)]==estimates
                primitive+=2
    invariance=0
    p,q,m,n=3,9,2,2
    X=list(product(range(q),repeat=n))
    P=[x for x in X if any(t%p for t in x)]
    ref=None
    for a,b in ((0,0),(1,0),(1,2)):
        f=[(comb(x,m)+a*comb(x,1)+b)%p for x in range(q)]
        v=[rank(delta_panel(q,s,f,True),p) for s in range(m+1)]
        if ref is None:
            ref=v
        assert v==ref
        assert (p-1)*n>m
        assert rank([[f[(ip(x,y)+offset)%q] for y in X]
                      for x in P for offset in range(q)],p)==sum(comb(n,s)*a for s,a in enumerate(v))
        invariance+=1
    print(f"exact stabilized rank raw checks {raw}; local coefficients {local}; primitive equalities {primitive}")
    print(f"affine top-degree invariance and improved primitive cutoff checks {invariance}")
    print(f"Z4 delta-zero binomial coefficients homogeneous {q4[0]}; affine {q4[1]}")


if __name__=="__main__":
    test()
    exact_rank_polynomials()
