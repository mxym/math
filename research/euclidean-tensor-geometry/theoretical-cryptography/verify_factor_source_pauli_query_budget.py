"""Source-aware Pauli phase orbits and exact readout certificates."""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from random import Random
from verify_factor_nonflat_prefix_autocorrelation import (
    adj_pauli, direct_firsttwo_x, frozen_matchings, mask, parity,
    raw_physical, walsh, x_autocorr)

if not __debug__:
    raise RuntimeError("Run without -O")


def build_obs(n,M,d,lo):
    t=1<<(n//2)
    O={(t,0) if d&1 else (0,t):1}
    den=1
    for j in reversed(range(lo,d)):
        act=0
        for a,b in O:act|=a|b
        for g in M[j%3]:
            if act&mask(g):
                O=adj_pauli(O,g,j&1)
                den*=2
    return O,den


def quotient(n,A,B,a):
    S=list(map(mask,A));T=list(map(mask,B))
    def f(x):
        return sum((x&g==g)^((x^a)&g==g) for g in T)&1
    z0=f(0)
    basis={};ker=[]
    for M in S:
        s=a&M
        if not s:continue
        w=f(s)^z0
        u=sum(1<<j for j in range(n) if (f(1<<j)^f(s^(1<<j)))!=w)
        while u and (j:=u.bit_length()-1) in basis:
            u0,s0=basis[j]
            u^=u0;s^=s0
        if u:basis[u.bit_length()-1]=u,s
        else:ker.append((s,f(s)^z0))
    P=sorted(basis.items(),reverse=True)
    def reduce(b):
        if any(((s&b).bit_count()&1)!=w for s,w in ker):
            return None
        x=b;s=0
        for j,(u,w) in P:
            if x>>j&1:x^=u;s^=w
        return x,(-1)**(f(s)^z0^(b&s).bit_count())
    energy=F(1)
    for M in S:
        energy*=F(3 if a&M else 11,4)
    price=2**(len(S)-len(basis)-len(ker))*3**(len(basis)+len(ker))
    return reduce,energy/(1<<len(basis)),price


def grouped(n,M,d):
    O,D=build_obs(n,M,d,2)
    cache={};cs=defaultdict(dict);before=0
    for (b,a),v in O.items():
        if a not in cache:
            cache[a]=quotient(n,M[0],M[1],a)
        h=cache[a][0](b)
        if h is not None:
            before+=1
            r,s=h
            cs[a][r]=cs[a].get(r,0)+parity(a&b)*s*v
    cs={a:{b:F(c,D) for b,c in T.items() if c} for a,T in cs.items()}
    return {a:T for a,T in cs.items() if T},cache,len(O),before


def root_band(Fx):
    if not Fx:return F(0),F(0)
    d=1<<44
    x=isqrt((Fx.numerator*d*d)//Fx.denominator)
    return F(x,d),F(x+1,d)


def diagonal_query(A,b):
    count=sum(bool(mask(G)&b) for G in A)
    return F(1,1<<count)


def bracket(M,cs,cache,query):
    s=t=F(0)
    for a,C in cs.items():
        e=cache[a][1];p=F(0)
        for b,v in C.items():
            if not a or (a,b) in query:
                z=x_autocorr(M[0],M[1],a,b)[0] if a else diagonal_query(M[0],b)
                e-=z*z;s+=z*v
            else:
                p+=v*v
        assert e>=0
        t+=root_band(e*p)[1]
    return s,t


def necessary_radius(cs,cache,Budget):
    """Optimistic fractional coverage: one paid query clears an entire row."""
    costs=[];full=0
    for a,C in cs.items():
        if not a:continue # All diagonal queries may be furnished for free.
        e,w=cache[a][1:]
        x,y=root_band(e*sum(z*z for z in C.values()))
        costs.append((y/w,x,y,w))
        full+=w*len(C)
    bound=sum(q[1] for q in costs)
    for f,_,_,w in sorted(costs,reverse=True):
        used=min(Budget,w)
        bound-=used*f;Budget-=used
        if not Budget:break
    return max(F(0),bound),full


def verify():
    rng=Random(2026120112)
    rows=0;n=6;N=1<<n
    for _ in range(12):
        M=[]
        for j in range(3):
            w=rng.sample(range(n),n)
            M.append([tuple(w[i:i+3]) for i in range(0,n,3)])
        v,D=direct_firsttwo_x(n,M[0],M[1])
        for a in range(N):
            mat=[F(q,D) for q in walsh([v[x]*v[x^a] for x in range(N)])]
            r,e,_=quotient(n,*M[:2],a)
            checked=set()
            for b in range(N):
                test=r(b)
                if test is None:
                    assert not mat[b]
                else:
                    b0,s=test
                    assert mat[b]==s*mat[b0]
                    checked.add(b0)
            assert sum(mat[b]**2 for b in checked)==e
            rows+=1
        d=rng.choice((3,4,5))
        C,W,_,_=grouped(n,M,d)
        full=[(a,b) for a,V in C.items() for b in V]
        expected=raw_physical(n,M,d)
        z,e=bracket(M,C,W,set(full[:5]))
        assert abs(expected-z)<=e
        z,e=bracket(M,C,W,set(full))
        assert expected==z and e==0

    print("independent exact phase-orbit rows:",rows)
    for n,d in [(15,16),(18,10)]:
        M=frozen_matchings(n);Cap=1<<(n-2)
        for short in (4,5):
            C,W,before,nz=grouped(n,M,short)
            u,v=necessary_radius(C,W,Cap)
            red=sum(len(G) for G in C.values())
            if short==4:
                ans,rad=bracket(M,C,W,{(a,b) for a,G in C.items() for b in G})
                assert rad==0 and ans=={15:F(347,2048),18:F(697,4096)}[n]
                assert v<=Cap
            else:
                assert (before,nz,red)=={15:(452,412,412),18:(1144,1144,1088)}[n]
                assert u>({15:F(679,1000),18:F(1031,1000)}[n])
            print(n,"prefix",short,"raw/after-zero/after-orbit",before,nz,red,
                  "nonfree query leaves",v,"budget",Cap,"lower certificate radius",float(u))
        O,D=build_obs(n,M,d,d-4)
        assert len(O)=={15:159137,18:210985}[n] and len(O)>Cap
        print(n,d,"original endpoint: terminal-four raw support",len(O),"over",Cap)
    print("Original full suffix not propagated to prefix or readout evaluated.")


if __name__=="__main__":
    verify()
