#!/usr/bin/env python3
"""Exact connected quartic and midpoint-Wick witness checks."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}



from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import comb

def mask(xs):
    return sum(1<<j for j in xs)


def act(I,x):
    p=0
    for a in reversed(I):
        x,q=majorana(a,x)
        p+=q
    return x,p%4


def stab(v,I):
    ans={}
    for x,z in v.items():
        y,p=act(I,x)
        add_at(ans,y,cphase(z,p))
    return ans


def inner(v,w):
    ans=ZERO
    for x,(a,b) in v.items():
        c,d=w.get(x,ZERO)
        ans=cadd(ans,(a*c+b*d,a*d-b*c))
    return ans


def ex(v,I):
    t=inner(v,stab(v,I))
    return cscale(t,1/inner(v,v)[0])


def cat(k):
    return {mask(j for l in range(k) if (x>>l)&1 for j in range(4*l,4*l+4)):ONE
            for x in range(1<<k)}



def B(v,I):
    return {x:cphase(z,len(I)//2) for x,z in stab(v,I).items()}


def expectation(v,I):
    z=inner(v,B(v,I))
    assert z[1]==0
    return z[0]/inner(v,v)[0]


def xi(I):
    a,b,c,d=I
    return (((a,b),(c,d),1),((a,c),(b,d),-1),((a,d),(b,c),1))


def pf(W,I):
    return sum(e*W[J]*W[L] for J,L,e in xi(I))


def linear(terms,v):
    out={}
    for I,w in terms:
        if not w:
            continue
        for x,z in (B(v,I) if I else v).items():
            add_at(out,x,cscale(z,w))
    return {x:z for x,z in out.items() if z!=ZERO}


def normal(W,I):
    yield I,Q(1)
    for J,L,e in xi(I):
        yield J,-e*W[L]
        yield L,-e*W[J]
    yield (),pf(W,I)


def plus(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)


def catloc(b,t,s,phase):
    return {0:(t,Q(0)),(1<<b)-1:cphase((s,Q(0)),phase)}


def locals_product(b,vs):
    out={0:ONE}
    for j,v in enumerate(vs):
        out={x+(y<<(b*j)):plus(a,z) for x,a in out.items() for y,z in v.items()}
    return out


def gram(m,n):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*n)] for row in m]


def components(mat):
    unseen=set(range(len(mat)))
    while unseen:
        H={min(unseen)}
        fresh=set(H)
        while fresh:
            fresh={j for i in fresh for j,a in enumerate(mat[i]) if a} - H
            H |= fresh
        yield sorted(H)
        unseen-=H


spectra=0
for b in (4,6,8):
    for t,s in [(Q(1),Q(0)),(Q(5,13),Q(12,13)),(Q(3,5),Q(4,5)),(Q(4,5),Q(3,5))]:
        v=catloc(b,t,s,0)
        P=list(combinations(range(2*b),2))
        W={I:expectation(v,I) for I in P}
        C={I:expectation(v,I)-pf(W,I) for I in combinations(range(2*b),4)}
        def Q4(I,J):
            z=I+J
            if len(set(z))!=4:
                return 0
            return (-1)**sum(a>c for i,a in enumerate(z) for c in z[i+1:])*C[tuple(sorted(z))]
        M=[[Q4(I,J) for J in P] for I in P]
        a=2*t*s
        if not a:
            assert not any(x for row in M for x in row)
        else:
            ccs=list(components(M))
            assert len(ccs)==(7 if b==4 else 1+b*(b-1))
            for S in ccs:
                N=[[M[i][j] for j in S] for i in S]
                within=any(P[i][0]//2==P[i][1]//2 for i in S)
                if within:
                    assert len(S)==b
                    vals=[(b-1)*a*a]+[-a*a]*(b-1)
                elif b==4:
                    assert len(S)==4
                    vals=[a*a+2*a,-a*a,-a*a,a*a-2*a]
                else:
                    assert len(S)==2
                    vals=[a*a,-a*a]
                assert len(vals)==len(S) and min(map(abs,vals))==a*a
                T=[[Q(i==j) for j in range(len(S))] for i in range(len(S))]
                for n in range(1,len(S)+1):
                    T=gram(T,N)
                    assert sum(T[i][i] for i in range(len(S)))==sum(x**n for x in vals)
        spectra+=1


def local_state(b,seed):
    rng=Random(seed)
    even=[x for x in range(1<<b) if x.bit_count()%2==0]
    z=[Q(rng.randrange(-5,6),19) for _ in range(2*len(even)-1)]
    r=sum(t*t for t in z)
    w=[(1-r)/(1+r)]+[2*t/(1+r) for t in z]
    return {x:(w[2*i],w[2*i+1]) for i,x in enumerate(even)}


def contract_local(v,b,j,w):
    ans={}
    L=(1<<(b*j))-1
    U=(1<<b)-1
    for x,(a,h) in w.items():
        y=(x&L)|((x>>(b*(j+1)))<<(b*j))
        c,d=v.get((x>>(b*j))&U,ZERO)
        add_at(ans,y,(a*c+h*d,h*c-a*d))
    return {x:z for x,z in ans.items() if z!=ZERO}


def project_local(v,b,j,w):
    q=contract_local(v,b,j,w)
    out={}
    L=(1<<(b*j))-1
    for x,z in q.items():
        for y,u in v.items():
            a=(x&L)|((x&~L)<<b)|(y<<(b*j))
            out[a]=plus(z,u)
    return {x:z for x,z in out.items() if z!=ZERO}


rng=Random(1804)
sector_counts=Counter()
for b,k in ((3,4),(4,3)):
    vs=[local_state(b,290+j) if k==3 else catloc(b,Q(3,5),Q(4,5),j) for j in range(k)]
    # Odd-length cats mix parity, so use arbitrary definite-even states instead.
    if b%2:
        vs=[local_state(b,390+j) for j in range(k)]
    v=locals_product(b,vs)
    n=2*b*k
    assert inner(v,v)==ONE
    W={I:expectation(v,I) for I in combinations(range(n),2)}
    for size in (2,4):
        by_type=defaultdict(list)
        for I in combinations(range(n),size):
            p=tuple(sorted(Counter(i//(2*b) for i in I).values()))
            by_type[p].append(I)
        for p,inds in by_type.items():
            for I in rng.sample(inds,min(len(inds),4)):
                mean=expectation(v,I)-(pf(W,I) if size==4 else 0)
                L=list(normal(W,I)) if size==4 else [(I,Q(1))]
                w=linear(L+[((),-mean)],v)
                S={i//(2*b) for i in I}
                for j in range(k):
                    if j in S:
                        assert not contract_local(vs[j],b,j,w)
                    else:
                        assert project_local(vs[j],b,j,w)==w
                sector_counts[p]+=1


def joint(v,w):
    p=abs2(inner(v,w))
    a=inner(v,v)[0]
    b=inner(w,w)[0]
    assert a==b==1
    return p


tested=0
witnesses=0
for trial in range(6):
    b,k=3,2
    u=locals_product(b,[local_state(b,510+trial),local_state(b,515+trial)])
    v=locals_product(b,[local_state(b,498+trial),local_state(b,490+trial)])
    for _ in range(3):
        a,c=rng.sample(range(2*b*k),2)
        v=spin(v,a,c,Q(3,5),Q(4,5))
    p=joint(u,v)
    n=2*b*k
    P=list(combinations(range(n),2))
    G={J:expectation(u,J) for J in P}
    H={J:expectation(v,J) for J in P}
    W={J:(G[J]+H[J])/2 for J in P}
    for I in rng.sample(list(combinations(range(n),4)),18):
        eu=inner(u,linear(normal(W,I),u))[0]
        ev=inner(v,linear(normal(W,I),v))[0]
        tu=expectation(u,I)-pf(G,I)
        tv=expectation(v,I)-pf(H,I)
        assert eu-ev==tu-tv
        assert eu==tu+pf({J:G[J]-W[J] for J in P},I)
        U=linear(list(normal(W,I))+[((),-eu)],u)
        V=linear(list(normal(W,I))+[((),-ev)],v)
        su=inner(U,U)[0]
        sv=inner(V,V)[0]
        assert p*(eu-ev)**2<=2*(1-p)*(su+sv)
        witnesses+=1
    diff={J:G[J]-H[J] for J in P}
    g2=sum(z*z for z in diff.values())
    assert p*g2<=4*(1-p)*(4*comb(4*b,2))
    tested+=1
print("PASS: exact cat pair spectra",spectra)
print("PASS: touched-block sectors",sum(sector_counts.values()),sorted(sector_counts))
print("PASS: transported midpoint witness identities",tested,witnesses)
