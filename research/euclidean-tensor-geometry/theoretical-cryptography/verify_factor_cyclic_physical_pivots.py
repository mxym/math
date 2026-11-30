"""Symbolic bounded cyclic pivot checks and independent-selector return amplitudes."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_fixed_affine_guard_search import ix, odd, out, subst

def anf_bits(N, fn):
    a=[int(fn(v)) for v in range(1<<N)]
    for i in range(N):
        for v in range(1<<N):
            if v>>i&1:a[v]^=a[v^(1<<i)]
    return {v for v,e in enumerate(a) if e}

def product(P,Q):
    a=set()
    for x in P:
        for y in Q:
            a.symmetric_difference_update({x|y})
    return a

def masks(n,d):
    return [sum(1<<i for i in R) for k in range(d+1)
        for R in combinations(range(n),k)]

def fixed_eq(P,b,local):
    # Block candidate fixed to b in the low 'local' coordinates.
    F=set()
    mask=(1<<local)-1
    for t in P:
        if (t&mask)&~b==0:
            F.symmetric_difference_update({t>>local})
    return F

def compile_block(C,local,n,cap):
    I=[]
    for a in range(1<<local):
        R={0}
        for p in C:
            R=product(R,fixed_eq(p,a,local)^{0})
        I.append(R)
    m=1<<local
    overflow=subst(anf_bits(m,lambda j:j.bit_count()>(1<<cap)),I)
    if overflow:
        return None,overflow
    ps=I+[{1<<(n+j)} for j in range(cap)]
    def winner(pattern,bit):
        bits=pattern&((1<<m)-1)
        j=pattern>>m
        a=tuple(ix(bits))
        return j<len(a) and (bit==local or bool(a[j]>>bit&1))
    P=[subst(anf_bits(m+cap,lambda x: winner(x,k)),ps) for k in range(local+1)]
    return P,set()

def direct_tests():
    rng=Random(397);hist=Counter()
    for j in range(90):
        c=1+j%3;n=1+j%4
        if j%4==0:
            a=rng.randrange(1<<n)
            b=rng.randrange(1<<n)
            # Two complementary conditional rows in a true cycle, plus
            # tautological extra coordinate if c=3.
            if c<2:
                C=[{1,2}]
            else:
                C=[{1,6}|({0} if a&1 else set()),
                    {1,2,5}|({0} if b&1 else set())]
                if c==3:
                    # Shift both external coefficients to the third bit index.
                    C=[{((p&3)|((p&4)<<1)) for p in R} for R in C]+[set()]
        else:
            P=masks(c+n,2)
            C=[{t for t in P if rng.randrange(5)==0} for _ in range(c)]
        cap=rng.randrange(c+1)
        actual=[]
        for z in range(1<<n):
            actual.append([a for a in range(1<<c) if not any(out(p,a|(z<<c)) for p in C)])
        T,ov=compile_block(C,c,n,cap)
        assert {z for z,A in enumerate(actual) if len(A)>1<<cap}=={z for z in range(1<<n) if out(ov,z)}
        if T is None:
            assert any(len(A)>1<<cap for A in actual)
            hist["reject"]+=1
            continue
        assert all(len(A)<=1<<cap for A in actual)
        R={t for t in masks(c+n,2) if rng.randrange(4)==0}
        total=0
        for z,A in enumerate(actual):
            signed=sum(1-2*out(R,a|(z<<c)) for a in A)
            new=0
            for ix0 in range(1<<cap):
                w=z|(ix0<<n)
                root=sum(out(P,w)<<k for k,P in enumerate(T[:-1]))
                ok=out(T[-1],w)
                assert ok==int(ix0<len(A))
                if ok:
                    assert root==A[ix0]
                    new+=1-2*out(R,root|(z<<c))
            assert F(signed,1<<c)==F(new,1<<cap)*F(1,1<<(c-cap))
            total+=new
        hist["accepted"]+=1
        hist["accepted with missing indices"]+=int(any(len(A)<1<<cap for A in actual))
        hist["accepted with duplicate count but distinct roots"]+=int(any(len(A)>1 for A in actual))
    assert "reject" in hist and hist["accepted with duplicate count but distinct roots"]
    # Two true roots can cancel exactly.
    T,ov=compile_block([{1,2},set()],2,0,1)
    assert not ov and T==[{1},{1},{0}]
    return dict(hist)

def f_module(t,defect,marker,x,y,z):
    X=[];Y=[]
    p=odd(x&y)
    for i in range(3):
        a,b=x>>(2*i)&1,x>>(2*i+1)&1
        c,d=y>>(2*i)&1,y>>(2*i+1)&1
        s=(z>>i)&1
        phi=a*b if t else a
        psi=c*d if t else d
        X.append(psi^((1^s)*phi))
        Y.append(phi^(s*psi))
    if t and defect:
        q=Y[1]*Y[2]
        X[0]^=q;Y[0]^=q*(z&1)
    if t:
        p^=X[0]*X[1]*X[2]^Y[0]*Y[1]*Y[2]
    else:
        for i in range(3):
            a,b=x>>(2*i)&1,x>>(2*i+1)&1
            c,d=y>>(2*i)&1,y>>(2*i+1)&1
            s=(z>>i)&1
            p^=X[i]*b^Y[i]*c^((1^s)*a*b)^(s*c*d)
        if marker:
            p^=x&1
    return 1-2*p

def cycle_fixture():
    # C=(Y+zX+phi,X+(1+z)Y+psi), index mask 0=Y,1=X,2=z,3=phi,4=psi.
    T,ov=compile_block([{1,6,8},{2,1,5,16}],2,3,0)
    assert not ov and T==[{2,5},{4,2,3},{0}]
    assert all(sum(((Y^s*X^p)==0 and (X^(1^s)*Y^q)==0)
        for X in (0,1) for Y in (0,1))==1
        for s in (0,1) for p in (0,1) for q in (0,1))
    # Derived pair rank-one orientations after linear trace-kernel elimination.
    # A(0)^-1 A_1 = [[0,1],[1,1]] is invertible over F_2.
    assert {v for v in range(4) if not (odd(v&2)|(odd(v&3)<<1))}=={0}
    def val(t,fix,mark):
        return F(sum(f_module(t,fix,mark,x,y,z)
            for x in range(64) for y in range(64) for z in range(8)),32768)
    a,b=val(1,False,False),val(1,True,False)
    assert (a,b)==(F(1,64),F(15,1024))
    assert val(0,True,False)==1 and val(0,False,True)==0
    scaled=[]
    for M in (1,2,5,19):
        n=18*M+2
        assert n//2==(6*M+1)+3*M
        lam=b*a**(M-1)
        assert 1-(1-((1+lam)/2)**2)**4>=F(175,256)>F(2,3)
        assert 1-(1-(lam/2)**2)**4<=lam**2<F(1,3)
        scaled.append((M,n,3*M,n//2))
    return a,b,scaled

if __name__=="__main__":
    print("exact symbolic root capacities and signed comparisons:",direct_tests(),flush=True)
    print("genuine cyclic two-phase returns:",cycle_fixture(),flush=True)
    print("bounded cyclic physical pivot blocks: exact PASS")
