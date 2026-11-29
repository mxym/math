#!/usr/bin/env python3
"""Exact finite regressions for terminal-mass sign recovery."""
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

def unitary_tests():
    count=0
    rng=random.Random(1861)
    for m,q in product(range(1,5),(F(1,7),F(1,11),F(3,17),F(1,29))):
        O=reflected(m,sphere(q,q/3))
        assert combos(O,O)=={IDENT:ONE}
        L=l1_reals(O)
        a0=max(O,key=lambda k:abs(O[k][0]))
        a=abs(O[a0][0])
        P={a0:(1 if O[a0][0]>=0 else -1,0)}
        for cut in [F(1,5),F(1,10),F(1,20),F(1,80),F(1,160),F(1,1024)]:
            S={k for k,v in O.items() if abs(v[0])>=cut or (k!=a0 and rng.randrange(9)==0)}
            assert a0 in S
            A={k:v for k,v in O.items() if k in S}
            B={k:v for k,v in O.items() if k not in S}
            r=max((abs(v[0]) for v in B.values()),default=0)
            E=combos(P,A)
            assert E.pop(IDENT)==(a,0)
            d=l1_reals(A)-a
            assert norm_l1_complex(E)==d
            realpart={k:(z[0],0) for k,z in E.items()}
            assert l1_reals(realpart)<=(d*d+3*L*r*len(S))/(2*a)
            A2=combos(A,A)
            A2[IDENT]=add(A2.get(IDENT,ZERO),(-1,0))
            assert max((abs(z[0])+abs(z[1]) for z in A2.values()),default=0)<=3*L*r
            # Evaluate the column in integer basis masks on the all-zero state.
            Aq={}
            Bq={}
            for src,Oq in [(A,Aq),(B,Bq)]:
                for (x,z),c in src.items():
                    Oq[x]=add(Oq.get(x,ZERO),mul(PHASE[(x&z).bit_count()%4],c))
            assert sum(abs(v[0])+abs(v[1]) for v in Bq.values())<=l1_reals(B)
            # Multiplication of an aligned amplitude by the phase of P supplies
            # a direct check of the coefficient bound before dropping imaginary parts.
            align=mul(conj(mul(P[a0],PHASE[(a0[0]&a0[1]).bit_count()%4])),
                      Aq[a0[0]])[0]
            assert align>=a-(d*d+3*L*r*len(S))/(2*a)
            count+=1
    return count

def multiscale_tests():
    rng=random.Random(1869)
    count=0
    for n in [8,40,256,695]:
        for jmax in [5,11,18,26]:
            for _ in range(10):
                true=[F(rng.randrange(-128,129),2**rng.randrange(7,25)) for _ in range(n)]
                ts=[F(1,2**j) for j in range(3,jmax+3)]
                Y=ts[-1]/4
                approx=[x+Y*rng.randrange(-4,5)/4 for x in true]
                sels=[{i for i,b in enumerate(approx) if abs(b)>=t} for t in ts]
                L=sum(abs(x) for x in true)
                budgets=[t*len(S) for t,S in zip(ts,sels)]
                assert sum(budgets)<=F(8,3)*L
                idx=min(range(jmax),key=lambda i:budgets[i])
                t=ts[idx]
                S=sels[idx]
                assert F(5,4)*t*len(S)<=F(10,3)*L/jmax
                assert max((abs(x) for i,x in enumerate(true) if i not in S),default=0)<=F(5,4)*t
                count+=1
    return count

def slack_tests():
    worst_L=F(7,5)
    worst_a=F(5,7)
    assert 2*worst_a-worst_L==F(1,35)
    assert worst_L-F(1,3)+F(1,100)-worst_a<F(3,8)
    assert 2/(1+worst_a)+1/(2*worst_a)<2
    assert F(1,4)+2*worst_L/100+3*worst_L/(200*worst_a)<1
    for nu in [F(1,600),F(1,73),F(1,20),F(2,7)]:
        J=1+int(400*worst_L/nu)
        t=nu/125
        assert F(5,4)*t<=nu/100
        assert F(10,3)*worst_L/J<nu/100
    return 8

def static_tests():
    # Q(sqrt2) evaluation, with the signs of all coefficient classes known.
    c=F(1,3)
    q=(0,F(2,3))
    assert 2*q[1]*q[1]+c*c==1
    def a(x,y): return (x[0]+y[0],x[1]+y[1])
    def sc(k,x): return (k*x[0],k*x[1])
    for m in range(1,13):
        M=1<<m
        apos=a(ONE,sc(F(1,M),a(q,(-1,0))))
        aneg=sc(F(1,M),a(ONE,sc(-1,q)))
        cabs=(c/M,0)
        sumabs=a(a(apos,sc(M-1,aneg)),sc(M,cabs))
        expect=a(a((2+c,0),sc(-1,q)),sc(F(-2,M),a(ONE,sc(-1,q))))
        assert sumabs==expect
        assert M*(2*c/M)**2==4*c*c/M
        assert sum(c/M for _ in range(M))==c
    return 12

if __name__=="__main__":
    print("PASS",unitary_tests(),"coefficient/column checks,",multiscale_tests(),"multiscale lists,",
          slack_tests(),"rational slack checks,",static_tests(),"sharp static pairs")
