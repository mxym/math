#!/usr/bin/env python3
"""Exact tilted Bell character, fixed-record swap and compressed decoder identities."""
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

def evolve(v,L,inverse=False):
    v=list(v)
    for g,j,k in (reversed(L) if inverse else L):
        a=1<<j;b=1<<k
        if g=="S": v=[mul(t,ze(-2 if inverse else 2)) if s&a else t for s,t in enumerate(v)]
        elif g=="C": v=[v[s^(b if s&a else 0)] for s in range(len(v))]
        elif g=="H":
            for s in range(len(v)):
                if not s&a:
                    w,t=v[s],v[s|a];v[s],v[s|a]=add(w,t),add(w,times(t,-1))
        else: raise ValueError(g)
    return v
def bell_label(x,z,L):
    for g,j,k in L:
        a=1<<j;b=1<<k
        if g=="S":
            if not x&a:z^=a
        elif g=="C":
            if x&a:x^=b
            if z&b:z^=a
        elif g=="H":
            if bool(x&a)!=bool(z&a):x^=a;z^=a
        else: raise ValueError(g)
    return x,z
def rank(V):
    P={}
    for x in V:
        while x:
            p=x.bit_length()
            if p in P: x^=P[p]
            else: P[p]=x;break
    return len(P)


rng=Random(2416788)
def monphase(n):
    N=1<<n
    A=[(rng.randrange(8),u) for u in range(1,N) if u.bit_count()<=3]
    return [sum(k<<(u.bit_count()-1) for k,u in A if s&u==u)%8 for s in range(N)]
def tape(n,l):
    return [(rng.choice("HSC"),j,(j+rng.randrange(1,n))%n) for j in (rng.randrange(n) for _ in range(l))]
def amp_bell(p):
    d=len(p)
    return [[total(times(ze(p[s]+p[s^x]),sgn(s&z)) for s in range(d))
             for z in range(d)] for x in range(d)]
def signed_P(L,i,d):
    """Infer the input Pauli C^dagger Z_i C from direct basis actions."""
    h=sum(g=="H" for g,j,k in L)
    def at(j):
        v=[z0]*d;v[j]=one
        a=evolve(v,L)
        a=evolve([times(w,sgn(i&y)) for y,w in enumerate(a)],L,inverse=True)
        s=[(k,w) for k,w in enumerate(a) if w!=z0]
        assert len(s)==1
        return s[0]
    x,w=at(0)
    e=next(j for j in range(8) if w==times(ze(j),1<<h))
    z=0
    for k in range(d.bit_length()-1):
        q,a=at(1<<k)
        assert q==x^(1<<k)
        if a==times(w,-1):z^=1<<k
        else:assert a==w
    return e,x,z

def signed_mask_P(v,basis):
    q=(0,0,0)
    for i,(phase,x,z) in enumerate(basis):
        if (v>>i)&1:
            q=(q[0]+phase+4*pa(q[2]&x),q[1]^x,q[2]^z)
    return q

