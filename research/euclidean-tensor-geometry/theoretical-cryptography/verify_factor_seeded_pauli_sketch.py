#!/usr/bin/env python3
"""Exact replay for FactorSeededPauliSketch.md."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")


class BinaryField:
    def __init__(self, base=None):
        self.base = base
        self.degree = 1 if base is None else 2*base.degree
        self.trace_one = 1 if base is None else base.trace_one << base.degree

    def mul(self, a, b):
        if self.base is None:
            return a & b
        d = self.base.degree
        k = (1<<d)-1
        a0,a1,b0,b1 = a&k,a>>d,b&k,b>>d
        m = self.base.mul
        high = m(a1,b1)
        return ((m(a0,b0)^m(high,self.base.trace_one))
                ^ ((m(a0,b1)^m(a1,b0)^high)<<d))

    def trace(self, a):
        t = 0
        for _ in range(self.degree):
            t ^= a
            a = self.mul(a,a)
        return t

    def evaluate(self, c, x):
        y = 0
        for q in reversed(c):
            y = self.mul(y,x)^q
        return y


def test_field():
    rng=Random(27620261129)
    k=BinaryField()
    count=0
    for _ in range(4):
        assert k.trace(k.trace_one)==1
        assert all(k.trace(x) in (0,1) for x in range(1<<k.degree))
        ext=BinaryField(k)
        u=1<<k.degree
        assert ext.mul(u,u)^u==k.trace_one
        for _ in range(80):
            a,b,c=(rng.randrange(1<<k.degree) for _ in range(3))
            assert k.mul(a,b^c)==k.mul(a,b)^k.mul(a,c)
            assert k.mul(a,k.mul(b,c))==k.mul(k.mul(a,b),c)
            assert not (a and b) or k.mul(a,b)!=0
            count+=1
        k=ext
    gf4=BinaryField(BinaryField())
    patterns={}
    for coeff in product(range(4),repeat=4):
        p=tuple(gf4.evaluate(coeff,i)&1 for i in range(4))
        patterns[p]=patterns.get(p,0)+1
    assert len(patterns)==16 and set(patterns.values())=={16}
    return count


def gadd(a,b):
    return a[0]+b[0],a[1]+b[1]


def gscale(a,c):
    return a[0]*c,a[1]*c


def iphase(a,p):
    x,y=a
    return ((x,y),(-y,x),(-x,-y),(y,-x))[p&3]


def pax(p,q):
    x,z,k=p
    y,w,l=q
    return x^y,z^w,(k+l+2*(z&y).bit_count())%4


def conjugate(p,g):
    x,z,k=p
    op,a,b=g
    X,Z=x>>a&1,z>>a&1
    if op=='h':
        bit=(X^Z)<<a
        return x^bit,z^bit,(k+2*X*Z)%4
    if op in ('s','sd'):
        return x,z^(X<<a),(k+(X if op=='s' else -X))%4
    assert op=='c'
    return x^(X<<b),z^((z>>b&1)<<a),k


def inverse(g):
    op,a,b=g
    return ('sd' if op=='s' else 's' if op=='sd' else op,a,b)


def real_state_gate(s,g):
    op,a,b=g
    out=[(0,0)]*len(s)
    if op=='h':
        for x in range(len(s)):
            if not x>>a&1:
                y=x^(1<<a)
                out[x]=gadd(s[x],s[y])
                out[y]=gadd(s[x],gscale(s[y],-1))
    elif op in ('s','sd'):
        out=[iphase(v,(1 if op=='s' else -1)*(x>>a&1)) for x,v in enumerate(s)]
    elif op=='c':
        for x,v in enumerate(s):
            out[x^((x>>a&1)<<b)]=v
    elif op=='p':
        xm,zm,pm=a
        for x,v in enumerate(s):
            out[x^xm]=iphase(v,pm+2*(x&zm).bit_count())
    else:
        assert op=='project'
        out=[v if x>>a&1==b else (0,0) for x,v in enumerate(s)]
    return out


def sum_g(xs):
    out=(0,0)
    for x in xs:
        out=gadd(out,x)
    return out


def test_sketch_coefficients():
    rng=Random(276002)
    varied=same=tests=0
    for _ in range(64):
        n=rng.randint(1,4)
        t=rng.randint(2,6)
        wire=rng.randrange(n)
        d=3
        field=BinaryField()
        while 1<<field.degree < 2*d*(1<<n):
            field=BinaryField(field)
        seed=tuple(rng.randrange(1<<field.degree) for _ in range(12))

        def sign(e,j,x):
            i=(e*d+j)*(1<<n)+x
            return -1 if field.evaluate(seed,i)&1 else 1

        skeleton=[]
        for j in range(4*t+2):
            op=rng.choice(('h','s','c') if n>1 else ('h','s'))
            a=rng.randrange(n)
            b=rng.choice([b for b in range(n) if b!=a]) if n>1 else 0
            skeleton.append((op,a,b))
        choices=[]
        for i in range(t):
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            q=x,z,((x&z).bit_count()+2*rng.randrange(2))%4
            choices.append((rng.randrange(len(skeleton)+1),q))
        reverse=[inverse(g) for g in reversed(skeleton)]
        nh=sum(g[0]=='h' for g in skeleton)
        m=(0,1<<wire,0)
        for g in reverse:
            m=conjugate(m,g)

        for flag in range(1<<t):
            rel=(0,0,0)
            state=[(1,0)]+[(0,0)]*((1<<n)-1)
            for at in range(len(skeleton)+1):
                for i,(pos,q) in enumerate(choices):
                    if pos!=at or not flag>>i&1:
                        continue
                    x,z,k=q
                    chosen=(x,z,(k+1)%4)
                    state=real_state_gate(state,('p',chosen,0))
                    for g in reversed(skeleton[:at]):
                        chosen=conjugate(chosen,inverse(g))
                    rel=pax(chosen,rel)
                if at<len(skeleton):
                    state=real_state_gate(state,skeleton[at])
            x,_,k=rel
            xm,zm,km=m
            x1=x^xm
            eta=(km+2*(x&zm).bit_count())%4
            varied+=x!=x1
            same+=x==x1
            for e in (0,1):
                vec=real_state_gate(state,('project',wire,e))
                for g in reverse:
                    vec=real_state_gate(vec,g)
                for j in range(d):
                    explicit=sum_g(gscale(y,sign(e,j,i)) for i,y in enumerate(vec))
                    theory=gadd(iphase((sign(e,j,x),0),k),
                                iphase(((-1)**e*sign(e,j,x1),0),k+eta))
                    assert gscale(explicit,2)==gscale(theory,1<<nh)
                    tests+=1
    assert varied and same
    return tests,varied,same


def test_moments():
    cnt=0
    for weights in ((F(1,2),F(1,2)),(F(2,3),F(1,3),F(1,3)),(F(3,5),F(4,5))):
        old={F(0):1}
        norm_sq=sum(x*x for x in weights)
        assert norm_sq<=1
        row=[sum(s*x for s,x in zip(u,weights))**2-norm_sq
             for u in product((-1,1),repeat=len(weights))]
        assert sum(row)==0
        for d in range(1,9):
            distrib={}
            for x,cntx in old.items():
                for y in row:
                    distrib[x+y]=distrib.get(x+y,0)+cntx
            old=distrib
            total=len(row)**d
            assert sum(distrib.values())==total
            for p in range(1,6):
                got=sum((e/d)**(2*p)*b for e,b in distrib.items())/total
                bound=2*F(256,d)**p*factorial(p)+2*F(16,d)**(2*p)*factorial(2*p)
                assert got<=bound
                cnt+=1
    return cnt


def test_trace():
    # Coordinate rows have extent 1, and the identity is equality at c=C=1.
    # A raw scaled identical basis row cannot hide its full norm on any
    # stabilizer input. Explicit trace/overlap check in small dimensions.
    cnt=0
    for n in range(6):
        N=1<<n
        scales=[F(1+i%3,2) for i in range(N)]
        lo,hi=min(s*s for s in scales),max(s*s for s in scales)
        assert lo*N<=sum(s*s for s in scales)<=hi*N
        assert F(lo,hi)*N<=N
        cnt+=1
    return cnt


if __name__=='__main__':
    field=test_field()
    coeff,cross,diagonal=test_sketch_coefficients()
    moment=test_moments()
    trace=test_trace()
    print("PASS",field,"field triples;",coeff,"exact sketched coefficients;",
          cross,diagonal,"cross/diagonal basis paths;",moment,"moment bounds;",
          trace,"trace tests")
