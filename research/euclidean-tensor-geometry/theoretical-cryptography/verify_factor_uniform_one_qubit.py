#!/usr/bin/env python3
"""Exhaustive small one-output flat codes, exact path contraction on physical records."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Do not run with -O")

# Z[zeta_8], using zeta_8^4=-1; all state vectors have a common global normalization.
z0=(0,0,0,0); one=(1,0,0,0)
def ze(a):
    v=[0]*4;v[a%4]=1 if (a%8)<4 else -1
    return tuple(v)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def times(a,k): return tuple(k*x for x in a)
def mul(a,b):
    c=[0]*4
    for i,j in product(range(4),repeat=2):
        c[(i+j)%4]+=a[i]*b[j]*(1 if i+j<4 else -1)
    return tuple(c)
def co(a): return (a[0],-a[3],-a[2],-a[1])
def ns(a): return mul(a,co(a))
def total(a):
    r=z0
    for x in a: r=add(r,x)
    return r
def sign_real(u):
    a,b,c,d=u
    assert c==0 and d==-b # a+b sqrt(2)
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    return ((a>0)-(a<0))*((a*a>2*b*b)-(a*a<2*b*b))
def pa(x): return x.bit_count()&1
def sgn(x): return 1-2*pa(x)


from itertools import combinations
from collections import Counter

def dot(x,y):return pa(x&y)
def rank(L):
    P={}
    for x in L:
        while x:
            p=x.bit_length()
            if p in P:x^=P[p]
            else:P[p]=x;break
    return len(P)
def mv(L,x):return sum(dot(a,x)<<i for i,a in enumerate(L))
def tr(L,r):return [sum((u>>i&1)<<j for j,u in enumerate(L)) for i in range(r)]
def emb(L,x):return mv(L,x)
def vp(n,r):
    # RREF row-basis enumeration expressed as physical coordinate rows.
    for p in combinations(range(n),r):
        S=[q for q in range(n) if q not in p]
        for a in product(*(range(1<<sum(k<q for k in p)) for q in S)):
            z=[0]*n
            for i,q in enumerate(p):z[q]=1<<i
            for q,x in zip(S,a):z[q]=x
            yield z,p
def matrices(r):
    R=list(combinations(range(r),2))+[(i,i) for i in range(r)]
    for c in range(1<<len(R)):
        B=[0]*r
        for k,(i,j) in enumerate(R):
            if c>>k&1:
                B[i]^=1<<j
                if i!=j:B[j]^=1<<i
        yield B
def ends(B):
    n=len(B)
    if n<2:return tuple(range(n))
    deg=[(a&~(1<<i)).bit_count() for i,a in enumerate(B)]
    if sorted(deg)!=[1,1]+[2]*(n-2):return ()
    e=tuple(i for i,t in enumerate(deg) if t==1)
    seen=1<<e[0]
    while True:
        w=seen
        for i,a in enumerate(B):
            if seen>>i&1:w|=a
        if seen==w:return e if seen==(1<<n)-1 else ()
        seen=w

def uniform_checkpoint(n,r,U,B,w,h):
    T=tr(U,r)
    return not any(mv(T,z)==mv(B,a) and dot(w,z)==dot(h,a)
                   for a in range(1,1<<r) for z in range(1<<n)
                   if not z&~emb(U,a))
def criterion(r,U,B,w,h):
    return r==0 or (all(u.bit_count()<=1 and not (u and w>>i&1) for i,u in enumerate(U))
                    and h in {1<<i for i in ends(B)})
counts=Counter(); successes=Counter()
for n in range(1,5):
    for r in range(n):
        for U,piv in vp(n,r):
            W=[w for w in range(1,1<<n) if not any(w>>i&1 for i in piv)]
            for B in matrices(r):
                for w,h in product(W,range(1<<r)):
                    q=uniform_checkpoint(n,r,U,B,w,h)
                    assert q==criterion(r,U,B,w,h)
                    counts[n]+=1;successes[n]+=q
assert list(counts.values())==[1,15,315,11475]
print("PASS complete isotropic cases n=1..4:",list(counts.values()),"uniform:",list(successes.values()))

extra_cases=0
for U in ([1,2,4,8,15],[1,2,4,8,15,15],[1,2,4,8,15,0],[1,2,4,8,1,15,0]):
    n=len(U);r=4;B=[2,5,10,4]
    for w,h in product(range(1,1<<(n-r)),range(1<<r)):
        assert not uniform_checkpoint(n,r,U,B,w<<r,h)
        extra_cases+=1
print("PASS extra all-ones rank-four relief cannot preserve one logical qubit:",extra_cases)

def basis(V):
    S={0};T=[]
    for x in V:
        if x not in S:T.append(x);S|={x^q for q in S}
    return T
def gp(P,Q):
    e,x,z=P;f,y,t=Q
    return ((e+f+4*dot(z,y))%8,x^y,z^t)
def op(P,v):
    e,x,z=P
    return [mul(ze(e+4*dot(j^x,z)),v[j^x]) for j in range(len(v))]
def enum(G):
    out=[(0,0,0)]
    for P in G:out+=[gp(q,P) for q in out]
    return out
def cutvec(G,v):
    W=[z0]*len(v)
    for P in enum(G):W=[add(a,b) for a,b in zip(W,op(P,v))]
    return W

rng=Random(136129)
replays=0
for m,r in [(2,1),(4,0),(4,2),(5,4),(6,5),(7,5),(8,6),(8,7)]:
    for rep in range(4):
        U=[1<<i for i in range(r)]+[0]+[rng.randrange(r+1) for _ in range(m-r-1)]
        for j in range(r+1,m):
            t=U[j];U[j]=0 if t==r else 1<<t
        w=(1<<r)|sum(rng.getrandbits(1)<<j for j in range(r+1,m) if not U[j])
        d=rng.randrange(1<<m);T=tr(U,r)
        B=[(0 if i==0 else 1<<(i-1))|(0 if i==r-1 else 1<<(i+1))|(rng.getrandbits(1)<<i)
           for i in range(r)]
        c=(1 if r else 0); H=[]
        Zbits=basis([z for z in range(1<<m) if mv(T,z)==0 and dot(w,z)==0])
        for z in Zbits:H.append((4*dot(z,d),0,z))
        assert len(Zbits)==m-r-1
        sites=[rng.randrange(1,8,2) for _ in range(m)]
        v=[ze(sum(s for j,s in enumerate(sites) if x>>j&1)) for x in range(1<<m)]
        eta=[]
        for i in range(r):
            z=B[i]|(((c>>i)&1)<<r)
            sign=rng.getrandbits(1)
            H.append((2*(B[i]>>i&1)+4*sign,emb(U,1<<i),z))
            eta.append((B[i]>>i&1,sign^dot(d,z)))
        P=cutvec(H,v)
        assert total(map(ns,P))==times(one,1<<(2*m-1))
        tail=[];pred=[z0]*(1<<m)
        for b in (0,1):
            x0=d^(w if b else 0)
            # Sum only a two-state path recurrence.
            edge=[(B[i]>>(i+1))&1 for i in range(max(0,r-1))]
            unary=[]
            for i,(dia,sign) in enumerate(eta):
                unary.append([ze(sum(t*((x0>>j&1)^a) for j,t in enumerate(sites) if U[j]==1<<i)
                                 -2*dia*a-4*(sign^(((c>>i)&1)*b))*a)
                              for a in (0,1)])
            base=ze(sum(t*((x0>>j)&1) for j,t in enumerate(sites) if U[j]==0))
            if not r:q=base
            else:
                u=unary[0]
                for i,J in enumerate(unary[1:]):
                    u=[mul(J[a],add(u[0],times(u[1],1-2*a*edge[i]))) for a in (0,1)]
                q=mul(base,add(*u))
            tail.append(q)
            for a in range(1<<r):
                D=sum((2*dia+4*(sign^(((c>>i)&1)*b)))*((a>>i)&1)
                       for i,(dia,sign) in enumerate(eta))
                D+=4*sum(((a>>i)&1)*((a>>(i+1))&1) for i in range(max(0,r-1)))
                pred[x0^emb(U,a)]=times(mul(q,ze(D)),1<<(m-r-1))
        assert total(map(ns,tail))==times(one,1<<(r+1))
        assert P==pred
        replays+=1
print("PASS exact full projected vectors and normalized one-qubit tails:",replays)

def can_control(P,j,k):
    e,x,z=P
    if x>>j&1:x^=1<<k
    if z>>k&1:z^=1<<j
    return e,x,z

clean_count=[0,0,0]
for case in range(20):
    m,a=3+case%2,2
    n=m+a
    full=bool(case&1)
    if full:
        G=[(4*rng.getrandbits(1),0,1<<i) for i in range(m)]
        G.append((4*rng.getrandbits(1),1<<m,0))
        requested=[(0,1<<(m+1),0),(0,0,1<<(m+1))]
    else:
        G=[(4*rng.getrandbits(1),(1<<i)|(rng.randrange(4)<<m),
              (1<<(i-1))|(0 if i==m-1 else 1<<(i+1))) for i in range(1,m)]
        G += [(4*rng.getrandbits(1),1<<j,0) for j in (m,m+1)]
        requested=[(0,1|(rng.randrange(4)<<m),2),(0,rng.randrange(4)<<m,1)]
    for _ in range(4):
        ca,da=rng.randrange(m,n),rng.randrange(m)
        G=[can_control(P,ca,da) for P in G]
        requested=[can_control(P,ca,da) for P in requested]
    phase=[rng.randrange(1,8,2) for _ in range(m)]
    data=[ze(sum(t for i,t in enumerate(phase) if x>>i&1)) for x in range(1<<m)]
    original=data+[z0]*((1<<n)-(1<<m))
    V=cutvec(G,original)
    assert total(map(ns,V))==times(one,1<<(n-1+m))
    K=[k for k in enum(G) if not k[1]>>m]
    assert len(K)==1<<(m if full else m-1)
    removed=[(e,x,z&((1<<m)-1)) for e,x,z in K]
    for P in requested:
        direct=total(mul(co(x),y) for x,y in zip(original,op(P,V)))
        opts=[g for g in enum(G) if g[1]>>m==P[1]>>m]
        if not opts:
            assert direct==z0
            clean_count[0]+=1
            continue
        S=gp(P,opts[0]);assert not S[1]>>m
        S=(S[0],S[1],S[2]&((1<<m)-1))
        calc=z0
        for k in removed:
            calc=add(calc,total(mul(co(x),y) for x,y in zip(data,op(gp(S,k),data))))
        assert direct==calc
        clean_count[1+full]+=1
assert clean_count==[10,20,10]
print("PASS clean cosets: absent / one qubit / fully diagonal:",*clean_count)
