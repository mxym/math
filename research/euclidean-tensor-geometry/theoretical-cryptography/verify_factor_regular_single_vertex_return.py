#!/usr/bin/env python3
"""Integer graph and moment checks for localized quantum return.

The numerical response checks are diagnostics. The uniform Bessel/oscillatory
integral estimates in the accompanying proof establish the asymptotic gap.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, pi, sqrt
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

def gate_column(g,z,cat):
    typ,*args=g
    if typ=="h":
        i=args[0]
        bit=(z>>i)&1
        return [(z&~(1<<i),1),(z|(1<<i),(-1)**bit)]
    s=1
    if typ=="x":
        z^=1<<args[0]
    elif typ=="cx":
        c,o=args
        if (z>>c)&1:
            z^=1<<o
    elif typ=="ccx":
        a,b,o=args
        if ((z>>a)&(z>>b)&1):
            z^=1<<o
    elif typ=="nz":
        s=1 if (z>>args[0])&1 else -1
    else:
        raise ValueError(g)
    return [(w,s*t) for w,t in gate_column(("h",cat),z,cat)]

def prep(n,C,out,bias):
    if not bias:
        return n,list(C),out
    a,b,o,work=range(n,n+4)
    return n+4,list(C)+[
        ("h",a),("h",b),("x",o),
        ("x",a),("x",b),("x",out),
        ("ccx",a,b,work),("ccx",work,out,o),("ccx",a,b,work),
        ("x",out),("x",b),("x",a)],o

def circuit_prob(n,C,out):
    state={0:1}
    for g in C:
        accum=defaultdict(int)
        for z,a in state.items():
            for v,b in gate_column(g,z,n):
                accum[v]+=a*b
        state={z:a for z,a in accum.items() if a}
    assert sum(a*a for a in state.values())==2**len(C)
    return Q(sum(a*a for z,a in state.items() if (z>>out)&1),2**len(C))

def construct(n,C,out):
    gates=[("h",i) for i in range(n+1) for _ in range(2)]
    gates+=C+[("nz",out),("h",n)]+C[::-1]
    while len(gates)&(len(gates)-1):
        gates.extend([("h",n),("h",n)])
    T=len(gates)
    assert T>=4 and T%4==0
    K=1<<(n+1)
    def signed(p):
        t,z=divmod(p,K)
        # The examples use only involutory gates with symmetric coefficients.
        return [(((t+e)%T)*K+v,s)
                for e,g in ((1,gates[t]),(-1,gates[(t-1)%T]))
                for v,s in gate_column(g,z,n)]
    def su(p):
        x,d,c=p//4,(p>>1)&1,p&1
        return [(4*y+2*(d^(s<0))+c,1) for y,s in signed(x)]+[
            (4*x+2*d+(c^1),1),(4*x+2*(d^1)+(c^1),1)]
    def twin(p):
        return [(2*y+f,1) for y,_ in su(p//2) for f in range(2)]
    return T,K,signed,su,twin

def validate(adj,N,d,color,connected):
    data=[]
    for p in range(N):
        adjp=adj(p)
        assert len(adjp)==len(set(q for q,_ in adjp))==d
        assert all(0<=q<N and q!=p and color(q)!=color(p) and abs(s)==1 for q,s in adjp)
        data.append(dict(adjp))
    assert all(p in data[q] and data[q][p]==s
               for p,pairs in enumerate(data) for q,s in pairs.items())
    if connected:
        seen={0}
        pending=[0]
        for p in pending:
            for q in data[p]:
                if q not in seen:
                    seen.add(q)
                    pending.append(q)
        assert len(seen)==N
    return data

def signed_ring(T,twist):
    return [{(i+1)%T:twist if i==T-1 else 1,
             (i-1)%T:twist if i==0 else 1} for i in range(T)]

def moments(adj,limit):
    state={0:1}
    ans=[1]
    for m in range(1,limit+1):
        upd=defaultdict(int)
        for p,x in state.items():
            for q,a in adj[p].items():
                upd[q]+=x*a
        state={p:v for p,v in upd.items() if v}
        ans.append(state.get(0,0))
    return ans

def check(n,C,o,bias):
    p=circuit_prob(n,C,o)
    n,C,o=prep(n,C,o,bias)
    r=circuit_prob(n,C,o)
    assert r==(Q(3,4)+p/4 if bias else p)
    T,K,A,S,B=construct(n,C,o)
    av=validate(A,T*K,4,lambda p:p//K%2,True)
    sv=validate(S,4*T*K,6,lambda p:(p//(4*K)+p%2)%2,True)
    bv=validate(B,8*T*K,12,lambda p:(p//(8*K)+p//2%2)%2,True)
    # Cross the nontrivial clock wrap in at least some of the tests.
    limit=T+4 if T<=32 else 22
    ma=moments(av,limit)
    mab=moments([{q:1 for q in a} for a in av],limit)
    ms=moments(sv,limit)
    mb=moments(bv,limit)
    g=[moments(signed_ring(T,s),limit) for s in (1,-1)]
    for m in range(limit+1):
        if m&1:
            assert ma[m]==ms[m]==mb[m]==g[0][m]==g[1][m]==0
        else:
            assert ma[m]==2**(m//2)*(r*g[0][m]+(1-r)*g[1][m])
        plus=sum(comb(m,j)*2**j*mab[m-j] for j in range(0,m+1,2))
        assert ms[m]==Q(plus+ma[m],2)
        assert mb[m]==(2**(m-1)*ms[m] if m else 1)
    return T,limit+1

rng=Random(317829)
fixtures=[
    (1,[],0,False),
    (1,[("x",0)],0,False),
    (1,[("h",0)],0,False),
    (1,[("h",0)],0,True),
    (2,[("x",0),("h",1),("cx",0,1),("h",1)],1,False),
    (3,[("h",0),("h",1),("ccx",0,1,2),("h",2)],2,False)]
choices=[("h",0),("h",1),("h",2),("x",0),("cx",0,1),
         ("ccx",0,1,2),("ccx",1,2,0)]
for _ in range(8):
    fixtures.append((3,[rng.choice(choices) for _ in range(5)],rng.randrange(3),False))
cnt=0
wrap=0
for n,C,o,bias in fixtures:
    T,v=check(n,C,o,bias)
    cnt+=v
    wrap+=int(v>T)

def finite_response(T):
    spacing=pi/2
    k=round(T/(2*sqrt(2)*spacing)-0.5)
    tau=(k+0.5)*spacing
    s=2*sqrt(2)*tau
    if T<128:
        assert tau>0
    assert abs(s-T)<3
    # Clock pairing: each contribution is real.
    gp=sum(cos(s*cos(2*pi*j/T)) for j in range(T))/T
    gm=sum(cos(s*cos((2*j+1)*pi/T)) for j in range(T))/T
    return (gp-gm),(gp+gm)/2,tau

num=0
for j in range(6,17):
    T=1<<j
    d,m,tau=finite_response(T)
    assert 1.1 < d*T**(1/3) < 2.55
    assert sqrt(T)*abs(m)<2.0
    assert abs(cos(2*tau))<1e-10
    if abs(m)<d/8:
        for p0,p1 in ((0,1/3),(1/3,2/3),(2/3,1)):
            r0=(3+p0)/4
            r1=(3+p1)/4
            v0=(m+(r0-0.5)*d)/2
            v1=(m+(r1-0.5)*d)/2
            assert v0>=d/16
            assert v1**2-v0**2>=(p1-p0)*d*d/64
    num+=1

assert wrap>0
print("PASS",len(fixtures),"connected 4-/6-/12-regular triples;",cnt,
      "exact integer clock moment identities;",wrap,
      "tests crossing clock wrap;",num,"finite response diagnostics")
