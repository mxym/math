#!/usr/bin/env python3
"""Exact checks for two-sided stabilizer-frontier sampling."""
from fractions import Fraction as F
from itertools import combinations, product
import random
if not __debug__:
    raise RuntimeError("Run without -O")

Z=(0,)*8
ONE=(1,)+(0,)*7
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(a,b): return tuple(a*x for x in b)
def ww(i):
    i%=16
    w=[0]*8
    w[i%8]=1 if i<8 else -1
    return tuple(w)
def conj(a):
    acc=Z
    for i,v in enumerate(a):
        if v:
            acc=add(acc,sc(v,ww(-i)))
    return acc
def mul(a,b):
    t=[0]*8
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    ij=i+j
                    t[ij%8]+=x*y*(1 if ij<8 else -1)
    return tuple(t)
def operator(t):
    return sc(F(1,2),add(ww(t),ww(-t))),sc(F(1,2),add(ww(-t),sc(-1,ww(t))))
def comm(a,b):
    return ((a[0]&b[1]).bit_count()+(a[1]&b[0]).bit_count())&1
def pauli(a,b):
    x,z=a[0]^b[0],a[1]^b[1]
    k=((a[0]&a[1]).bit_count()+(b[0]&b[1]).bit_count()-
       (x&z).bit_count()+2*(a[1]&b[0]).bit_count())%4
    return (x,z),ww(4*k)
def pauli_basis(ax,b):
    x,z=ax
    return x^b,ww(4*((x&z).bit_count()+2*(b&z).bit_count()))
def matstep(vec,ax,t):
    out={}
    c,s=operator(t)
    for k,v in vec.items():
        if c!=Z:
            out[k]=add(out.get(k,Z),mul(c,v))
        if s!=Z:
            l,p=pauli_basis(ax,k)
            out[l]=add(out.get(l,Z),mul(s,mul(p,v)))
    return {x:v for x,v in out.items() if v!=Z}
def sim(circ,b=0,vec=None):
    if vec is None:
        vec={b:ONE}
    for ax,t in circ:
        vec=matstep(vec,ax,t)
    return vec
def eval_pauli(vec,ax):
    ans=Z
    for b,v in vec.items():
        l,p=pauli_basis(ax,b)
        ans=add(ans,mul(conj(vec.get(l,Z)),mul(p,v)))
    return ans
def graph(axes):
    g=[set() for _ in axes]
    for i,a in enumerate(axes):
        for j in range(i):
            if comm(a,axes[j]):
                g[i].add(j)
                g[j].add(i)
    return g


IDENT=(0,0)
def ap(a,b): return (a[0]^b[0],a[1]^b[1])
def span(rows):
    out={IDENT}
    for p in rows:
        out|={ap(x,p) for x in out}
    return out
def subs(mask):
    b=mask
    while True:
        yield b
        if not b: break
        b=(b-1)&mask
def prep_screens(n,gates,q,J):
    order=[p for p,t in reversed(gates)]
    full=(1<<n)-1
    S={(0,x) for x in range(1<<n)}
    L={(x,z) for x in subs(J) for z in subs(full^J)}
    SL={ap(a,b) for a in S for b in L}
    hist=[]
    for j in range(len(gates)+1):
        A=span(order[:j])
        B=span(order[j:])
        s0={s for s in S if all(not comm(s,b) for b in order[j:])}
        l0={l for l in L if all(not comm(l,b) for b in order[j:])}
        table={}
        for s,l in product(s0,l0):
            h=ap(s,l)
            if h in A: table[h]=(s,l)
        allowed={ap(u,v) for u in SL for v in B}
        affine={ap(q,a) for a in A if ap(q,a) in allowed}
        ks={min(ap(a,k) for k in table) for a in affine}
        assert not affine or len(ks)*len(table)==len(affine)
        if J==full:
            projected=set()
            for x,z in A:
                projected.add(tuple(comm((x,0),b) for b in order[j:])+
                              tuple(comm((0,z),b) for b in order[j:]))
            assert len(projected)==len(ks)
        hist.append((allowed,table,ks))
    return hist

