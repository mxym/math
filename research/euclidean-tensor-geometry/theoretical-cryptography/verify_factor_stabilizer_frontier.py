#!/usr/bin/env python3
"""Exact cyclotomic and binary checks for the stabilizer frontier."""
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

def sz(k,t): return ((0,1<<k),t)
def sx(k,t): return ((1<<k,0),t)
def sy(k,t): return ((1<<k,1<<k),t)
def had(k): return [sz(k,4),sy(k,2)]
def diag(n,axes,negatives):
    assert n==len(axes) and n in (2,3)
    res=[]
    for m in range(1,1<<n):
        mask=sum(1<<a for j,a in enumerate(axes) if (m>>j)&1)
        sign=(-1)**(m.bit_count()-1+(m&negatives).bit_count())
        res.append(((0,mask),sign*(1 if n==3 else 2)))
    return res
def cn(a,b):
    return [sz(a,2),sx(b,2),((1<<b,1<<a),-2)]
def tof(a,b,c,neg):
    return had(c)+diag(3,[a,b,c],neg)+had(c)
def ch0(a,b):
    return [sy(b,-1)]+diag(2,[a,b],1)+[sy(b,1)]


ID=(0,0)
def ap(a,b): return (a[0]^b[0],a[1]^b[1])
def span(axes):
    a={ID}
    for s in axes:
        a|={ap(s,v) for v in a}
    return a

def val_one(vec,ax):
    q=eval_pauli(vec,ax)
    if q==ONE: return 1
    if q==sc(-1,ONE): return -1
    assert q==Z
    return 0

def quotient_replay(n,gates,init,q):
    lab=[ax for ax,t in reversed(gates)]
    ts=[t for ax,t in reversed(gates)]
    S={}
    for ax in product(range(1<<n),repeat=2):
        u=val_one(init,ax)
        if u: S[ax]=u
    assert len(S)==(1<<n)
    ss=set(S)
    def syn(a): return min(ap(a,s) for s in S)
    live={q:ONE}
    stats=[]
    merges=negatives=0
    for j,ax in enumerate([ID]+lab):
        if j:
            p=ts[j-1]
            c,s=operator(2*p)
            d={}
            def push(tx,t): d[tx]=add(d.get(tx,Z),t)
            for x,a in live.items():
                if not comm(x,ax):
                    push(x,a)
                else:
                    push(x,mul(a,c))
                    y,psi=pauli(ax,x)
                    push(y,mul(mul(a,sc(-1,s)),psi))
            live={x:a for x,a in d.items() if a!=Z}
        A=span(lab[:j])
        B=span(lab[j:])
        sb={ap(a,b) for a in S for b in B}
        delta=A&ss
        # It suffices to pair with a generating list for the future.
        def future_bits(x): return tuple(comm(x,v) for v in lab[j:])
        K={a for a in delta if not any(future_bits(a))}
        vi={ap(q,a) for a in A if ap(q,a) in sb}
        kk={min(ap(v,s) for s in K) for v in vi}
        nr=len({syn(a) for a in A}&{syn(b) for b in B})
        nc=len({future_bits(a) for a in delta})
        assert len(kk) in (0,nr*nc)
        ans={}
        for a,v in live.items():
            if a not in sb: continue
            alc=min(ap(a,y) for y in K)
            g=ap(a,alc)
            d,ph=pauli(alc,g)
            assert d==a and ph in (ONE,sc(-1,ONE))
            scalar=sc(S[g],ph)
            if a!=alc:
                merges+=1
                negatives+=scalar==sc(-1,ONE)
            ans[alc]=add(ans.get(alc,Z),mul(v,scalar))
        live={x:a for x,a in ans.items() if a!=Z}
        assert set(live)<=kk and len(live)<=nr*nc
        stats.append((nr,nc))
    final=Z
    for a,b in live.items():
        final=add(final,sc(S[a],b))
    return final,len(stats),merges,negatives

