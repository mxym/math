#!/usr/bin/env python3
"""Exact reference checks for activity-fiber Fourier balancing."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


def par(x):
    return x.bit_count()&1


def dot(p,q):
    return par((p[0]&q[1])^(p[1]&q[0]))


def zphase(u):
    return (u[0]&u[1]).bit_count()


def solve(n, equations):
    rows={}
    for a,b in equations:
        while a:
            j=a.bit_length()-1
            if j not in rows:
                rows[j]=(a,b)
                break
            r,s=rows[j]
            a,b=a^r,b^s
        else:
            if b:
                return None
    def lift(x):
        for j,(r,s) in sorted(rows.items()):
            x^=(par(r&x)^s)<<j
        return x
    o=lift(0)
    return o,[lift(1<<j)^o for j in range(n) if j not in rows]


def lin(cols,x):
    s=0
    for j,v in enumerate(cols):
        if x>>j&1:
            s^=v
    return s


def restrict(S,eqs):
    o,U=S
    F0=solve(len(U),[(sum(par(r&u)<<j for j,u in enumerate(U)),b^par(r&o))
                      for r,b in eqs])
    if F0 is None:
        return None
    t,V=F0
    return o^lin(U,t),[lin(U,v) for v in V]


def tests_moments():
    cnt=0
    for a in (2,4,6,8):
        dim=a-1
        basis=[(1<<j)|(1<<dim) for j in range(dim)]
        f=[]
        for seg in range(1<<dim):
            w=lin(basis,seg).bit_count()
            h,g=w//2,(a-w)//2
            assert w%2==0
            val=F(factorial(2*g)*factorial(2*h),
                  4**(g+h)*factorial(g)*factorial(h)*factorial(g+h))
            f.append(val*(-1)**h)
        for s in range(1<<dim):
            z=sum(v*(-1)**par(s&y) for y,v in enumerate(f))
            assert z==int(s.bit_count()==a//2)
            cnt+=1
    print("direct signed Fourier moments:",cnt)


def put(paulis,obs,labels):
    t=len(paulis)
    R,sgn=obs
    D=[sum(dot(p,q)<<i for i,(q,s) in enumerate(paulis[:j]))
       for j,(p,g) in enumerate(paulis)]
    h0=sum(dot(p,R)<<j for j,(p,_s) in enumerate(paulis))
    hlin=lambda y:sum(par(r&y)<<j for j,r in enumerate(D))
    labels=[tuple(j for j,a in enumerate(labels) if a==lab) for lab in sorted(set(labels))]
    qbits=max(R[0].bit_length(),max(p[0].bit_length() for p,_s in paulis))
    end=[(sum(((p[0]>>i)&1)<<j for j,(p,s) in enumerate(paulis)),(R[0]>>i)&1)
         for i in range(qbits)]
    def phase(y):
        x,z=R
        q=zphase(R)+2*sgn
        for j,((a,b),g) in enumerate(paulis):
            if y>>j&1:
                q+=zphase((a,b))+2*g-1+2*par(b&x)
                x^=a
                z^=b
        return q%4
    eq=[*end]
    for g in labels:
        mask=sum(1<<j for j in g)
        row=0
        for j in g:
            row^=D[j]
        eq.extend(((mask,0),(row,par(mask&h0))))
    inp=solve(t,eq)
    if inp is None:
        return []
    S0,U0=inp
    masks={h0^hlin(S0)}
    for x in U0:
        masks|={v^hlin(x) for v in masks}
    ret=[]
    for h in masks:
        base=[]
        group=[]
        for g in labels:
            active=[j for j in g if h>>j&1]
            assert len(active)%2==0
            if active:
                group.append((len(base),len(active)))
                base.extend((1<<j)|(1<<active[-1]) for j in active[:-1])
        d=len(base)
        eqs=[*end,*[(b,((h^h0)>>j)&1) for j,b in enumerate(D)]]
        S=solve(d,[(sum(par(a&b)<<j for j,b in enumerate(base)),x) for a,x in eqs])
        if S is None:
            continue
        o0,L=S
        center=lin(base,o0)
        q0=(phase(center)-center.bit_count())%4
        assert q0%2==0
        def simpl(x):
            v=lin(base,o0^x)
            return (phase(v)-v.bit_count()-q0)%4
        chi=[simpl(u)//2 for u in L]
        for a in (0,*L,lin(L,(1<<len(L))-1)):
            vals=next((v for v in range(1<<len(L)) if lin(L,v)==a),None)
            assert vals is not None
            cc=sum(chi[j] for j in range(len(L)) if vals>>j&1)%2
            assert simpl(a)==2*cc
        G=solve(d,zip(L,chi))
        assert G is not None and len(G[1])==d-len(L)
        ret.append(((-1)**(q0//2),o0,G,group))
    return ret


def predicate(s,start,a):
    return ((s>>start)&((1<<(a-1))-1)).bit_count()==a//2


def fiber(c,shift,V,groups,depth):
    total=len(V[1])
    def node(S,left):
        mass=F(1,1<<(total-len(S[1])))
        for start,a in groups:
            live=[]
            bad=False
            m=a-1
            for pat in range(1<<m):
                T=restrict(S,[(1<<(start+j),(pat>>j)&1) for j in range(m)])
                if T is None:
                    continue
                if pat.bit_count()==a//2:
                    live.append(T)
                else:
                    bad=True
            if not bad:
                continue
            if not live:
                return F(0),F(0)
            if not left:
                return F(0),mass
            vals=[node(T,left-1) for T in live]
            return tuple(sum(z[j] for z in vals) for j in range(2))
        a,U=S
        return ((F(0) if any(par(shift&u) for u in U) else c*mass*(-1)**par(shift&a)),
                F(0))
    return node(V,depth)


def plus(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


Z=(F(0),F(0))
C=[(F(1),F(0)),(F(0),F(1,2)),Z,(F(0),F(-1,2)),
   (F(-1),F(0)),(F(0),F(-1,2)),Z,(F(0),F(1,2))]
S=[C[(j-2)%8] for j in range(8)]


def propagation(P,obs,grid):
    p,g=obs
    cur={p:(F((-1)**g),F(0))}
    for idx,((u,s),root) in enumerate(zip(P,grid)):
        nxt={}
        for v,c in cur.items():
            anti=dot(u,v)
            nxt[v]=plus(nxt.get(v,Z),mul(c,C[root]) if anti else c)
            if anti:
                w=(u[0]^v[0],u[1]^v[1])
                ph=(zphase(u)+2*s+zphase(v)-1+2*par(u[1]&v[0])-zphase(w))%4
                assert ph in (0,2)
                cc=mul(c,mul((F(1-2*(ph==2)),F(0)),S[root]))
                nxt[w]=plus(nxt.get(w,Z),cc)
        cur={w:z for w,z in nxt.items() if z!=Z}
    ans=Z
    for (x,z),coef in cur.items():
        if x==0:
            ans=plus(ans,coef)
    return ans


def compare():
    rng=Random(569318)
    cases=total=trimmed=0
    for trial in range(180):
        n,ell=rng.randrange(1,4),rng.randrange(1,3)
        L=[j for j in range(ell) for _ in range(rng.randrange(1,7))]
        rng.shuffle(L)
        def P():
            return (rng.randrange(1<<n),rng.randrange(1<<n)),rng.randrange(2)
        paulis=[P() for _ in L]
        obs=P()
        if trial%9==0:  # ensure a nontrivial high-multiplicity mask
            n,obs=1,((0,1),0)
            paulis=[((1,0),rng.randrange(2)) for _ in L]
        exact=F(0)
        for c,p,V,groups in put(paulis,obs,L):
            o,U=V
            true=F(0)
            for y in range(1<<len(U)):
                x=o^lin(U,y)
                if all(predicate(x,s,a) for s,a in groups):
                    true+=c*(-1)**par(x&p)
            true/=1<<len(U)
            exact+=true
            cap=max((a for _,a in groups),default=1)
            for depth in range(len(U)+1):
                zz,err=fiber(c,p,V,groups,depth)
                assert abs(zz-true)<=err<=F((1<<(cap-1))-1,1<<(cap-1))**depth
                if depth==len(U):
                    assert zz==true and err==0
                trimmed+=bool(err)
            total+=1
        truth=Z
        for g in product(range(8),repeat=ell):
            truth=plus(truth,propagation(paulis,obs,[g[i] for i in L]))
        assert (exact,F(0))==mul(truth,(F(1,8**ell),F(0)))
        cases+=1
    assert trimmed
    print("exact circuits, nonempty affine fibers, nonzero tails:",cases,total,trimmed)


def counting():
    # A complete false/true alphabet and a test of the phase-probe exponent.
    for x,y,t in product((0,1),repeat=3):
        b1=t*(1-x)
        b2=t*(1-y)
        b3=(x^t)*(y^t)
        assert (not (b1 or b2 or b3))==(t==x*y)
    for a,b,t in product((0,1),repeat=3):
        exponent=t-(t^a)-(t^b)+(t^a^b)
        assert exponent==-2*a*b*(-1)**t
    rng=Random(739135)
    count=0
    for n in range(2,8):
        for _ in range(13):
            mask=rng.randrange(1<<n)
            for plain in range(1<<n):
                terms=[((plain^mask)>>j)&1 for j in range(n)]
                gate_count=n-1
                certified=0
                for out in range(1<<gate_count):
                    ok=True
                    x=terms[0]
                    for j,y in enumerate(terms[1:]):
                        t=out>>j&1
                        ok=ok and not (t*(1-x) or t*(1-y) or (x^t)*(y^t))
                        x=t
                    certified+=ok and x
                assert certified==int(all(terms))
                count+=1
    print("commuting counting local and unique-extension cases:",count)


if __name__=="__main__":
    tests_moments()
    compare()
    counting()
    print("PASS")
