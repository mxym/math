#!/usr/bin/env python3
"""Independent exact checks for local overlaps of decoded quantum coordinate charts."""
from dataclasses import dataclass
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

zero=(F(0),)*4
one=(F(1),)+zero[1:]
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def conj(x): return x[0],x[1],-x[2],-x[3]
def times(x,y):
    a,b,c,d=x;e,f,g,h=y
    return (a*e+2*b*f-c*g-2*d*h,a*f+b*e-c*h-d*g,
            a*g+2*b*h+c*e+2*d*f,a*h+b*g+c*f+d*e)
def qs(seq):
    s=zero
    for a in seq:
        s=plus(s,a)
    return s
def kpow(e):
    q=e//2
    f=F(1<<q) if q>=0 else F(1,1<<(-q))
    return (F(0),f,F(0),F(0)) if e%2 else (f,F(0),F(0),F(0))
def abs2(x): return times(x,conj(x))
def scale(x,c): return tuple(c*a for a in x)
roots=[one]
z8=(F(0),F(1,2),F(0),F(1,2))
for i in range(7): roots.append(times(roots[-1],z8))
assert times(roots[-1],z8)==one

def bits(n,z):
    return [(z>>i)&1 for i in range(n)]
def frombits(z):
    return sum(v<<i for i,v in enumerate(z))
def bdot(x,y):
    return (x&y).bit_count()&1
def ev(Q,x):
    return sum((m&x)==m for m in Q)&1

@dataclass
class Chart:
    n:int
    q:int
    enc:object
    dec:object
    alive:object
    phase:object
    def sample(self):
        for eta in range(1<<self.q):
            x=self.enc(eta)
            if self.alive(eta) and self.dec(x)==eta:
                yield x,roots[self.phase(eta)%8]
    def amp_raw(self,x):
        e=self.dec(x)
        if not 0<=e<1<<self.q or self.enc(e)!=x or not self.alive(e):
            return zero
        return roots[self.phase(e)%8]
    def dense(self):
        v=[zero]*(1<<self.n)
        factor=kpow(-self.q)
        for x,p in self.sample():
            assert not any(v[x])
            v[x]=times(factor,p)
        return v

def local(x,S):
    return sum(((x>>p)&1)<<i for i,p in enumerate(S))
def replace(x,S,y):
    return (x&~sum(1<<p for p in S))|sum(((y>>i)&1)<<p for i,p in enumerate(S))

def adj(G):
    return [[conj(a) for a in s] for s in zip(*G)]

def dense_gate(a,G,S):
    return [qs(times(x,a[replace(y,S,j)]) for j,x in enumerate(G[local(y,S)])) for y in range(len(a))]

def overlap(A,B,G,S):
    # <B|G|A>; seed from smaller parameter domain.
    if A.q>B.q:
        return conj(overlap(B,A,adj(G),S))
    raw=qs(times(times(conj(B.amp_raw(replace(x,S,t))),G[t][local(x,S)]),p)
           for x,p in A.sample() for t in range(1<<len(S)))
    physical=times(kpow(-A.q-B.q),raw)
    mean=scale(raw,F(1,1<<A.q))
    assert times(mean,kpow(A.q-B.q))==physical
    return physical

def inner(B,A):
    return qs(times(conj(b),a) for a,b in zip(A,B))
def test_gate(g,V,c):
    if g=='H':
        z=kpow(-1)
        return [[z,z],[z,neg(z)]]
    if g=='T':
        return [[one,zero],[zero,roots[1]]]
    if g=='C':
        D=1<<V
        f=lambda x:x^((1<<(V-1)) if x&((1<<(V-1))-1)==((1<<(V-1))-1) else 0)
        return [[one if f(x)==y else zero for x in range(D)] for y in range(D)]
    if g=='P':
        D=1<<V
        return [[(neg(one) if c==x else one) if x==y else zero for x in range(D)] for y in range(D)]
    if g=='I':
        D=1<<V
        return [[one if x==y else zero for x in range(D)] for y in range(D)]
    raise ValueError(g)

def random_test():
    R=Random(357)
    pos=imag=0; mismatches=set()
    for trial in range(160):
        n=R.randrange(3,7)
        def chart(q):
            rows=R.sample(range(n),q)
            slots=[j for j in range(n) if j not in rows]
            mon=[u for u in range(1<<q) if u.bit_count()<=2]
            eq=[R.sample(mon,min(3,len(mon))) for _ in slots]
            f=[R.sample(mon,min(4,len(mon))) for _ in range(3)]
            def enc(x):
                return sum((x>>i&1)<<j for i,j in enumerate(rows)) | sum(ev(t,x)<<j for t,j in zip(eq,slots))
            def dec(x):
                return sum((x>>j&1)<<i for i,j in enumerate(rows))
            valid=R.sample(mon,min(3,len(mon)))
            return Chart(n,q,enc,dec,lambda x:not ev(valid,x) or trial%3==0,
                         lambda z:sum(ev(u,z)<<i for i,u in enumerate(f)))
        A=chart(R.randrange(n+1)); B=chart(R.randrange(n+1))
        typ=R.choice('HTCPI')
        v=1 if typ in 'HT' else R.randrange(1 if typ in 'PI' else 2,4)
        S=R.sample(range(n),v)
        gate=test_gate(typ,v,R.randrange(1<<v))
        c=overlap(A,B,gate,S)
        a,b=A.dense(),B.dense()
        assert c==inner(b,dense_gate(a,gate,S))
        assert inner(a,a)==(F(sum(1 for _ in A.sample()),1<<A.q),0,0,0)
        assert inner(b,b)==(F(sum(1 for _ in B.sample()),1<<B.q),0,0,0)
        pos+=any(c); imag+=bool(c[2] or c[3])
        mismatches.add(abs(A.q-B.q))
    assert pos>=45 and imag>15
    print('PASS 160 local decoded overlaps with complex dense checks:',pos,'nonzero,',imag,
           'nonreal; dimension differences',sorted(mismatches))

