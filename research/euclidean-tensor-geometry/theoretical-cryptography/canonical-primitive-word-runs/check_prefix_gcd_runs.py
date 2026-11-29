"""Exact rational checks of the prefix residue gcd normal form."""
from fractions import Fraction as F
from itertools import product
from random import Random

def trim(f):
    f=list(f)
    while f and not f[-1]:f.pop()
    return tuple(f)
def divide(f,g):
    w=list(f); n=len(g)-1
    q=[F(0)]*max(0,len(f)-n)
    for i in range(len(q)-1,-1,-1):
        a=q[i]=w[i+n]/g[n]
        if a:
            for j,c in enumerate(g):w[i+j]-=a*c
    return trim(q),trim(w)
def gcd(f,g):
    while g:f,g=g,divide(f,g)[1]
    return tuple(x/f[-1] for x in f) if f else ()
def primitive(w):
    return next(w[:n] for n in range(1,len(w)+1) if len(w)%n==0 and w==w[:n]*(len(w)//n))
def multiply(P,Q):
    R={}
    for x,a in P.items():
        for y,b in Q.items():R[x+y]=R.get(x+y,F(0))+a*b
    return {x:c for x,c in R.items() if c}
def embed(u,f):
    return {u*i:F(c) for i,c in enumerate(f) if c}
def slices(P,u):
    out={}
    for w,c in P.items():
        s=0
        while w.startswith(u,s*len(u)):s+=1
        z=w[s*len(u):]
        if z not in out:out[z]={}
        out[z][s]=c
    return {z:tuple(t.get(i,F(0)) for i in range(1+max(t))) for z,t in out.items()}
def normal(P,positive):
    P=dict(P); R=[]; loops=0
    while P!={"":F(1)}:
        best=max(map(len,P))
        ww=[x for x in P if len(x)==best]
        if len(ww)!=1:return None
        W=ww[0]
        opts=[]
        for j in range(1,len(W)+1):
            u=W[:j]
            if primitive(u)!=u:continue
            S=slices(P,u)
            allp=list(S.values()); g=allp[0]
            for s in allp[1:]:
                g=gcd(g,s)
                if len(g)==1:break
            if len(g)>1:opts.append((u,tuple(x/g[0] for x in g),S))
        if not opts:return None
        assert len(opts)==1
        u,g,S=opts[0]
        Q={}
        for z,f in S.items():
            q,r=divide(f,g)
            assert not r
            for j,c in enumerate(q):
                if c:Q[u*j+z]=c
        if positive and (any(c<0 for c in g) or any(c<0 for c in Q.values())):return None
        if positive:assert set(Q)<=set(P)
        else:assert all(any(z.endswith(w) for z in P) for w in Q)
        assert max(map(len,Q))<best
        assert multiply(embed(u,g),Q)==P
        R.append((u,g)); P=Q; loops+=1
    return tuple(R),loops
def build(orig):
    P={"":F(1)}; R=[]
    for w,f in orig:
        P=multiply(P,embed(w,f))
        u=primitive(w); d=len(w)//len(u)
        f=tuple(F(a) for a in f)
        fs=[F(0)]*(d*(len(f)-1)+1)
        for i,c in enumerate(f):fs[i*d]=c
        g=tuple(fs)
        if R and R[-1][0]==u:
            h=[F(0)]*(len(R[-1][1])+len(g)-1)
            for i,a in enumerate(R[-1][1]):
                for j,b in enumerate(g):h[i+j]+=a*b
            R[-1]=(u,tuple(h))
        else:R.append((u,g))
    return P,tuple(R)

words=["".join(w) for L in range(1,4) for w in product("ab",repeat=L)]
exact=0; weighted=0; signed=0; blocks=0
for k in range(4):
    for xs in product(words,repeat=k):
        P,R=build(tuple((x,(1,1)) for x in xs))
        assert normal(P,True)==(R,len(R))
        exact+=1; blocks+=len(R)
rng=Random(712)
for _ in range(240):
    fs=tuple((rng.choice(words),(1,F(rng.randrange(1,9),rng.randrange(1,7)),0,F(rng.randrange(1,20),17))) for _ in range(5))
    P,R=build(fs)
    assert normal(P,True)==(R,len(R)); weighted+=1
    fs=tuple((w,(1,-f[1],f[-1])) for w,f in fs)
    P,R=build(fs)
    assert normal(P,False)==(R,len(R)); signed+=1

# A non-decodable word set and a rational block whose two Bernoulli odds
# are the conjugates 2±sqrt(2).
P,R=build((("ab",(1,4,2)),("a",(1,1)),("b",(1,3))))
assert normal(P,True)==(R,3)
# Same positive P has a normalized word-run decomposition with a signed
# second stage; positivity is essential to accepting it as a law.
P={"":F(1),"aaa":F(1),"b":F(1),"ab":F(1)}
assert normal(P,True) is None
# A cofactor term can be missing from the input support itself for signed inputs.
P=multiply(embed('a',(1,-1)),{'':F(1),'a':F(1),'aa':F(1),'b':F(1)})
S=slices(P,'a'); G=gcd(S[''],S['b']);
assert set(P)=={'','aaa','b','ab'} and divide(S[''],G)[0][1]!=0 and 'a' not in P
# An arbitrary positive polynomial may have no word-factor decomposition.
P={"":F(1),"a":F(1),"b":F(1)}
assert normal(P,True) is None
print("fair panels / rational weighted panels / signed panels / fair runs:",exact,weighted,signed,blocks)
print("non-code conjugacy panel / exact non-law rejections / signed support growth:",1,2,1)