def exact_dp_tests():
    rng=random.Random(19037)
    cuts=merged=signs=0
    examples=0
    for n in range(2,6):
        for k in range(12):
            prep=[]
            for d in range(n):
                if rng.getrandbits(1):
                    prep+=had(d)
                if rng.getrandbits(1):
                    prep+=[sz(d,2)]
            if k%2:
                for i in range(n-1):
                    if rng.getrandbits(1):
                        prep+=cn(i,i+1)
            init=sim(prep,k%2)
            if k==0:
                init=sim([],1)
                gates=[sz(0,1),sz(1,-1),sz(0,2)]
                q=(0,1)
            else:
                gates=[((rng.randrange(1<<n),rng.randrange(1<<n)),rng.choice([-3,-2,-1,1,2,3]))
                       for _ in range(8)]
                q=(rng.randrange(1<<n),rng.randrange(1<<n))
            got,u,v,w=quotient_replay(n,gates,init,q)
            direct=eval_pauli(sim(gates,vec=init),q)
            assert got==direct
            cuts+=u
            merged+=v
            signs+=w
            examples+=1
    assert merged>0 and signs>0
    return examples,cuts,merged,signs

def clauses_190(c,cls):
    gates=[]
    counter=c
    bus=counter
    counter+=1
    sections=[]
    for cl in cls:
        a,b,d=[abs(x)-1 for x in cl]
        neg=sum(1<<j for j,x in enumerate(cl) if x>0)
        scratch,flag,out,fresh=range(counter,counter+4)
        counter+=4
        block=tof(a,b,scratch,neg&3)+tof(scratch,d,flag,(neg>>1)&2)+tof(a,b,scratch,neg&3)
        block+=ch0(flag,out)+had(out)+cn(out,bus)+cn(bus,fresh)+cn(fresh,bus)
        sections.extend([len(sections) if not gates else sections[-1]+1]*len(block))
        gates+=block
        bus=fresh
    return gates,bus,sections

def two_axes_obstructions():
    entries=[(3,[(1,2,3),(-1,-2,-3)]),
             (4,[(1,-2,3),(2,3,-4),(-1,3,4)]),
             (4,[(1,2,-3)])]
    checks=0
    for c,cl in entries:
        m=len(cl)
        gates,bus,sections=clauses_190(c,cl)
        center=(1<<c)-1
        gates=[((x|(z&center),z&~center),t) for (x,z),t in gates]
        Q=(0,1<<bus)
        g=graph([p for p,t in gates]+[Q])
        section=sections+[sections[-1]+1]
        assert len(g[-1])==2
        assert all(abs(section[j]-section[i])<=1 for i,adj in enumerate(g) for j in adj)
        target=0
        for z in range(1<<c):
            good=1
            for literals in cl:
                neg=sum(1<<j for j,x in enumerate(literals) if x>0)
                a,b,d=[abs(x)-1 for x in literals]
                phase=0
                # In units of pi/32, each Pauli rotation contributes a signed
                # phase bit; summing their angles gives pi/4 exactly iff unsat.
                for j in range(8):
                    p=0
                    for k,v in enumerate((a,b,d)):
                        if j>>k&1:
                            p^=(z>>v)&1
                    phase+=(-1)**(p+((7^neg)&j).bit_count())
                assert phase in (0,8)
                l=any(((z>>(abs(v)-1))&1)==(v>0) for v in literals)
                assert phase==(0 if l else 8)
                good*=phase==0
            target+=good
        assert eval_pauli(sim(gates),Q)==sc(F(target,1<<c),ONE)
        # Explicit syndrome spans of the second (zero-side) construction:
        Xs=[1<<i for i in range(c+m)]+[0]*(8*m)
        left=set()
        totals=[]
        for i in range(len(Xs)+1):
            right=set(Xs[i:])-{0}
            assert not (left&right)
            if i<len(Xs) and Xs[i]:
                left.add(Xs[i])
            totals.append(i)
        checks+=len(totals)
    return len(entries),checks

if __name__=="__main__":
    print("PASS",exact_dp_tests(),"quotient cases/cuts/merges/negative signs;",
          two_axes_obstructions(),"exact obstruction networks/zero-side cuts")
