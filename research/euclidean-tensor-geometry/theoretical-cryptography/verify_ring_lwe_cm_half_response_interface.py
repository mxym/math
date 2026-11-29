#!/usr/bin/env python3
"""Exact synthetic trace and quotient checks for the CM response chart."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

def add(u,v):
    return tuple(x+y for x,y in zip(u,v))

def scale(u,c):
    return tuple(c*x for x in u)

def tr(a):
    return list(map(list,zip(*a)))

def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]

def mv(a,u):
    return tuple(sum(x*y for x,y in zip(row,u)) for row in a)

def mul(a,b):
    return tr([list(mv(a,col)) for col in zip(*b)])

def inv(a):
    n=len(a)
    z=[list(map(Q,row))+e for row,e in zip(a,eye(n))]
    for j in range(n):
        k=next(k for k in range(j,n) if z[k][j])
        z[j],z[k]=z[k],z[j]
        v=z[j][j]
        z[j]=[x/v for x in z[j]]
        for k in range(n):
            if k!=j:
                v=z[k][j]
                z[k]=[a-v*b for a,b in zip(z[k],z[j])]
    return [row[n:] for row in z]

def integral(u):
    return all(Q(x).denominator==1 for x in u)

def block(a,b,c,d):
    return [x+y for x,y in zip(a,b)]+[x+y for x,y in zip(c,d)]

def mod1(u):
    return tuple(x%1 for x in u)

def test():
    rng=Random(5351738)
    containing=0; dualcases=0; finite=0; pairs=0; wild=0
    # e,D,imaginary denominator field sqrt(e) when shared; all D are squarefree.
    for e,D,special in ((2,3,False),(3,7,False),(5,11,False),(13,23,False),
                        (2,6,True),(3,21,True),(5,15,True)):
        if e%4==1:
            # u=(1+sqrt(e))/2, with u^2=param+u.
            p,q=(e-1)//4,1
            invroot=(Q(-1,e),Q(2,e))
        else:
            p,q=e,0
            invroot=(Q(0),Q(1,e))
        gf=[[Q(2),Q(q)],[Q(q),Q(q*q+2*p)]]
        df=int(gf[0][0]*gf[1][1]-gf[0][1]**2)
        B=gcd(D,df); m0=2*B
        O2=[[Q(0),Q(0)] for _ in range(2)]
        I=eye(2)
        def productF(x,y):
            return (x[0]*y[0]+p*x[1]*y[1],
                    x[0]*y[1]+x[1]*y[0]+q*x[1]*y[1])
        def productK(x,y):
            a,b=x[:2],x[2:]
            u,v=y[:2],y[2:]
            return (add(productF(a,u),scale(productF(b,v),-D))
                  + add(productF(a,v),productF(b,u)))
        def multF(u):
            return tr([list(productF(u,v)) for v in zip(*I)])
        g=block([list(scale(row,2)) for row in gf],O2,O2,
                [list(scale(row,2*D)) for row in gf])
        # A concrete split-basis enlarged suborder: A + omega A.
        wa=(Q(1,2),Q(0))
        wb=scale(invroot,Q(1,2)) if special else (Q(1,2),Q(0))
        assert integral(scale(wa,2))
        assert integral(add(productF(wa,wa),scale(productF(wb,wb),D)))
        R0=block(I,multF(wa),O2,multF(wb))
        assert all(integral(c) for c in zip(*inv(R0)))  # O contained in R0
        assert all(integral(scale(c,m0)) for c in zip(*R0))
        if special:
            assert not integral(scale(wb,2)) and integral(scale(wb,m0))
            wild+=1
        for i in range(1100):
            if i%2==0:
                x=mv(R0,[rng.randint(-4,4) for _ in range(4)])
            else:
                x=tuple(Q(rng.randint(-6,6),rng.choice((1,2,3,4,5,6,8,9,10,12)))
                        for _ in range(4))
            a,b=x[:2],x[2:]
            if integral(scale(a,2)) and integral(add(productF(a,a),scale(productF(b,b),D))):
                assert integral(scale(a,2)) and integral(scale(b,2*B))
                containing+=1
        odual=inv(g)
        a_dual_half=[list(scale(row,Q(1,2))) for row in inv(gf)]
        rdual=mul(odual,inv(tr(R0)))
        assert mul(mul(tr(R0),g),rdual)==eye(4)
        assert rdual[:2]==[row+[0,0] for row in a_dual_half]
        mat=mul(inv(rdual),odual)
        assert all(integral(scale(col,m0)) for col in zip(*mat))
        for i in (2,3):
            assert integral(scale([row[i] for row in mat],m0))
            dualcases+=1
        costs=Counter(mod1(mv(mat,digit)) for digit in product(range(m0),repeat=4))
        assert len(set(costs.values()))==1
        assert sum(costs.values())==m0**4
        # The quotient cardinality agrees with the explicit determinant of R0.
        det_b=R0[2][2]*R0[3][3]-R0[2][3]*R0[3][2]
        assert Q(len(costs))==1/abs(det_b)
        finite+=m0**4
        for mod in (3,5,7,9,11,15,25):
            if gcd(mod,m0)!=1:
                continue
            u=pow(m0,-1,mod)
            for _ in range(12):
                a=mv(R0,[rng.randint(-6,6) for _ in range(4)])
                o=scale(a,u*m0)
                assert integral(o)
                assert integral(mv(inv(R0),scale(add(o,scale(a,-1)),Q(1,mod))))
                s=mv(odual,[rng.randint(-6,6) for _ in range(4)])
                sr=scale(s,u*m0)
                assert integral(mv(inv(rdual),sr))
                coarse_shift=scale(add(productK(o,sr),scale(productK(o,s),-1)),Q(1,mod))
                assert integral(mv(g,coarse_shift))
                assert integral(mv(inv(a_dual_half),coarse_shift[:2]))
                pairs+=1
    print("PASS integral points / imaginary inclusion / finite fiber representatives / paired labels / ramified examples:",
          containing,dualcases,finite,pairs,wild)

if __name__=="__main__":
    test()
