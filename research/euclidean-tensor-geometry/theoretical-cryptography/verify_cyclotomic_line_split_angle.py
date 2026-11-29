#!/usr/bin/env python3
"""Small trace, Fourier, and endpoint tests for the line-angle theorem."""
from cmath import exp
from fractions import Fraction
from itertools import product
from math import pi, sin, cos, sqrt, prod
from random import Random

R=Random(507190)

def group(ps):
    return list(product(*map(range,ps)))

def make_tensor(ps,free):
    base=group(tuple(p-1 for p in ps))
    out={}
    for a in group(ps):
        out[a]=sum(c*prod(int(x==y)-int(x==p-1) for x,y,p in zip(a,u,ps))
                   for u,c in zip(base,free))
    return out

def facts(ps):
    pts=group(ps)
    nonzero=[a for a in pts if all(a)]
    tr={a:prod((p-1 if x==0 else -1) for p,x in zip(ps,a)) for a in pts}
    matrix={k:{a:prod(exp(2j*pi*x*y/p) for x,y,p in zip(a,k,ps)) for a in pts}
                  for k in pts}
    return pts, nonzero, tr, matrix

def nA(c,ps,nonzero,M):
    return sum(abs(sum(M[k][a]*v for a,v in c.items() if v))
                   for k in nonzero)/prod(ps)

def line_checks():
    counts=0
    for s in ((3,),(7,),(3,5),(3,5,7),(3,5,11)):
        pts,nonzero,tr,M=facts(s)
        d=prod(p-1 for p in s)
        for j in range(12):
            free=[R.randrange(-2,3) for _ in range(d)]
            c=make_tensor(s,free)
            z=(0,)*len(s)
            assert c[z]==free[0]
            trace=Fraction(sum(v*tr[a] for a,v in c.items()),prod(s))
            assert trace==free[0]
            for k in pts:
                if all(k):
                    continue
                assert abs(sum(v*M[k][a] for a,v in c.items()))<1e-11
            counts+=1
    return counts

def one_factor_small():
    scans=0
    for p in (3,5,7,11):
        _,nonzero,_,M=facts((p,))
        minval=2/p*cos(pi/(2*p))/sin(pi/(2*p))
        opt=0
        for v in product((-1,0,1),repeat=p-1):
            if sum(v) != -1:
                continue
            c={(0,):1,**{(i,):x for i,x in enumerate(v,1)}}
            A=nA(c,(p,),nonzero,M)
            assert A>=minval-1e-11
            if A<minval+1e-11:
                assert sum(x!=0 for x in v)==1
                opt+=1
            scans+=1
        assert opt==p-1
    return scans

def two_factor_small():
    ps=(3,5)
    _,nonzero,_,M=facts(ps)
    bound=prod(2/p*cos(pi/(2*p))/sin(pi/(2*p)) for p in ps)
    shapes=opts=0
    for v in product((-1,0,1),repeat=prod(p-1 for p in ps)-1):
        c=make_tensor(ps,(1,)+v)
        if max(map(abs,c.values()))>1:
            continue
        A=nA(c,ps,nonzero,M)
        assert A>=bound-1e-11
        if A<bound+1e-11:
            assert sum(t!=0 for t in c.values())==4
            opts+=1
        shapes+=1
    assert opts==8
    return shapes,opts

def mixed_phases():
    n=32768
    w=[(2*k+1)*pi/n for k in range(n)]
    out=0
    for exps,cs in [((0,5),(1,-1)),((2,9),(2,2j)),
                    ((0,1,4),(1,1,-1)),((1,3,8),(2j,1,-1j)),
                    ((-5,-2,1,4),(2,1j,-1,2j))]:
        j,k=exps[0],exps[-1]
        b,c=cs[0]/abs(cs[0]),cs[-1]/abs(cs[-1])
        U=[]
        for t in w:
            z=b*exp(1j*j*t)+c*exp(1j*k*t)
            U.append(z/abs(z) if z else 1.)
        # Discontinuous test gives a conservative Riemann-sum check.
        for l,target in [(j,2/pi*b),(k,2/pi*c)]:
            coeff=sum(z*exp(-1j*l*t) for z,t in zip(U,w))/n
            assert abs(coeff-target)<8e-4
        for l in range(j+1,k):
            coeff=sum(z*exp(-1j*l*t) for z,t in zip(U,w))/n
            assert abs(coeff)<8e-4
        val=sum(abs(sum(c*exp(1j*a*t) for a,c in zip(exps,cs))) for t in w)/n
        lower=2/pi*(abs(cs[0])+abs(cs[-1]))
        if len(exps)==2:
            assert abs(val-lower)<1e-5
        else:
            assert val>lower+1e-3
        out+=k-j+1
    return out

if __name__=="__main__":
    print("PASS trace and zero-frequency arrays:",line_checks())
    print("PASS one-factor norm scans:",one_factor_small())
    print("PASS two-factor norm scans and minimizers:",*two_factor_small())
    print("PASS endpoint and empty middle coefficient quadratures:",mixed_phases())
