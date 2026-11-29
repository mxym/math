#!/usr/bin/env python3
"""Exact algebra and kernel-compression checks for the displaced Gaussian receiver."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

I = (0, 0, 0)
ZERO = (F(0),F(0))
ONE = (F(1),F(0))


def pmul(a,b):
    x,z,p = a
    y,w,q = b
    return x^y,z^w,(p+q+2*((z&y).bit_count()&1))%4


def pphase(a,p):
    return a[0],a[1],(a[2]+p)%4


def pword(ops):
    ans=I
    for p in ops:
        ans=pmul(ans,p)
    return ans


def paction(p,v):
    x,z,j=p
    return x^v,(j+2*((z&v).bit_count()&1))%4


def cj(j):
    i, y = divmod(j-1,2)
    b = 1 << i
    return b,b-1+y*b,y


def d(j,n):
    if j==0: return (1,0,0)
    if j==2*n+1: return (1,1,1)
    x,z,p=cj(j)
    return (x<<1),(z<<1)|1,p


def q(j,n):
    return pphase(pmul(d(0,n),d(j,n)),1)


def enc(v):
    parity=v.bit_count()&1
    return (v<<1)|(1^parity),(-parity)%4


lift=0
for n in range(1,9):
    pi=(0,(1<<n)-1,0)
    ps=[cj(j) for j in range(1,2*n+1)]+[pi]
    qs=[q(j,n) for j in range(1,2*n+2)]
    for v in range(1<<n):
        v0,c0=enc(v)
        for p, Q in zip(ps,qs):
            w,a=paction(p,v)
            w1,b=paction(Q,v0)
            w0,c1=enc(w)
            assert (w1,(b+c0)%4)==(w0,(a+c1)%4)
            lift+=1
    assert ps[0]==(1,0,0)
    assert pphase(pmul(ps[-1],ps[-2]),1)==(1<<(n-1),0,0)
    for j in range(1,2*n+2):
        for k in range(j+1,2*n+2):
            assert pmul(q(j,n),q(k,n))==pmul(d(j,n),d(k,n))


def add(u,v):
    a,b=u; c,e=v
    return a+c,b+e


def neg(u): return -u[0],-u[1]


def mul(u,v):
    a,b=u; c,e=v
    return a*c-b*e,a*e+b*c


def scale(c,u): return c*u[0],c*u[1]


def div(u,v):
    a,b=v
    return scale(1/(a*a+b*b),mul(u,(a,-b)))


def ipow(k):
    return ((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))[k%4]


def pf(A):
    full=len(A); out=ONE
    while full:
        j=next((j for j in range(1,full) if A[0][j]!=ZERO),None)
        if j is None: return ZERO
        if j!=1:
            A[1],A[j]=A[j],A[1]
            for row in A: row[1],row[j]=row[j],row[1]
            out=neg(out)
        piv=A[0][1]
        out=mul(out,piv)
        B=[[ZERO]*(full-2) for _ in range(full-2)]
        for i in range(2,full):
            for j in range(i+1,full):
                adj=add(mul(A[1][i],A[0][j]),neg(mul(A[0][i],A[1][j])))
                B[i-2][j-2]=add(A[i][j],div(adj,piv))
                B[j-2][i-2]=neg(B[i-2][j-2])
        A=B; full-=2
    return out


def vac(n,w,gates):
    # Direct Gaussian-integer / rational state amplitudes, independent of Wick.
    a={w:ONE}
    for x,z,C,D in reversed(gates):
        assert x != z
        P=pmul(d(x,n),d(z,n))
        b={}
        for v,y in a.items():
            w1,k=paction(P,v)
            b[v]=add(b.get(v,ZERO),mul(C,y))
            b[w1]=add(b.get(w1,ZERO),mul(mul(D,y),ipow(k)))
        a=b
    return a.get(w,ZERO)


def wick(n,w,gates):
    ids=[index for x,z,C,D in gates for index in (x,z)]
    weights=[s for x,z,C,D in gates for s in (D,ONE)]
    a=[[ZERO]*len(ids) for _ in ids]
    for i,x in enumerate(ids):
        for j in range(i+1,len(ids)):
            z=ids[j]
            v,k=paction(pmul(d(x,n),d(z,n)),w)
            t=mul(mul(weights[i],weights[j]),ipow(k)) if v==w else ZERO
            if j==i+1 and not i%2:
                t=add(t,gates[i//2][-2])
            a[i][j]=t; a[j][i]=neg(t)
    return pf(a)


rng=Random(20261129)
opts=[(ONE,ZERO),(ZERO,ONE),((F(3,5),F(0)),(F(4,5),F(0))),
      ((F(4,5),F(0)),(F(-3,5),F(0))),
      ((F(0),F(4,5)),(F(0),F(3,5)))]
wick_checks=0
for n in range(1,5):
    for t in range(101):
        g=[(*rng.sample(range(2*n+2),2),*rng.choice(opts)) for _ in range(t%12)]
        w=rng.randrange(1<<(n+1))
        assert wick(n,w,g)==vac(n,w,g)
        wick_checks+=1


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def lin(a,b,alpha=1):
    return tuple(x+alpha*y for x,y in zip(a,b))


def compress(V,p,K,quantum=0):
    W=len(V); dim=len(V[0])
    T=tuple(sum(p[j]*V[j][i] for j in range(W)) for i in range(dim))
    G=[[dot(a,b) for b in V] for a in V]
    approx=lambda a: round(a/quantum)*quantum if quantum else a
    G=[[approx(a) for a in row] for row in G]
    U=[sum(a*pi for a,pi in zip(row,p)) for row in G]
    H=[F(0)]*W
    S=(F(0),)*dim
    for j in range(K):
        t=min(range(W),key=lambda i: G[i][i]+2*(H[i]-(j+1)*U[i]))
        S=lin(S,V[t])
        D=lin(S,T,-(j+1))
        assert dot(D,D)<=F(3,2)*(j+1)
        H=[a+b for a,b in zip(H,G[t])]
    ans=tuple(v/K for v in S)
    err=lin(ans,T,-1)
    assert dot(err,err)<=F(3,2*K)
    return ans


greedy=0
for k in (2,7,29):
    for _ in range(43):
        cnt=rng.randrange(2,9)
        V=[tuple(F(rng.randrange(-3,4),10) for _ in range(7)) for _ in range(cnt)]
        mass=[F(rng.randrange(0,5)) for _ in V]
        if not sum(mass): mass[0]=1
        p=[w/sum(mass) for w in mass]
        assert max(dot(v,v) for v in V)<=1
        for quantum in (0,F(1,16*k+16)):
            compress(V,p,k,quantum)
            greedy+=k


def rot2(which,s,a,b,v):
    # Orthogonal updates with a=cos and b=sin; inverse has -b.
    out=list(v)
    for j,x in enumerate(v):
        if not j & (1<<which):
            i=j|(1<<which)
            sign=s if j.bit_count()%2 else 1
            out[j]=a*v[j]-b*sign*v[i]
            out[i]=a*v[i]+b*sign*v[j]
    return tuple(out)


def split2(which,s,v):
    return rot2(which,s,0,1,v)


def run_approx(g,V,cap,k):
    for w,s,a,b in g:
        assert a>=0 and a*a+b*b==1
        al, bl=abs(a),abs(b)
        prev=cap
        cap*=al+bl
        n=len(V)
        VV=list(V)+[tuple((1 if b>=0 else -1)*x for x in split2(w,s,v)) for v in V]
        pp=[al/(al+bl)/n]*n+[bl/(al+bl)/n]*n
        # Direct repeated-centroid test, retains atoms rather than the centroid.
        gr=[[dot(u,v) for v in VV] for u in VV]
        g0=[dot(z,pp) for z in gr]
        h=[F(0)]*(2*n)
        ids=[]
        for j in range(k):
            x=min(range(2*n),key=lambda i:gr[i][i]+2*(h[i]-(j+1)*g0[i]))
            h=lin(h,gr[x])
            ids.append(x)
        new=[VV[i] for i in ids]
        val=lambda W:tuple(sum(v)/len(W) for v in zip(*W))
        W=tuple(cap*x for x in val(new))
        truth=rot2(w,s,a,b,tuple(prev*x for x in val(V)))
        err=lin(W,truth,-1)
        assert dot(err,err)<=cap*cap/k
        V=new
    return tuple(cap*sum(v)/len(V) for v in zip(*V)),cap


rounds=0
for _ in range(30):
    dim,k=8,16
    g=[(rng.randrange(3),rng.choice((-1,1)),F(3,5),rng.choice((-1,1))*F(4,5))
       for _ in range(rng.randrange(1,8))]
    iu,iv=rng.randrange(dim),rng.randrange(dim)
    u=tuple(F(int(i==iu)) for i in range(dim))
    v=tuple(F(int(i==iv)) for i in range(dim))
    Q=F(1)
    for _,_,a,b in g: Q*=abs(a)+abs(b)
    pfx=F(1)
    for p,(_,_,a,b) in enumerate(g):
        if (pfx*(a+abs(b)))**2>=Q: break
        pfx*=a+abs(b)
    inv=[(w,s,a,-b) for w,s,a,b in reversed(g[p+1:])]
    left,c=run_approx(g[:p],[v],F(1),k)
    right,e=run_approx(inv,[u],F(1),k)
    assert c*c<=Q and e*e<=Q
    exact=v
    for h in g: exact=rot2(*h,exact)
    v0=v
    for h in g[:p]: v0=rot2(*h,v0)
    u0=u
    for h in inv: u0=rot2(*h,u0)
    assert dot(u,exact)==dot(u0,rot2(*g[p],v0))
    dl=lin(left,v0,-1)
    dr=lin(right,u0,-1)
    assert dot(dl,dl)<=len(g[:p])**2*c*c/k
    assert dot(dr,dr)<=len(inv)**2*e*e/k
    assert dot(v0,v0)==dot(u0,u0)==1
    rounds+=len(g)

port=0
for n in range(1,8):
    for t in range(17):
        hs=[rng.choice((ONE,ipow(1),ipow(2),ipow(3),
                        (F(3,5),F(4,5)),(F(4,5),F(-3,5)))) for _ in range(n)]
        states={1:ONE}
        data={0:ONE}
        for j,h in enumerate(hs):
            A=scale(F(1,2),add(ONE,h))
            B=scale(F(1,2),add(ONE,neg(h)))
            M={}
            G={}
            for v,z in states.items():
                assert not v & (1<<(j+1))
                r,r1=v&~(3<<j),(v>>j)&1
                for f, u in enumerate((A,B)):
                    M[r|(f<<j)|((r1^f)<<(j+1))]=mul(u,z)
            for v,z in data.items():
                for f,u in enumerate((A,B)):
                    G[v|(f<<j)]=mul(u,z)
            states,data=M,G
        for j in range(n-1,-1,-1):
            M={}
            for v,z in states.items():
                a,b=(v>>j)&1,(v>>(j+1))&1
                W=v^((3<<j) if a!=b else 0)
                M[W]=neg(z) if a and b else z
            states=M
        for v,p in data.items():
            w,a=enc(v)
            u=mul(states[w],ipow(0 if w&1 else -1))
            assert u==mul(p,ipow(a))
            port+=1


print("PASS", lift, "parity-lift actions,", wick_checks, "vacuum Pfaffians,",
      greedy, "greedy stages,", rounds, "two-sided circuit steps and",port,"product-port amplitudes")
