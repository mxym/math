#!/usr/bin/env python3
"""Exact cross-checks for affine-activity grouping and quadratic moments."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

if not __debug__:
    raise SystemExit("Run in ordinary Python, not with -O.")


def parity(x):
    return x.bit_count() & 1


def symp(a,b):
    return parity((a[0]&b[1])^(a[1]&b[0]))


def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def qs(a,b):
    return a[0]+b[0],a[1]+b[1]


def qm(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def zphase(a):
    return (a[0]&a[1]).bit_count()


def solve(n, equations):
    p={}
    for a,b in equations:
        while a:
            j=a.bit_length()-1
            if j not in p:
                p[j]=(a,b)
                break
            u,v=p[j]
            a^=u
            b^=v
        else:
            if b:
                return None
    def lift(x):
        for j,(a,b) in sorted(p.items()):
            if parity(a&x)!=b:
                x^=1<<j
        return x
    o=lift(0)
    return o,[lift(1<<j)^o for j in range(n) if j not in p]


def affine(o, basis, x):
    for j,b in enumerate(basis):
        if (x>>j)&1:
            o^=b
    return o


def qcoeff(n,f):
    c=f(0)%4
    linear=[(f(1<<i)-c)%4 for i in range(n)]
    cross=[(i,j,(f((1<<i)|(1<<j))-c-linear[i]-linear[j])%4)
           for i,j in combinations(range(n),2)]
    assert all(v in (0,2) for _,_,v in cross)
    return c,linear,[(i,j) for i,j,v in cross if v]


def qeval(q,x):
    c,a,cross=q
    return (c+sum(v for j,v in enumerate(a) if (x>>j)&1)
            +2*sum(((x>>i)&(x>>j))&1 for i,j in cross))%4


I=[(1,0),(0,1),(-1,0),(0,-1)]


def gauss(q):
    c,a,b=q
    n=len(a)
    if not n:
        return I[c]
    ell=sum(1<<(j-1) for i,j in b if i==0)
    base=lambda x:qeval(q,x<<1)
    if a[0]%2:
        sign=-1 if a[0]==1 else 1
        tail=qcoeff(n-1,lambda x:base(x)+sign*parity(x&ell))
        return cmul((1,-sign), gauss(tail))
    S=solve(n-1,((ell,a[0]//2),))
    if S is None:
        return (0,0)
    off,V=S
    tail=qcoeff(len(V),lambda x:base(affine(off,V,x)))
    return cmul((2,0),gauss(tail))


def q_test():
    rng=Random(795420)
    for _ in range(280):
        n=rng.randrange(10)
        q=(rng.randrange(4),[rng.randrange(4) for j in range(n)],
           [(i,j) for i,j in combinations(range(n),2) if rng.randrange(2)])
        got=(0,0)
        for x in range(1<<n):
            got=qs(got,I[qeval(q,x)])
        assert gauss(q)==got
    print("quadratic phase sums:",280)


def boolcode(n,f):
    c=f(0)
    linear=[f(1<<i)^c for i in range(n)]
    pair=[f((1<<i)|(1<<j))^c^linear[i]^linear[j]
          for i,j in combinations(range(n),2)]
    return c,sum(v<<j for j,v in enumerate((*linear,*pair)))


def boolmon(n,x):
    serial=[(x>>j)&1 for j in range(n)]
    serial.extend(((x>>i)&(x>>j))&1 for i,j in combinations(range(n),2))
    return sum(v<<j for j,v in enumerate(serial))


def group(qubits, axes, obs, labels=None):
    t=len(axes)
    R0, s0=obs
    D=[sum(symp(p,q)<<i for i,(q,_s) in enumerate(axes[:j]))
       for j,(p,_s) in enumerate(axes)]
    h0=sum(symp(p,R0)<<j for j,(p,_s) in enumerate(axes))
    hlin=lambda y:sum(parity(a&y)<<j for j,a in enumerate(D))
    eq=[(sum(((p[0]>>k)&1)<<j for j,(p,_s) in enumerate(axes)),(R0[0]>>k)&1)
        for k in range(qubits)]
    S=solve(t,eq)
    while S is not None:
        off,V=S
        extensions=[]
        for j in range(t):
            a=(off>>j)&1
            b=((h0^hlin(off))>>j)&1
            pairs={a+2*b}
            for u in V:
                c=((u>>j)&1)+2*parity(D[j]&u)
                pairs|={v^c for v in pairs}
            pairs.discard(1)
            if not pairs:
                return (F(0),F(0)),0,0
            for a in range(1,4):
                vals={parity(a&p) for p in pairs}
                if len(vals)==1:
                    row=((1<<j) if a&1 else 0)^(D[j] if a&2 else 0)
                    rhs=next(iter(vals))^(((h0>>j)&1) if a&2 else 0)
                    extensions.append((row,rhs))
        new=solve(t,[*eq,*extensions])
        if new is None:
            return (F(0),F(0)),0,0
        eq.extend(extensions)
        S=new
        if len(new[1])==len(V):
            break
    if S is None:
        return (F(0),F(0)),0,0
    off,V=S
    masks={h0^hlin(off)}
    for g in V:
        masks|={h^hlin(g) for h in masks}
    k=len(masks).bit_length()-1
    assert len(masks)==1<<k
    groups=[] if labels is None else [
        [j for j,l in enumerate(labels) if l==label] for label in sorted(set(labels))]
    def phase(y):
        x,z=R0
        q=zphase(R0)+2*s0
        for j,(p,s) in enumerate(axes):
            if (y>>j)&1:
                a,b=p
                q+=zphase(p)+2*s-1+2*parity(b&x)
                x,z=x^a,z^b
        return q%4
    out=(F(0),F(0))
    maxrho=0
    for h in masks:
        local=[*eq]
        local.extend((row,((h^h0)>>j)&1) for j,row in enumerate(D))
        local.extend((1<<j,0) for j in range(t) if not (h>>j)&1)
        active=[[j for j in g if (h>>j)&1] for g in groups]
        if any(len(g)&1 for g in active):
            continue
        local.extend((sum(1<<j for j in g),0) for g in active)
        Y=solve(t,local)
        if Y is None:
            continue
        y0,U=Y
        d=len(U)
        f=lambda x:phase(affine(y0,U,x))
        if labels is None:
            a,b=gauss(qcoeff(d,f))
            assert b==0
            q=h.bit_count()
            if q&1:
                out=qs(out,(F(0),F(a,1<<((q+1)//2))))
            else:
                out=qs(out,(F(a,1<<(q//2)),F(0)))
            continue

        phases={0:F(1,1<<(sum(len(g)==2 for g in active)))}
        forms={0}
        for g in active:
            if len(g)!=4:
                continue
            def P(x):
                y=affine(y0,U,x)
                a,b,c=((y>>j)&1 for j in g[:3])
                return int(bool((a^b)|(a^c)))
            c,row=boolcode(d,P)
            forms|={val^row for val in forms}
            nxt={}
            for mask,w in phases.items():
                nxt[mask]=nxt.get(mask,F(0))+w/4
                nxt[mask^row]=nxt.get(mask^row,F(0))+w*F((-1)**c,8)
            phases={m:v for m,v in nxt.items() if v}
        maxrho=max(maxrho,len(forms).bit_length()-1)
        for row,w in phases.items():
            a,b=gauss(qcoeff(d,lambda x:f(x)+2*parity(row&boolmon(d,x))))
            assert b==0
            out=qs(out,(w*a,F(0)))
    return out,k,maxrho


ZERO=(F(0),F(0))
ONE=(F(1),F(0))
HALFSQ=(F(0),F(1,2))
C=[ONE,HALFSQ,ZERO,(F(0),F(-1,2)),(F(-1),F(0)),
   (F(0),F(-1,2)),ZERO,HALFSQ]
S=[C[(q-2)%8] for q in range(8)]


def direct(axes,obs,steps):
    start,sign=obs
    d={start:(F((-1)**sign),F(0))}
    for ((p,s),k) in zip(axes,steps):
        nxt={}
        for u,v in d.items():
            eff=symp(p,u)
            nxt[u]=qs(nxt.get(u,ZERO),qm(v,C[k]) if eff else v)
            if eff:
                w=(u[0]^p[0],u[1]^p[1])
                q=(zphase(p)+2*s+zphase(u)-1+2*parity(p[1]&u[0])-zphase(w))%4
                assert q in (0,2)
                nxt[w]=qs(nxt.get(w,ZERO),qm(v,qm((F(1-2*(q==2)),F(0)),S[k])))
        d={u:v for u,v in nxt.items() if v!=ZERO}
    ans=ZERO
    for (x,z),v in d.items():
        if x==0:
            ans=qs(ans,v)
    return ans


def receiver_checks():
    rng=Random(420276)
    maxk=maxrho=0
    count=0
    def random_pauli(n):
        while True:
            p=(rng.randrange(1<<n),rng.randrange(1<<n))
            if any(p):
                return p,rng.randrange(2)
    for _ in range(320):
        n,t=rng.randrange(1,4),rng.randrange(1,11)
        p,q=[random_pauli(n) for _j in range(t)],random_pauli(n)
        got,k,r=group(n,p,q)
        assert got==direct(p,q,[1]*t)
        maxk=max(maxk,k)
        count+=1
    # Exact eight-angle grid is an independent continuous-moment check.
    for _ in range(60):
        n=rng.randrange(1,4)
        m=rng.randrange(1,3)
        lengths=[rng.randrange(1,5) for j in range(m)]
        labels=[j for j,v in enumerate(lengths) for _k in range(v)]
        rng.shuffle(labels)
        p,q=[random_pauli(n) for j in labels],random_pauli(n)
        got,k,r=group(n,p,q,labels)
        truth=ZERO
        for angles in product(range(8),repeat=m):
            truth=qs(truth,direct(p,q,[angles[j] for j in labels]))
        truth=qm(truth,(F(1,8**m),F(0)))
        assert got==truth
        maxk=max(maxk,k)
        maxrho=max(maxrho,r)
        count+=1
    # Pair moments fully active, with independent four-use nonconstant forms.
    p=[((0,1),j in (0,3)) for j in range(8)]
    q=((1,0),0)
    labels=[0,1,1,0,1,0,0,1]
    got,k,r=group(1,p,q,labels)
    # X remains X on a |+> endpoint only; put Z rotation vs starting Z
    # via a transported frame so that some selected paths hit X=0.
    pp=[((1,0),j in (0,3)) for j in range(8)]
    qq=((0,1),0)
    got,k,r=group(1,pp,qq,labels)
    assert r==2
    truth=ZERO
    for angles in product(range(8),repeat=2):
        truth=qs(truth,direct(pp,qq,[angles[j] for j in labels]))
    assert got==qm(truth,(F(1,64),F(0)))
    maxrho=max(maxrho,r)
    print("receiver cases; maximum activity and moment ranks:",count+1,maxk,maxrho)


if __name__=="__main__":
    q_test()
    receiver_checks()
    print("PASS")
