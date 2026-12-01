#!/usr/bin/env python3
"""Exact checks of symbolic signed phase paths and guard sampling."""
from fractions import Fraction as F
from itertools import product
from random import Random


def sign(v):
    return 1-2*(v%2)


def dot(a,b):
    return (a&b).bit_count()%2


def mv(rows,x):
    return sum(dot(row,x)<<i for i,row in enumerate(rows))


def trmv(rows,x):
    return (rows[0]*(x&1)) ^ (rows[1]*(x>>1&1)) ^ (rows[2]*(x>>2&1))


def basis(v):
    for a,b in product(range(1,8),repeat=2):
        if len({mv((v,a,b),x) for x in range(8)})==8:
            return (v,a,b)
    raise AssertionError("zero pivot")


def local_test():
    for v in range(1,8):
        R=basis(v)
        for ell in range(1,8):
            if not dot(v,ell):
                continue
            le=mv(R,ell)
            out={}
            for u,w in product(range(2),repeat=2):
                t=(((le>>1)&1)*u ^ ((le>>2)&1)*w) + 2*u + 4*w
                d=trmv(R,t)
                assert d not in out
                out[d]=F(sign(dot(mv(R,7),t)+u+w+u*w),2)
            for d in range(8):
                j=F(sum(sign((y==7)+(y^ell==7)+dot(y,d)) for y in range(8)),8)
                assert j==out.get(d,0)
    # No coordinate is forced, but the linear combination of the first two is.
    assert all(dot(3, u+2*(1^u)+4*v)==1 for u,v in product(range(2),repeat=2))
    print("all local pivot-coordinate tables, including pivots not equal to a port")


def pxor(*factors):
    zz=set()
    for f in factors:
        zz ^= f
    return zz


def pmul(f,g):
    z=set()
    for a,b in product(f,g):
        c=a|b
        if c in z:
            z.remove(c)
        else:
            z.add(c)
    return z


def comb(rows,p):
    res=set()
    for f,m in zip(p,range(len(p))):
        if rows>>m&1:
            res ^= f
    return res


def testbit(p,a):
    return sum(a&m==m for m in p)%2


def symbolic(word,n,target):
    x=[set() for i in range(n)]
    z=[set() for i in range(n)]
    x[target]={0}
    sg=set()
    k=0
    orientations=0
    for op,q in reversed(word):
        if op=="H":
            sg ^= pmul(x[q],z[q])
            x[q],z[q]=z[q],x[q]
        elif op=="CCZ":
            ell=[x[i] for i in q]
            if not any(ell):
                continue
            p=next(h for h in range(1,8) if comb(h,ell)=={0})
            if any(any(pbit for pbit in a) for a in ell):
                orientations+=1
            R=basis(p)
            e=[comb(row,ell) for row in R]
            u,w={1<<k},{1<<(k+1)}
            k+=2
            t=[pxor(pmul(e[1],u),pmul(e[2],w)),u,w]
            sg ^= pxor(comb(mv(R,7),t),u,w,pmul(u,w))
            for j,i in enumerate(q):
                z[i] ^= comb(sum(((R[h]>>j)&1)<<h for h in range(3)),t)
        else:
            raise AssertionError(op)
        assert not any(m.bit_count()>2 for p in x+z for m in p)
    assert not any(m.bit_count()>4 for m in sg)
    return x,sg,k,orientations


def H(state,j):
    v=state[:]
    for i,a in enumerate(state):
        k=i^(1<<j)
        if i<k:
            v[i],v[k]=a+state[k],a-state[k]
    return v


def D(state,q):
    m=sum(1<<j for j in q)
    return [sign((i&m)==m)*a for i,a in enumerate(state)]


def read_native(word,n,target):
    vec=[1]+[0]*((1<<n)-1)
    denom=1
    for op,q in word:
        if op=="H":
            vec=H(vec,q)
            denom*=2
        elif op=="CCZ":
            vec=D(vec,q)
        else:
            raise AssertionError(op)
    return F(sum(a*vec[i^(1<<target)] for i,a in enumerate(vec)),denom)


def variable_planes():
    for m in (1,2,3):
        n=1+2*m
        word=[("H",0)]+[("H",2*i+2) for i in range(m)]
        for i in range(m):
            b,c=2*i+1,2*i+2
            word.extend([("H",b),("H",c),("CCZ",(0,b,c)),
                         ("H",b),("H",c),("CCZ",(0,b,c))])
        x,s,k,count=symbolic(word,n,0)
        assert k==4*m and count==m
        # Directly check the identities before trying to evaluate any signed sum.
        # Among the two new bits at each of the two backwards CCZs, the
        # second of the first and first of the second are forced zero.
        forced=sum((1<<(4*i+1))|(1<<(4*i+2)) for i in range(m))
        for a in range(1<<k):
            accept=not any(testbit(p,a) for p in x)
            assert accept==(a&forced==0)
            if accept:
                assert not testbit(s,a)
        assert read_native(word,n,0)==1
        assert F(4**m,2**(k//2))==1
    print("three exact native changing-pivot words, full reduced phase and affine endpoint")


def guard_histograms():
    # Verify the guards both in the defined Walsh law and as physical
    # phase shifts acting on a root & zero guard leaves.
    rng=Random(7672)
    for r in range(3):
        m=3
        n=2+2*m
        core_shift=rng.randrange(4)
        for fixed_f in (0,1):
            base=[0]*(1<<n)
            base[fixed_f<<1]=1
            root=H(base,0)
            state0=[(-a if ((i^core_shift)&3)==3 else a)
                    for i,a in enumerate(root)]
            for shifts in product(range(8),repeat=m):
                v=state0[:]
                guard_phase=1
                for j,s in enumerate(shifts):
                    b,c=2*j+2,2*j+3
                    flip=(s&1)|((s>>1&1)<<b)|((s>>2&1)<<c)
                    mask=1|(1<<b)|(1<<c)
                    guard_phase*=sign((s>>1)==3)
                    v=[(-a if ((i^flip)&mask)==mask else a)
                       for i,a in enumerate(v)]
                mu=F(sum(a*v[i^1] for i,a in enumerate(v)),2)
                want=sign(fixed_f^((core_shift>>1)&1))*guard_phase
                assert mu==want
    for m in range(1,8):
        signs=[sign(sum(d==3 for d in draw))
               for draw in product(range(4),repeat=m)]
        assert F(sum(signs),4**m)==F(1,2**m)
        assert (4**m)*F(1,2**m)**2==1
        assert sum(F(1,2**m) for x in signs)==2**m
    print("exact guard-shift readouts and success-one signed histogram laws")


if __name__=="__main__":
    local_test()
    variable_planes()
    guard_histograms()