def estimate(gates,q,J,y,hist):
    old={q:ONE}
    neg=merge=0
    backward=list(reversed(gates))
    for j,(allow,table,ks) in enumerate(hist):
        if j:
            axis,theta=backward[j-1]
            cand={}
            c,s=operator(2*theta)
            for p,u in old.items():
                if comm(p,axis):
                    cand[p]=add(cand.get(p,Z),mul(u,c))
                    k,h=pauli(axis,p)
                    cand[k]=add(cand.get(k,Z),mul(mul(sc(-1,s),u),h))
                else:
                    cand[p]=add(cand.get(p,Z),u)
            old={p:u for p,u in cand.items() if u!=Z}
        new={}
        for p,v in old.items():
            if p not in allow: continue
            u=min(ap(p,k) for k in table)
            a,b=table[ap(p,u)]
            # Left signed Pauli b times P(u) times right signed a.
            bp,phase=pauli(b,u)
            t,nu=pauli(bp,a)
            assert t==p
            phase=sc((-1)**((b[0]&y).bit_count()),mul(phase,nu))
            if u!=p:
                merge+=1
                neg+=phase!=ONE
            new[u]=add(new.get(u,Z),mul(v,conj(phase)))
        old={p:v for p,v in new.items() if v!=Z}
        assert set(old)<=ks
    res=Z
    for (x,z),v in old.items():
        assert not (x&~J)
        ph=ww(4*((x&z).bit_count()+2*(x&y).bit_count()))
        res=add(res,mul(v,ph))
    return res,merge,neg

def end_column(g,Q):
    v=sim(g)
    o={}
    for b,w in v.items():
        t,ph=pauli_basis(Q,b)
        o[t]=mul(w,ph)
    return sim([(p,-t) for p,t in reversed(g)],vec=o)

def evaluations():
    rng=random.Random(19185)
    count=merges=phases=0
    for n in range(2,6):
        for j in range(9):
            J=[0,(1<<n)-1,rng.randrange(1<<n)][j%3]
            g=[((rng.randrange(1<<n),rng.randrange(1<<n)),rng.choice([-3,-2,-1,1,2,3])) for _ in range(6)]
            if j==0:
                # Construct a case with merges even if generic random supports rarely meet.
                g=[((0,1<<t),t+1) for t in range(n)]
                Q=(0,1)
            else:
                Q=(rng.randrange(1<<n),rng.randrange(1<<n))
            v=end_column(g,Q)
            screens=prep_screens(n,g,Q,J)
            total=sec=0
            total=sec=Z
            for y in subs(J):
                direct=Z
                for x,u in v.items():
                    if not (x&~J):
                        direct=add(direct,sc((-1)**((x&y).bit_count()),u))
                f,a,b=estimate(g,Q,J,y,screens)
                assert f==direct
                total=add(total,f)
                sec=add(sec,mul(f,conj(f)))
                count+=1
                merges+=a
                phases+=b
            D=1<<J.bit_count()
            assert sc(F(1,D),total)==v.get(0,Z)
            lhs=Z
            rhs=Z
            for x,u in v.items():
                lhs=add(lhs,mul(u,conj(u)))
                if not (x&~J):
                    rhs=add(rhs,mul(u,conj(u)))
            assert lhs==ONE and sc(F(1,D),sec)==rhs
    assert merges>0 and phases>0
    return count,merges,phases

def gf_mul(a,b,h,m):
    v=0
    while b:
        if b&1: v^=a
        a<<=1
        if a&(1<<m): a^=h
        b>>=1
    return v

def low_bias():
    cnt=0
    for m,h in [(3,11),(4,19),(5,37)]:
        q=1<<m
        for a in range(1,q):
            assert len({gf_mul(a,b,h,m) for b in range(q)})==q
        for N in (2,3,5,7):
            freq={}
            for a,b in product(range(q),repeat=2):
                p=a
                y=0
                for i in range(N):
                    y|=(p&1)<<i
                    p=gf_mul(p,b,h,m)
                freq[y]=freq.get(y,0)+1
            for x in range(1,1<<N):
                avg=F(sum(count*(-1)**((x&s).bit_count()) for s,count in freq.items()),q*q)
                assert abs(avg)<=F(N-1,q)
                cnt+=1
    return cnt

if __name__=="__main__":
    print("PASS",evaluations(),"mixed samples / merges / phases,",low_bias(),"finite-field character bounds")
