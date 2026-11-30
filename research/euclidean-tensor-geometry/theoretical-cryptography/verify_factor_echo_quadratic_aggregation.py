#!/usr/bin/env python3
"""Exact echo, quadratic-Fourier grouping and rank truncation checks."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve, span, qform

if not __debug__:
    raise RuntimeError("Run without -O.")

def sign(p):
    return 1-2*(p&1)

def pow2(k):
    return Fraction(1<<k) if k>=0 else Fraction(1,1<<(-k))

def ev(f,u):
    return sum(u&t==t for t in f)&1

def pad(gates):
    for op,*ww in gates:
        if op=='T':
            yield from (('H',v) for v in ww for _ in range(2))
            yield (op,*ww)
            yield from (('H',v) for v in ww for _ in range(2))
        else:
            yield (op,*ww)

def path_echo(n,seq):
    last={}
    for i,(op,*ww) in enumerate(seq):
        if op=='H':
            last[ww[0]]=i
    now=[0]*n # current bit expressed by one variable mask, or zero
    t=0
    H=0
    f=set()
    def put(bits):
        if all(bits):
            m=0
            for v in bits:
                m|=v
            f.symmetric_difference_update([m])
    for i,(op,*ww) in enumerate(seq):
        if op=='H':
            H+=1
            q=ww[0]
            v=0
            if i!=last[q]:
                v=1<<t
                t+=1
            put([now[q],v])
            now[q]=v
        else:
            put([now[q] for q in ww])
    assert H-len(last)==t and H%2==0
    return t,H, f

def split(n,f):
    triples=[t for t in sorted(f) if t.bit_count()==3]
    assert sum(z.bit_count() for z in triples)==sum(triples).bit_count()
    ys=[t&-t for t in triples]
    mask=sum(ys)
    xx=[1<<i for i in range(n) if not mask>>i&1]
    def reindex(t):
        return sum(bool(t&m)<<i for i,m in enumerate(xx))
    g=set()
    P=[set() for _ in ys]
    for t in f:
        if t&mask:
            assert (t&mask).bit_count()==1
            P[ys.index(t&mask)].add(reindex(t))
        else:
            g.add(reindex(t))
    assert all(sum(t.bit_count()==2 for t in p)==1 for p in P)
    return n-len(ys),g,P

def add(vs):
    acc=set()
    for s in vs:
        acc^=s
    return acc

def quadratic_rank(n,f):
    r=[0]*n
    for q in f:
        if q.bit_count()==2:
            b=q&-q
            c=q^b
            r[b.bit_length()-1]^=c
            r[c.bit_length()-1]^=b
    return n-len(solve(n,((x,0) for x in r))[1])

def fourier(n,g,ps):
    return pow2(-n-len(ps)) * sum(
        gauss(n,lambda u:ev(q,u))
        for l in range(1<<len(ps))
        for q in [add([g]+[p for j,p in enumerate(ps) if l>>j&1])]
    )

def restrict_q(n,poly,o,U):
    def value(x):
        z=o
        for i,u in enumerate(U):
            if x>>i&1:
                z^=u
        return ev(poly,z)
    c,l,q=qform(len(U),value)
    return set(q)|{1<<j for j in range(len(U)) if l>>j&1}|({0} if c else set())

def affine_quotient(n,g,ps):
    s=0
    while ps:
        cols=sorted(set().union(*ps))
        high=[t for t in cols if t.bit_count()==2]
        _,rels=solve(len(ps), ((sum((t in p)<<i for i,p in enumerate(ps)),0) for t in high))
        if not rels:
            return n,g,ps,s
        eq=[]
        for v in rels:
            q=add([p for i,p in enumerate(ps) if v>>i&1])
            assert all(t.bit_count()<=1 for t in q)
            eq.append((sum(t for t in q if t),int(0 in q)))
        sol=solve(n,eq)
        if sol is None:
            return None
        o,U=sol
        piv={}
        keep=[]
        for i,p in enumerate(ps):
            v=sum((t in p)<<j for j,t in enumerate(high))
            while v:
                j=v.bit_length()-1
                if j in piv:
                    v^=piv[j]
                else:
                    piv[j]=v
                    keep.append(p)
                    break
        assert len(keep)+len(rels)==len(ps)
        s+=n-len(U)
        g=restrict_q(n,g,o,U)
        ps=[restrict_q(n,p,o,U) for p in keep]
        n=len(U)
    return n,g,ps,s

def exact_circuit(n,gates,target):
    v=[1]+[0]*((1<<n)-1)
    H=0
    for op,*ww in gates:
        if op=='H':
            H+=1
            m=1<<ww[0]
            for i in range(1<<n):
                if not i&m:
                    x,y=v[i],v[i^m]
                    v[i],v[i^m]=x+y,x-y
        else:
            m=sum(1<<w for w in ww)
            for i in range(1<<n):
                if i&m==m:
                    v[i]=-v[i]
    assert sum(x*x for x in v)==1<<H
    return Fraction(sum(sign(i>>target)*x*x for i,x in enumerate(v)),1<<H)

def random_echoes():
    rng=Random(332)
    maxn=0
    for _ in range(100):
        n=rng.randrange(1,5)
        p=rng.randrange(n)
        U=[]
        triples=0
        for j in range(rng.randrange(1,8)):
            a=rng.randrange(3)
            if a==2 and n>=3 and triples<2:
                U.append(('T',*rng.sample(range(n),3)))
                triples+=1
            else:
                U.append((('P' if a==0 else 'H'),rng.randrange(n)))
        E=U+[('P',p)]+list(reversed(U))
        N,H,f=path_echo(n,list(pad(E)))
        n0,g,ps=split(N,f)
        assert len(ps)==2*triples
        assert all(t.bit_count()<=2 for t in g)
        out=pow2(N-H//2)*fourier(n0,g,ps)
        assert out==exact_circuit(n,U,p)
        decomp=affine_quotient(n0,g,ps)
        if decomp is None:
            assert not out
        else:
            k,q,rs,s=decomp
            assert out==pow2(N-H//2-s)*fourier(k,q,rs)
        maxn=max(N,maxn)
    return maxn

def random_quotients():
    rng=Random(3322)
    sizes=range(0,8)
    good=0
    for n in sizes:
        terms=[sum(1<<x for x in q) for i in range(3) for q in combinations(range(n),i)]
        for _ in range(24):
            g={t for t in terms if rng.randrange(2)}
            ps=[{t for t in terms if rng.randrange(3)==0} for _ in range(rng.randrange(7))]
            s1=pow2(-n)*sum(sign(ev(g,x)) for x in range(1<<n) if all(not ev(p,x) for p in ps))
            assert s1==fourier(n,g,ps)
            decomp=affine_quotient(n,g,ps)
            if decomp is None:
                assert not s1
            else:
                k,q,rs,s=decomp
                assert s1==pow2(-s)*fourier(k,q,rs)
                good+=1
    return good

def certificate_test():
    # A synthetic exact phase family, *not* a claimed circuit normalization.
    r,L=23,50
    # For each nonzero multiplier use the prefix identifying its first nonzero bit.
    # Its own L-pair polar is untouched by all later multiplier choices.
    omitted=0
    rank_cert=set()
    for j in range(r):
        p={0}|{3<<(2*i) for i in range(L)}
        rank=quadratic_rank(2*L,p)
        assert rank==2*L
        rank_cert.add(rank)
        omitted+= (1<<(r-j-1))*pow2(-rank//2)
    assert len(rank_cert)==1 and omitted < pow2(-26)
    exact=(1-pow2(-L))**r # global scale 2^r, cancels Fourier factor 2^-r
    assert abs(1-exact) <= omitted
    return r,2*r*L,omitted

def gowers_test():
    c=0
    for a in range(8):
        for b in range(8):
            vals=[((a>>i)&(b>>j)&1)^((b>>i)&(a>>j)&1) for i,j in combinations(range(3),2)]
            c+=not any(vals)
    assert c==22
    # Attach identity W per triple, then syntactic readout-cone parity fan-in.
    for r in range(1,7):
        U=[]
        for j in range(r):
            tr=1+3*j,2+3*j,3+3*j
            H=[('H',v) for v in tr]
            U+=H+[('T',*tr)]+H+H+[('T',*tr)]+H
        for j in range(1,3*r+1):
            U+=[('H',0),('C',0,j),('H',0)] # C here is a diagonal CZ
        n,H,f=path_echo(1+3*r,U+[('P',0)]+list(reversed(U)))
        cq=[t for t in f if t.bit_count()==3]
        assert len(cq)==4*r and add([{t} for t in cq])==set(cq)
        assert sum(t.bit_count() for t in cq)==sum(cq).bit_count()
        if r<=2:
            assert exact_circuit(1+3*r,U,0)==1
    return Fraction(c,64)

def main():
    n=random_echoes()
    q=random_quotients()
    r,x,err=certificate_test()
    g=gowers_test()
    print("PASS 100 physical echoes, up to",n,"path bits;",q,
          "consistent affine quotients; certificate",r,x,err,
          "; Gowers local probability",g)

if __name__=="__main__":
    main()
