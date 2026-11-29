#!/usr/bin/env python3
"""Exact finite regressions for quantitative terminal-slack sign recovery."""
from fractions import Fraction as F
from itertools import product
import random

if not __debug__:
    raise RuntimeError("Run without -O")

ZERO=(0,0)
ONE=(1,0)
PHASE=(ONE,(0,1),(-1,0),(0,-1))
IDENT=(0,0)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def conj(a): return (a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def simplify(d): return {i:a for i,a in d.items() if a != ZERO}
def combos(A,B):
    out={}
    for (x,z),c in A.items():
        for (u,v),d in B.items():
            a,b=x^u,z^v
            p=((x&z).bit_count()+(u&v).bit_count()-(a&b).bit_count()+2*(u&z).bit_count())%4
            out[(a,b)]=add(out.get((a,b),ZERO),mul(PHASE[p],mul(c,d)))
    return simplify(out)

def l1_reals(A):
    assert all(i==0 for _,i in A.values())
    return sum(abs(r) for r,_ in A.values())

def norm_l1_complex(A):
    # Used only for proxy E, whose coefficients are real or imaginary on each label.
    assert all(not r or not i for r,i in A.values())
    return sum(abs(r)+abs(i) for r,i in A.values())

def sphere(t,u):
    z=1+t*t+u*u
    return ((1-t*t-u*u)/z,2*t/z,2*u/z)

def reflected(m,v):
    x,y,z=v
    assert x*x+y*y+z*z==1
    D=1<<m
    O={}
    X,Y,Z=(1,0),(1,1),(0,1)
    for a in range(D):
        a*=2
        O[(1,a)]=((x-1)/D,0)
        O[(1,a+1)]=(y/D,0)
        O[(0,a+1)]=(z/D,0)
    O[X]=add(O[X],ONE)
    return simplify(O)

def below_lstar(v):
    u=7-3*v
    return u>0 and u*u>8

def plus(A,B):
    out=A.copy()
    for k,v in B.items():
        out[k]=add(out.get(k,ZERO),v)
    return simplify(out)

def column_zero(A):
    out={}
    for (x,z),v in A.items():
        out[x]=add(out.get(x,ZERO),mul(PHASE[(x&z).bit_count()%4],v))
    return simplify(out)

def projected(O,S,L):
    A={k:v for k,v in O.items() if k in S}
    B={k:v for k,v in O.items() if k not in S}
    r=max((abs(v[0]) for v in B.values()),default=0)
    lead=max(O,key=lambda k:abs(O[k][0]))
    a=abs(O[lead][0])
    sign=1 if O[lead][0]>0 else -1
    P={lead:(sign,0)}
    assert lead in S
    C=A.copy()
    C.pop(lead)
    d,b=l1_reals(C),l1_reals(B)
    E=combos(P,C)
    R=E.keys()
    assert IDENT not in R and len(R)==len(C)
    assert not (R & combos(P,B).keys())
    assert not (R & combos(B,P).keys())
    A2=plus(combos(A,A),{IDENT:(-1,0)})
    assert all(sum(map(abs,A2.get(k,ZERO)))<=r*(2*d+b) for k in R)
    assert norm_l1_complex(E)==d
    gamma=(d*d+r*(2*d+b)*len(R))/(2*a)
    realpart={k:(e[0],0) for k,e in E.items()}
    assert l1_reals(realpart)<=gamma
    phase=mul(PHASE[(lead[0]&lead[1]).bit_count()%4],P[lead])
    aligned=mul(conj(phase),column_zero(A).get(lead[0],ZERO))[0]
    assert aligned>=a-gamma
    assert sum(abs(u)+abs(v) for u,v in column_zero(B).values())<=b
    assert sum(v[0]*v[0] for v in B.values())<=L*r

def numeric():
    L,a,d,b,c,r_over_t=F(7,5),F(9,10),F(9,50),F(1,2),F(11,10),F(101,100)
    assert below_lstar(F(1)) and not below_lstar(L)
    assert 2/L-L==F(1,35)
    assert F(101,99)<c
    assert L*F(1,200)<F(99,100)
    assert 190**2 < 200**2*F(99,100)
    assert L-F(1,3)+F(1,100)==F(323,300)
    assert L*r_over_t/200<F(7,500)
    assert (1-F(7,500))/F(323,300)>a and F(323,300)-a<d
    assert L-a==b and F(5,7)>r_over_t/200
    bracket=1-c*b/(2*a)-d*(2/(1+a)+(1+2*c)/(2*a))
    assert bracket>d>F(1,190)
    assert 2*L*r_over_t/(1+a)+F(1,190)<2
    return 12

def projected_tests():
    count=0
    rng=random.Random(19727)
    for m,q in product(range(1,5),(F(1,7),F(1,11),F(3,17),F(1,29))):
        O=reflected(m,sphere(q,q/3))
        assert combos(O,O)=={IDENT:ONE}
        lead=max(O,key=lambda k:abs(O[k][0]))
        for threshold in [F(1,5),F(1,10),F(1,20),F(1,80),F(1,160),F(1,1024)]:
            S={k for k,v in O.items() if abs(v[0])>=threshold or
                 (k!=lead and rng.randrange(4)==0)}
            projected(O,S,l1_reals(O))
            count+=1
    return count

def diagonal_swap(O):
    # Conjugate by H on qubit zero: swap x_0 and z_0 and negate Y there.
    out={}
    for (x,z),(r,i) in O.items():
        diff=(x^z)&1
        out[(x^diff,z^diff)]=((-r,-i) if x&z&1 else (r,i))
    return out

def sign_tests():
    rng=random.Random(1979)
    cases=set()
    for m,s in product(range(1,6),(F(7,40),F(103,600),F(1716,10000),F(171573,10**6))):
        xy,z,_=sphere(s,0)
        O=reflected(m,(xy,0,z))
        assert z>=F(1,3)
        # For any nonzero block size the largest term is the background X.
        L=l1_reals(O)
        if not below_lstar(L):
            continue
        assert combos(O,O)=={IDENT:ONE}
        for flip,ds in product((1,-1),(False,True)):
            V=diagonal_swap(O) if ds else O
            V={k: (flip*v[0],flip*v[1]) for k,v in V.items()}
            lead=max(V,key=lambda k:abs(V[k][0]))
            expect=column_zero(V)[0][0]
            assert abs(expect)>=F(1,3)
            for nu in [F(1,4),F(1,16),F(1,100),F(1,1000),F(1,10**5),F(1,10**7)]:
                if not below_lstar(L+nu):
                    continue
                t=min(F(1,200),nu/20)
                delta=t/100
                for attempt in range(3):
                    proxy=V.copy()
                    error2=F(0)
                    chosen=rng.sample(list(V),min(len(V),3))
                    for k in chosen:
                        error=delta*rng.randrange(-3,4)/9
                        proxy[k]=add(proxy[k],(error,0))
                        error2+=error*error
                    # Add a displaced Pauli label not present in the support.
                    k=(1<<(m+1),rng.getrandbits(m+2))
                    proxy[k]=(delta/4,0)
                    assert error2+(delta/4)**2<=delta**2
                    S={k for k,v in proxy.items() if abs(v[0])>=t}
                    assert S <= V.keys() and lead in S
                    A={k:v for k,v in V.items() if k in S}
                    B={k:v for k,v in V.items() if k not in S}
                    true_readout=column_zero(A).get(0,ZERO)[0]
                    readout=column_zero({k:proxy[k] for k in S}).get(0,ZERO)[0]
                    assert expect*readout>0
                    assert max((abs(v[0]) for v in B.values()),default=0)<=F(101,100)*t
                    assert min(abs(v[0]) for v in A.values())>=F(99,100)*t
                    tau=abs(readout-true_readout)
                    assert tau<F(1,100)
                    if not ds:
                        assert tau<=(l1_reals(A)-abs(V[lead][0])+t)/190
                    cases.add((m,s,flip,ds,nu,attempt))
    assert any(m==5 and nu==F(1,10**7) for m,_,_,_,nu,_ in cases)
    return len(cases)

if __name__=="__main__":
    print("PASS",numeric(),"rational margins,",projected_tests(),"projected splits,",
          sign_tests(),"perturbed sign cases")
