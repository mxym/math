#!/usr/bin/env python3
"""Exact truncated-ring replay of the quaternion jet receiver."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


ONE=(F(1),F(0),F(0),F(0))
ZERO=(F(0),)*4
I=(F(0),F(1),F(0),F(0))
J=(F(0),F(0),F(1),F(0))
K=(F(0),F(0),F(0),F(1))


def qmul(a,b):
    w,x,y,z=a
    W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)


def qadd(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,b):
    return tuple(x*b for x in a)


def qconj(a):
    return a[0],-a[1],-a[2],-a[3]


def s_add(a,b):
    return tuple(qadd(x,y) for x,y in zip(a,b))


def s_scale(a,b):
    return tuple(scale(x,b) for x in a)


def s_mul(a,b):
    out=[]
    for k in range(len(a)):
        z=ZERO
        for j in range(k+1):
            z=qadd(z,qmul(a[j],b[k-j]))
        out.append(z)
    return tuple(out)


def s_conj(a):
    return tuple(qconj(x) for x in a)


def normed(a):
    n=len(a)
    p=s_mul(a,s_conj(a))
    assert p[0]==ONE and all(x[1:]==(0,0,0) for x in p)
    b=[ONE]+[ZERO]*(n-1)
    for k in range(1,n):
        t=s_mul(p,s_mul(b,b))[k]
        b[k]=scale(t,F(-1,2))
    ans=s_mul(a,b)
    assert s_mul(ans,s_conj(ans))==(ONE,)+(ZERO,)*(n-1)
    return ans


def word(L,U,order,point):
    d=len(L)
    z=L
    ident=(ONE,)+(ZERO,)*(d-1)
    for j in order:
        a,b=point[j]
        z=s_mul(z,s_add(s_scale(ident,a),s_scale(U[j],b)))
    return z


def topo(D):
    rem=set(range(len(D)))
    ans=[]
    while rem:
        f=max(j for j in rem if not any(j in D[i] for i in rem))
        rem.remove(f)
        ans.append(f)
    return ans


def extract(L, singles, pairs):
    L=normed(L)
    U=[]
    for s in singles:
        z=s_mul(s_conj(L),s)
        U.append(normed(tuple((F(0),*t[1:]) for t in z)))
    n=len(U)
    D=[set() for i in range(n)]
    ambiguous=0
    for i,j in combinations(range(n),2):
        a=s_mul(L,s_mul(U[i],U[j]))==pairs[i,j]
        b=s_mul(L,s_mul(U[j],U[i]))==pairs[i,j]
        assert a or b
        if a and not b:
            D[i].add(j)
        elif b and not a:
            D[j].add(i)
        else:
            ambiguous+=1
    return L,U,topo(D),ambiguous


def run():
    rng=Random(149357)
    ambiguous=changed=coefs=0
    for d in range(1,8):
        for _ in range(24):
            n=rng.randrange(2,9)
            def v(imag=False):
                return tuple(F(0) if imag and k==0 else F(rng.randrange(-3,4),7+k)
                             for k in range(4))
            L=normed((ONE,)+tuple(v() for j in range(d)))
            U=[]
            for i in range(n):
                if i and i%3==2:
                    U.append(U[-1])
                else:
                    z=[F(0)]*4
                    z[rng.randrange(1,4)]=F(rng.choice((-1,1)))
                    U.append(normed((tuple(z),)+tuple(v(imag=True) for j in range(d))))
            actual=list(range(n))
            rng.shuffle(actual)
            h=[(F(1),F(0))]*n
            def entry(mark):
                e=h[:]
                for i in mark:
                    e[i]=(F(0),F(1))
                return word(L,U,actual,e)
            L1,U1,p,am=extract(entry([]),[entry([j]) for j in range(n)],
                               {(i,j):entry([i,j]) for i,j in combinations(range(n),2)})
            assert L1==L and U1==U
            for _ in range(4):
                pts=[rng.choice(((F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),
                                 (F(5,13),F(-12,13)))) for j in range(n)]
                assert word(L,U,actual,pts)==word(L1,U1,p,pts)
                coefs+=d+1
            ambiguous+=am
            changed+=(p!=actual)
    assert ambiguous and changed
    print("evaluated coefficients, ambiguous pairs, changed extensions:",
          coefs,ambiguous,changed)


def high_order_order():
    for d in range(2,9):
        ident=(ONE,)+(ZERO,)*d
        A=(I,)+(ZERO,)*d
        B=normed((I,)+(ZERO,)*(d-1)+(J,))
        x=s_mul(A,B)
        y=s_mul(B,A)
        assert x[:d]==y[:d] and x[d]!=y[d]
        assert s_mul(ident,x)==x
    d0={(1,0):F(1,2),(0,1):F(1,2)}
    bad={}
    for a,u in d0.items():
        for b,v in d0.items():
            dif=tuple(x-y for x,y in zip(a,b))
            bad[dif]=bad.get(dif,F(0))+u*v
    assert bad[(1,-1)]==F(1,4) and bad[(-1,1)]==F(1,4)
    print("last-jet-only order constraints and mixed norm coefficients:",7,2)


if __name__=="__main__":
    run()
    high_order_order()
    print("PASS")