def history(m):
    n=m+1
    work=m; low=(1<<m)-1
    A=[Chart(n,0,lambda x:0,lambda x:0,lambda x:True,lambda x:0)]
    G=[]
    def add(chart,kind,S,k=0):
        A.append(chart)
        G.append((test_gate(kind,len(S),k),S))
    for t in range(m):
        add(Chart(n,t+1,lambda x:x,lambda x,t=t:x&((1<<(t+1))-1),lambda x:True,lambda x:0),'H',[t])
    live=set(); base=set()
    def ph(f,u):
        return lambda z:(z&1)+4*(ev(f,z&low)^((z>>work&1) and ev(u,z&low)))
    def fixed(f,x):
        return Chart(n,m,lambda z:z|(ev(x,z)<<work),lambda z:z&low,lambda z:True,ph(f,set()))
    add(fixed(set(),set()),'T',[0])
    for l in range(1,m):
        row=(1<<l)|1
        passes=1 if l==1 else 2
        for _ in range(passes):
            s,t=set(base),set(live)
            add(Chart(n,n,lambda x:x,lambda x:x,lambda x:True,ph(s,t)),'H',[work])
            live^={row}
            add(Chart(n,n,lambda x:x,lambda x:x,lambda x:True,ph(set(base),set(live))),
                'P',[0,l,work],7)
            add(fixed(set(base),set(live)),'H',[work])
            new=(1<<0)|(1<<1)|(1<<l)
            if new.bit_count()==3:
                base^={new}
                add(fixed(set(base),set(live)),'P',[0,1,l],7)
    beta=kpow(-2)
    ZZ=test_gate('P',1,1)
    for i,(W,S) in enumerate(G,1):
        assert overlap(A[i-1],A[i],W,S)==one
        assert inner(A[i].dense(),A[i].dense())==one
    assert overlap(A[-1],A[-1],ZZ,[work])==beta
    v=A[0].dense()
    for W,S in G:
        v=dense_gate(v,W,S)
    assert inner(v,dense_gate(v,ZZ,[work]))==beta
    # A completely fabricated intermediate phase cannot pass a norm check.
    T=A[-1]
    wrong=Chart(n,T.q,T.enc,T.dec,T.alive,lambda z:T.phase(z)+4*(z&1))
    assert overlap(T,wrong,test_gate('I',0,0),[])==zero
    # A global eighth-root phase of a snapshot leaves the true local distance zero.
    gauge=Chart(n,T.q,T.enc,T.dec,T.alive,lambda z:T.phase(z)+1)
    assert abs2(overlap(T,gauge,test_gate('I',0,0),[]))==one
    print('PASS exact variable-support chart history: wires',n,'gates',len(G),
          'physical bias 1/2; false and gauge-only snapshots distinguished')

def coherent_sum():
    n=3
    A=Chart(n,0,lambda z:0,lambda z:0,lambda z:True,lambda z:0)
    B=Chart(n,n,lambda z:z,lambda z:z,lambda z:True,lambda z:4*bdot(z,7))
    # H^3 CCZ |+>^3 = |0> - 2/sqrt(8) times the Walsh character state of 111.
    coeff=[one,scale(kpow(-3),-2)]
    items=[A,B]
    W=test_gate('I',0,0)
    norm=qs(times(times(conj(c),d),overlap(Y,X,W,[]))
            for X,c in zip(items,coeff) for Y,d in zip(items,coeff))
    assert norm==one
    base=[kpow(-n)]*(1<<n)
    base=dense_gate(base,test_gate('P',3,7),[0,1,2])
    for i in range(n):
        base=dense_gate(base,test_gate('H',1,0),[i])
    ss=[qs(times(c,v[x]) for c,v in zip(coeff,[A.dense(),B.dense()])) for x in range(1<<n)]
    assert ss==base
    assert abs2(ss[0])[0]==F(9,16) and all(abs2(y)[0]==F(1,16) for y in ss[1:])
    print('PASS coherent overlapping chart sum gives the actual nonflat 3-qubit state')

def far():
    n=100
    T=Chart(n,0,lambda x:0,lambda x:0,lambda x:True,lambda x:0)
    Q=Chart(n,n,lambda x:x,lambda x:x,lambda x:True,lambda x:0)
    # The computation touches one coordinate and never scans the large chart.
    assert overlap(T,Q,test_gate('I',0,0),[])==kpow(-n)
    print('PASS 100-bit scale mismatch using the smaller parameter domain only')

if __name__=='__main__':
    random_test()
    history(5)
    coherent_sum()
    far()
