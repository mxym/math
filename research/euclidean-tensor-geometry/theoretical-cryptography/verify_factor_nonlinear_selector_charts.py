"""Exact local nonlinear normal forms and selector-preserving depth certificates."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
from verify_factor_fixed_affine_guard_search import ix, out, rank
from verify_factor_signed_gauss_census import EXPECTED, census, residuals
from verify_factor_physical_signed_cubic_telescope import average, xorf_int

def normalize(P,n):
    C=out(P,0)
    def pol(u,v):return C^out(P,u)^out(P,v)^out(P,u^v)
    B=[1<<i for i in range(n)];A=[]
    while True:
        witness=next(((a,b) for a,b in combinations(B,2) if pol(a,b)),None)
        if witness is None:break
        a,b=witness
        A.extend([a,b])
        B=[v^(a if pol(v,b) else 0)^(b if pol(v,a) else 0)
            for v in B if v!=a and v!=b]
    assert rank(A+B)==n
    ell=lambda x:out(P,x)^C
    u=next((u for u in B if ell(u)),None)
    if u is not None:
        V=[u]+A+[b for b in B if b!=u]
        def transform(z):
            x=xorf_int(V[i] for i in ix(z&~1))
            return x^(u if (z&1)^out(P,x) else 0)
        return transform,{1},F(0)
    V=A+B
    x0=xorf_int((a if ell(b) else 0)^(b if ell(a) else 0)
                for a,b in zip(A[0::2],A[1::2]))
    def transform(z):return x0^xorf_int(V[i] for i in ix(z))
    const=out(P,x0)
    Q={(1<<i)|(1<<(i+1)) for i in range(0,len(A),2)}
    if const:Q.add(0)
    return transform,Q,(-1 if const else 1)*F(2)**(-(len(A)//2))

def check_normal():
    rng=Random(409);C=Counter()
    for j in range(312):
        n=j%8
        P={a for a in range(1<<n) if a.bit_count()<=2 and rng.randrange(3)==0}
        x,Q,w=normalize(P,n)
        assert {x(z) for z in range(1<<n)}==set(range(1<<n))
        assert all(out(P,x(z))==out(Q,z) for z in range(1<<n))
        assert average(P,n)==w
        C[bool(w)]+=1
    return C

def v2(n):
    n=abs(n)
    return (n&-n).bit_length()-1 if n else None

def selector_depth(w,p,n,first,E):
    rows=[]
    for j,(a,b,_) in enumerate(E):
        r=first+j;defect=n-2*r;got=a+b;m=a-b
        if not got:continue
        lower=p-v2(got)-defect
        signed=2*(p-v2(m))-p-defect if m else 0
        rows.append((r,got,m,defect,lower,signed))
    D=max(max(z[4:]) for z in rows)
    assert p-D==2
    # All types below the top can be put on singletons in a 4-slot chart.
    *low,(r,g,m,s,*_)=rows
    assert all(b[3]>=2 for b in low)
    pack=4>>s
    assert g%pack==0 and pack in (2,4)
    nonempty=g//pack+sum(b[1] for b in low)
    assert nonempty<=1<<D
    unused=4*nonempty-sum(b[1] for b in rows)
    assert unused<=(1<<p)-sum(b[1] for b in rows)
    # Every sign pattern on the nonzero rank support fits a quadratic:
    # full 2-bit domain or a line with one free bit.
    assert {int.bit_count(a) for a in range(1<<pack)}==set(range(pack+1))
    return D,nonempty,rows

def signed_digits(v,e):
    j=0;D=[];w=abs(v);sign=(1 if v>0 else -1)
    while w:
        u=2-(w%4) if w%2 else 0
        if u:D.append((sign*u,e-j))
        w=(w-u)//2;j+=1
    assert sum(a*F(2)**(-b) for a,b in D)==v*F(2)**(-e)
    return D

def chain(n,d,probes,quadratic,values):
    slots=list(range(1,d))+[d,d]
    V=[(a,e,i) for i,(v,f) in enumerate(values) for a,e in signed_digits(v,f)]
    V.sort(key=lambda v:-v[1]);Q=[]
    for a,e,tag in V:
        s=next((c for c in slots if 2*e-n+(0 if quadratic else probes)<=c<=e-(2 if quadratic else 0)),None)
        assert s is not None,(n,d,probes,quadratic,a,e,tag)
        slots.remove(s)
        Q.append((a,e,tag,s))
    assert len(Q)+len(slots)==d+1
    assert sum(F(2)**(-s) for *_,s in Q)+sum(F(2)**(-s) for s in slots)==1
    for t,(v,e) in enumerate(values):
        assert sum(a*F(2)**(-b) for a,b,j,c in Q if t==j)==v*F(2)**(-e)
    return len(Q),len(slots)

def local_probe_tests():
    z=0
    for r in range(2,5):
        Q={(1<<i)|(1<<(i+1)) for i in range(0,2*r,2)}
        A={3,1,4};B=(Q^{3})^{1,4}
        assert A^B==Q
        for f,p in ((Q,A),(A,B)):
            acts=(average(f,2*r),average(f^p,2*r),average(p,2*r))
            assert acts==((F(2)**(-r),0,0) if f==Q else (0,F(2)**(-r),0))
            z+=1
    return z

def test_chains():
    s9=[(3309,32),(901,33)]
    s12=[(34425,41),(37717,43)]
    scopes=[(47,17,0,False,s9[:1]),(60,22,0,False,s12[:1]),
            (47,19,1,True,s9),(60,26,1,True,s12),
            (47,20,1,False,s9),(60,27,1,False,s12),
            (47,21,2,False,[(3309,32),(-185,31),(-185,31),(901,33)])]
    return [chain(*a) for a in scopes]

if __name__=="__main__":
    import sys
    assert all(a=="--replay-census" for a in sys.argv[1:])
    if "--replay-census" in sys.argv:
        for w,P,p,d,e in residuals():
            first,C,m,b=EXPECTED[w]
            assert census(P,p,d,e)==([[0,0,0]]*first+C,m,b)
    data=[]
    for w,p,n in [(9,21,26),(12,27,33)]:
        first,E,_,_=EXPECTED[w]
        data.append(selector_depth(w,p,n,first,E))
    assert [q[:2] for q in data]==[(19,27714),(25,893825)]
    assert data[0][2][-2][:3]==(12,3007,19)
    assert data[1][2][-1][:3]==(16,37322,196)
    print("selector-only exact sharp bounds from pinned Gaussian counts:",data,flush=True)
    print("balanced depth-chain allocations:",test_chains(),flush=True)
    assert local_probe_tests()==6
    c=check_normal()
    assert sum(c.values())==312
    print("312 reversible pointwise quadratic (including balanced) normal forms:",c,flush=True)
    print("selector-preserving nonlinear charts: exact PASS")
