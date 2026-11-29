"""Exact deterministic Schur sampler and support-level calibration checks."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from random import Random

if not __debug__:
    raise RuntimeError("normal Python3 required")

def parity(a):
    return a.bit_count() & 1

def sub(A):
    s=A
    while True:
        yield s
        if not s: break
        s=(s-1)&A

def lin_rank(cols):
    b={}
    for c in cols:
        while c and c.bit_length() in b:
            c^=b[c.bit_length()]
        if c: b[c.bit_length()]=c
    return len(b)

def expand(basis):
    v=[0]
    for a in basis:
        v += [x^a for x in v]
    return v

def pair_products(V):
    return {a&b for i,a in enumerate(V) for b in V[i:] if a&b}

def select(n,P):
    remaining=P.copy()
    out=[]
    for_step=(1<<n)-1
    while remaining:
        future=for_step
        a=0
        for i in range(n):
            bit=1<<i
            future ^= bit
            # Characters with a remaining free bit have equal score
            # under either choice. Among the rest, explicitly count.
            score0=score1=0
            for p in remaining:
                if p & future:
                    continue
                q=parity(p&a)
                score0+=q
                score1+=q^bool(p&bit)
            if score1>score0:
                a ^= bit
        nxt={p for p in remaining if not parity(p&a)}
        assert 2*len(nxt)<=len(remaining)
        remaining=nxt
        out.append(a)
    assert lin_rank(out)==len(out)
    return out

def rng_isotropic(rng,n,r):
    L=[]
    while len(L)<r:
        x,z=rng.randrange(1<<n),rng.randrange(1<<n)
        if all(not parity((x&b)^(z&a)) for a,b in L):
            if lin_rank([a|(b<<n) for a,b in L]+[x|(z<<n)])>len(L):
                L.append((x,z))
    return L

def word_list(L):
    q=[(0,0)]
    for a,b in L:
        q += [(x^a,z^b) for x,z in q]
    return q

def choices(nn,A,rows):
    U=[x for x,z in rows if z==0 and x&~A==0]
    V=sorted(v for v in sub(A) if all(not parity(v&u) for u in U))
    rho=A.bit_count()-lin_rank(U)
    assert len(V)==1<<rho
    P=pair_products(V)
    sample=select(nn,P)
    assert len(sample)<=2*rho
    assert all(a&~A==0 for a in sample)
    return rho,P,expand(sample)

def flavors(words, axes):
    return {z for x,z in words if z and x==(axes&z)}

rng=Random(812616)
singles=pairs=cases=0
promises=above=0
for n in range(2,8):
    full=(1<<n)-1
    for run in range(36):
        r=n-1 if run<26 else rng.randrange(n+1)
        W=word_list(rng_isotropic(rng,n,r))
        viable=sorted({z for x,z in W[1:] if not x&~z})
        A=rng.randrange(1<<n)
        I=full^A
        rho,P,K=choices(n,A,W)
        S2={z^w for z in P|{0} for w in P|{0}}-{0}
        b2=select(n,S2)
        assert len(b2)<=4*rho
        K2=expand(b2)
        for t in sub(I):
            direct=[flavors(W,s|t) for s in sub(A)]
            thin=[flavors(W,s|t) for s in K]
            thin2=[flavors(W,s|t) for s in K2]
            for b in viable:
                assert sum(b in d for d in direct)*len(K)==(
                    sum(b in d for d in thin)*len(direct))
                singles+=1
            for b,c in list(combinations(viable,2))[:12]:
                assert sum(b in d and c in d for d in direct)*len(K2)==(
                    sum(b in d and c in d for d in thin2)*len(direct))
                pairs+=1
        cases+=1
        if r!=n-1:
            continue
        U=[x for x,z in W if z==0]
        mass={b:F(1,1<<(b.bit_count()-lin_rank([x for x in U if not x&~b])))
              for b in viable}
        nu=sum(mass.values(),F(0))
        for d in [2,4,5]:
            low={b for b in viable if mass[b]>=F(1,1<<d)}
            A=0
            for b in low: A |= b
            m=sum((mass[b] for b in low),F(0))
            if m<1 and nu-m<(1-m)/16:
                _,P,K=choices(n,A,W)
                assert any(all(not flavors(W,s|t) for t in sub(full^A))
                           for s in K)
                promises+=1
                above+=nu>F(1,16)

# Full quadratic-span examples, independent coordinate expansion.
square=[]
for rho in range(2,9):
    cols=[1<<i for i in range(rho)]+[(1<<i)|(1<<j)
          for i,j in combinations(range(rho),2)]
    vals=[sum(parity(a&c)<<i for i,c in enumerate(cols))
          for a in range(1<<rho)]
    P=pair_products(vals)
    rs=lin_rank(list(P))
    assert rs==rho*(rho+1)//2
    aa=select(len(cols),P)
    assert len(aa)<=2*rho
    assert all(any(parity(a&b) for a in aa) for b in P)
    square.append((rho,rs,len(aa)))

print("spaces:",cases,"fixed-outside single tests:",singles,
      "pair tests:",pairs)
print("quantitative promise tests:",promises,"above 1/16:",above)
print("quadratic span and sampler dimensions:",square)
print("Schur-character sampling: exact checks pass")