stats=[0,0,0,0,0]
for _ in range(16):
    n=3+(_%2);d=1<<n;p=monphase(n);B=amp_bell(p)
    for __ in range(30):
        x,u,v,e=(rng.randrange(d) for _ in range(4))
        direct=total(times(mul(co(B[x^u][z^v]),B[x][z]),sgn(e&z)) for z in range(d))
        reduced=total(times(ze(p[s]+p[s^x]-p[s^e]-p[s^e^x^u]),sgn(v&(s^e))) for s in range(d))
        assert direct==times(reduced,d)
        stats[0]+=1
    L=tape(n,3*n)
    masks=[1<<i for i in range(n-1)] if _%3==0 else [1<<rng.randrange(n-1)]
    # M is the measured record, the last qubit is a possible swap cut.
    M=sum(masks);S=1<<(n-1);U=d-1-M-S
    bits=[s for s in range(d) if s&M==s]
    free=d//2 if _%4==1 else d
    B_cut=B
    if free!=d:
        B_free=amp_bell(p[:free])
        B_cut=[[B_free[x][z%free] if x<free else z0 for z in range(d)] for x in range(d)]
    state=evolve(list(map(ze,p[:free]))+[z0]*(d-free),L)
    norm=(free<<sum(g=="H" for g,j,k in L))**2
    PP={e:signed_P(L,e,d) for e in bits}
    for y in rng.sample(bits,min(3,len(bits))):
        X=[a for a in range(d) if a&S==a]
        W=[a for a in range(d) if a&U==a]
        direct_swap=total(ns(total(mul(state[y|a|b],co(state[y|c|b])) for b in W))
                          for a,c in product(X,repeat=2))
        total_tilt=z0
        for a,c in product(bits,repeat=2):
            e,x1,z1=PP[a];f,x2,z2=PP[c]
            constant=mul(ze(e+f),ze(4*pa((z1^z2)&x1)+4*pa((a^c)&y)))
            tilt=z0
            for x,z in product(range(d),repeat=2):
                u,v=bell_label(x,z,L)
                arg=(u&v&S)^(z2&x)^(z&x1)
                term=mul(co(B_cut[x^x1^x2][z^z1^z2]),B_cut[x][z])
                tilt=add(tilt,times(term,sgn(arg)))
            total_tilt=add(total_tilt,mul(constant,tilt))
        assert times(direct_swap,(len(bits)**2)*free**2*d)==times(total_tilt,norm)
        stats[1]+=1;stats[4]+=free!=d

    # Select one or more linear combinations, multiply by an inactive linear sign,
    # and choose a signed, nonlinear Pauli on the untouched wire.
    act=[rng.choice(bits[1:])]
    if len(bits)>=4: act.append(rng.choice([u for u in bits[1:] if u!=act[0]]))
    signmask=rng.choice(bits)
    def choose(u):
        a=u&1;b=u>>1&1
        return (a,b,sgn(u)*(1-2*a*b))
    def Ulabel(y):return sum(pa(a&y)<<i for i,a in enumerate(act))
    def Lop(e,x,z,v):
        return [mul(ze(e+4*pa((j^x)&z)),v[j^x]) for j in range(d)]
    def out(v,u):
        a,b,s=choose(u);return [times(t,s) for t in Lop(2*a*b,a*S,b*S,v)]
    direct=z0
    state=evolve(list(map(ze,p)),L)
    for y in bits:
        w=[t if j&M==y else z0 for j,t in enumerate(state)]
        direct=add(direct,times(total(mul(co(a),b) for a,b in zip(w,out(w,Ulabel(y)))),sgn(y&signmask)))

    # Compute reference coarsened formula using exact active input diagonal flag removal.
    def pull_output_B(u):
        a,b,s=choose(u)
        v0=[z0]*d;v0[0]=one
        K=evolve(out(evolve(v0,L),u),L,inverse=True)
        X=[i for i in range(d) if K[i]!=z0]
        assert len(X)==1;x=X[0];scale=1<<sum(g=="H" for g,j,k in L)
        E=next(j for j in range(8) if K[x]==times(ze(j),scale))
        z=0
        for i in range(n):
            v0=[z0]*d;v0[1<<i]=one
            K=evolve(out(evolve(v0,L),u),L,inverse=True)
            assert all(K[j]==z0 for j in range(d) if j!=(x^(1<<i)))
            if K[x^(1<<i)]==times(ze(E),-scale):z^=1<<i
            else:assert K[x^(1<<i)]==times(ze(E),scale)
        return E,x,z
    basis=[PP[t] for t in act]
    code=[u for u in range(1<<len(act)) if signed_mask_P(u,basis)[1]==0]
    reps=[]
    for u in range(1<<len(act)):
        if u not in {a^b for a,b in product(reps,code)}:reps.append(u)
    assert len(reps)*len(code)==(1<<len(act))
    stats[2]+=len(code)>1
    test=z0
    v=list(map(ze,p))
    for u in range(1<<len(act)):
        restrictions=[]
        for q in code:
            e,x,z=signed_mask_P(q,basis)
            assert not x and e%4==0
            restrictions.append((z,(e//4+pa(q&u))%2))
        w=[v[j] if all(pa(j&z)==b for z,b in restrictions) else z0 for j in range(d)]
        dw=add(z0,z0)
        for s in reps:
            e,x,z=signed_mask_P(s,basis)
            tmp=Lop(*pull_output_B(u),Lop(*PP[signmask],Lop(e,x,z,w)))
            dw=add(dw,times(total(mul(co(a),b) for a,b in zip(w,tmp)),sgn(u&s)))
        test=add(test,dw)
    assert times(test,1<<sum(g=="H" for g,j,k in L))==times(direct,len(reps))
    stats[3]+=1

assert stats[0]==480 and stats[1]>25 and stats[2]>0 and stats[3]==16 and stats[4]>0
print("PASS exact tilted characters / fixed-record cut swaps / nontrivial diagonal split / compressed decoder / clean input:",*stats)

def anf(f):
    q=list(f);n=len(f).bit_length()-1
    for j in range(n):
        for x in range(1<<n):
            if x>>j&1:q[x]^=q[x^(1<<j)]
    return q
def span(V):
    S={0}
    for v in V:S|={v^s for s in S}
    return S
def subbasis(V):
    B=[];S={0}
    for v in V:
        if v not in S:B.append(v);S|={v^s for s in S}
    return B
for case in range(26):
    N=32;f=[0]*N
    A=[m for m in range(N) if m.bit_count()<=(case%5)]
    for m in A:
        if not rng.getrandbits(1):continue
        for x in range(N):
            f[x]^=(x&m)==m
    V=[1,2,4,8,16]
    for j in (3,2,1): # highest possible derivative degree is 3
        M=[sum(a<<k for k,a in enumerate(anf([f[x]^f[x^v] for x in range(N)]))
               if k.bit_count()==j) for v in V]
        U=[]
        for s in range(1<<len(V)):
            a=b=0
            for k,v in enumerate(V):
                if s>>k&1:a^=v;b^=M[k]
            if not b:U.append(a)
        V=subbasis(U)
    truth={v for v in range(N) if len({f[x]^f[x^v] for x in range(N)})==1}
    assert span(V)==truth
print("PASS 26 nonlinear-quotient spaces against all translations")
