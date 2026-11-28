#!/usr/bin/env python3
"""Finite exact checks for prefix completion, signed transport and fair fibers."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random
from functools import reduce
from operator import xor
from verify_factor_weighted_quadratic_phase import Z, I, plus, mul, norm2, sub, scale

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

ROOTS=(I,(F(0),F(1)),(-F(1),F(0)),(F(0),-F(1)))
def low(k): return (1<<k)-1
def dot(a,b): return (a&b).bit_count()&1
def image(rows,x): return sum(dot(r,x)<<j for j,r in enumerate(rows))

def solve(rows,x):
    piv={}
    for j,y in enumerate(rows):
        c=1<<j
        while y and (i:=y.bit_length()-1) in piv:
            z,d=piv[i]; y^=z; c^=d
        if y: piv[y.bit_length()-1]=(y,c)
    c=0
    while x:
        i=x.bit_length()-1
        if i not in piv:return None
        z,d=piv[i]; x^=z; c^=d
    return c

def rank(rows):
    piv={}
    for x in rows:
        while x and (j:=x.bit_length()-1) in piv:x^=piv[j]
        if x:piv[x.bit_length()-1]=x
    return len(piv)

def greedy(A,demands):
    rows=list(A)
    for k,r in sorted(demands, reverse=True):
        assert 0<=r<=low(k)
        if solve([a&low(k) for a in rows],r) is None:rows.append(r)
    return rows

def exhaustive(n,A,demands):
    # Independent lower comparison: choose compatible full rows explicitly
    # and take the minimum dimension increase, with no greedy steps.
    variants=[[r|(z<<k) for z in range(1<<(n-k))] for k,r in demands]
    return min(rank(list(A)+list(R))-rank(A) for R in product(*variants))

def phase(Q,x):
    constant,linear,pairs=Q
    return constant+sum(a for j,a in enumerate(linear) if x>>j&1)+2*sum(
        (x>>i&1)*(x>>j&1) for i,j in pairs)

def direct(A,Q,laws):
    out=defaultdict(lambda: Z)
    for alphabet in product(*[tuple(W) for k,W in laws]):
        p=F(1); x=o=0
        for z,(k,W) in zip(alphabet,laws):
            x^=z<<o; o+=k; p*=W[z]
        b=image(A,x)
        out[b]=plus(out[b],scale(ROOTS[phase(Q,x)%4],p))
    return out

def transport(A,Q,laws,eps=None):
    constant,linear,pairs=Q
    demands=[]; o=0
    for k,W in laws:
        for j in range(o,o+k):
            demands.append((o,sum(1<<i for i,h in pairs if h==j and i<o)))
        o+=k
    C=greedy(A,demands); w=len(C)-len(A)
    delta=None if eps is None else eps/((1<<w)*(len(laws)+1))
    states={0: ROOTS[constant%4]}; dropped=0; o=0
    for k,W in laws:
        W0=[solve([a&low(o) for a in C],r) for _,r in demands[o:o+k]]
        assert None not in W0
        ns=defaultdict(lambda:Z)
        local=(0,linear[o:o+k],[(a-o,b-o) for a,b in pairs if o<=a<b<o+k])
        for s,v in states.items():
            for z,p in W.items():
                sp=s^image(C,z<<o)
                q=phase(local,z)+2*dot(z,image(W0,s))
                ns[sp]=plus(ns[sp],scale(mul(v,ROOTS[q%4]),p))
        states={s:z for s,z in ns.items() if delta is None or norm2(z)>=delta*delta}
        dropped+=len(ns)-len(states)
        if delta is not None: assert len(states)*delta<=1
        o+=k
    out=defaultdict(lambda:Z)
    for s,z in states.items():
        b=s&low(len(A)); out[b]=plus(out[b],z)
    return out,w,dropped

def genq(rng,n):
    return rng.randrange(4),[rng.randrange(4) for _ in range(n)],[
        (i,j) for j in range(n) for i in range(j) if rng.randrange(2)]

def law(rng,k):
    weights=[rng.randrange(6) for _ in range(1<<k)]
    if not sum(weights):weights[0]=1
    return k,{i:F(a,sum(weights)) for i,a in enumerate(weights) if a}

def walsh(Q,n):
    c,lin,pairs=Q
    # Direct sum, independent of polar-elimination computation.
    return [scale(sum_word(ROOTS[(phase(Q,z)+2*dot(z,b))%4]
                             for z in range(1<<n)),F(1,1<<n))
            for b in range(1<<n)]
def sum_word(words):
    out=Z
    for a in words:out=plus(out,a)
    return out

def fair_spectrum(Q,n):
    c,L,E=Q
    B=[(a&1)<<j for j,a in enumerate(L)]
    for i,j in E:B[i]|=1<<j; B[j]|=1<<i
    k=[h for h in range(1<<n) if not image(B,h)]
    r=rank(B)
    basis=[]
    for h in k:
        if solve(basis,h) is None:basis.append(h)
    assert len(basis)==n-r
    entire=basis[:]; comp=[]
    for j in range(n):
        h=1<<j
        if solve(entire,h) is None:entire.append(h);comp.append(h)
    assert len(comp)==r
    assert all((phase(Q,h)-c)%2==0 for h in basis)
    target=sum((((phase(Q,h)-c)//2)&1)<<j for j,h in enumerate(basis))
    support=[s for s in range(1<<n) if image(basis,s)==target]
    complement=[reduce(xor,(h for h,v in zip(comp,bits) if v),0) for bits in product((0,1),repeat=r)]
    out={s:scale(sum_word(ROOTS[(phase(Q,h)+2*dot(s,h))%4] for h in complement),
                 F(1,1<<r)) for s in support}
    assert len(out)==1<<r
    assert all(norm2(z)==F(1,1<<r) for z in out.values())
    return r,out

def checks():
    rng=Random(921931)
    mins=0
    # All cross rows on four single-bit blocks with selected dependent
    # (or independent) base-row systems, and repeated-prefix cases.
    for entries in product(*[range(1<<j) for j in range(1,4)]):
        demands=list(enumerate(entries,1))
        for A in ([],[15],[7,12],[13,13]):
            assert len(greedy(A,demands))-len(A)==exhaustive(4,A,demands)
            mins+=1
    for _ in range(16):
        A=[rng.randrange(16) for i in range(rng.randrange(3))]
        d=[(k,rng.randrange(1<<k)) for k in (3,2,2,1)]
        assert len(greedy(A,d))-len(A)==exhaustive(4,A,d)
        mins+=1

    drops=width0=above0=0
    for it in range(128):
        sizes=(1,2,1,1) if it%2 else (2,1,2)
        X=[law(rng,k) for k in sizes]
        n=sum(sizes); m=rng.randrange(7)
        A=[rng.randrange(1<<n) for i in range(m)]
        Q=genq(rng,n)
        if it%8==0:
            # Dense cross-phase rows are recoverable from one parity.
            A=[low(n)]; Q=(Q[0],Q[1],[(i,j) for j in range(n) for i in range(j) if j%2])
        E=direct(A,Q,X); D,w,_=transport(A,Q,X)
        eps=F(2,3) if it%2 else F(4,5)
        T,w1,drop=transport(A,Q,X,eps)
        assert w==w1
        width0+=(w==0); above0+=(w>0); drops+=(drop>0)
        for b in range(1<<len(A)):
            assert E.get(b,Z)==D.get(b,Z)
            assert norm2(sub(E.get(b,Z),T.get(b,Z)))<eps*eps
    assert min(width0,above0,drops)>0

    large=0
    for it in range(48):
        n=5
        m=4 if it%2 else 5
        X=[law(rng,k) for k in (2,1,2)]
        Y=[(m,{j:F(1,1<<m) for j in range(1<<m)})]
        A=[rng.randrange(1<<n) for _ in range(m)]
        Q1,Q2=genq(rng,n),genq(rng,m)
        b0=rng.randrange(1<<m)
        r,S=fair_spectrum(Q2,m)
        assert [S.get(b,Z) for b in range(1<<m)]==walsh(Q2,m)
        # Unconditioned brute sum over both the X and Y registers.
        Q=(Q1[0]+Q2[0],Q1[1]+[v+2*(b0>>j&1) for j,v in enumerate(Q2[1])],
           Q1[2]+[(i+n,j+n) for i,j in Q2[2]]+
           [(j,n+i) for i,a in enumerate(A) for j in range(n) if a>>j&1])
        E=direct([],Q,X+Y).get(0,Z)
        eps=F(3,4)
        if r>=4: # 2 ceil(log_2(2/(3/4))).
            assert norm2(E)<=eps*eps/4; large+=1
        D,_,_=transport(A,Q1,X)
        assert E==sum_word(mul(s,D.get(b^b0,Z)) for b,s in S.items())
        T,_,_=transport(A,Q1,X,eps/(1<<(r+1)))
        assert norm2(sub(E,sum_word(mul(s,T.get(b^b0,Z))
                                    for b,s in S.items()))) < eps*eps
    assert large>0
    print("PASS: exact minima",mins,"full/trimmed fibers",128,"actual trimmings",drops,
          "nontrivial widths",above0,"fair integrations",48,"high rank shortcut",large)

if __name__=="__main__":
    checks()
