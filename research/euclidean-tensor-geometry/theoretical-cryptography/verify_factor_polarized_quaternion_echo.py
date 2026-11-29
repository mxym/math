#!/usr/bin/env python3
"""Finite exact verification of polarization and the paired grid barrier."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise SystemExit("Run without Python -O.")


def qmul(a, b):
    w, x, y, z = a
    W, X, Y, Z = b
    return (w*W - x*X - y*Y - z*Z, w*X + x*W + y*Z - z*Y,
            w*Y - x*Z + y*W + z*X, w*Z + x*Y - y*X + z*W)


def c_mul(a, b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def c_conj(a):
    return a[0],-a[1]


def c_add(a,b):
    return a[0]+b[0],a[1]+b[1]


def conj_prod(a, b):
    return c_mul(c_conj(a), b)


def sq(a):
    return sum(x*x for x in a)


def cs(r):
    return F(16*r*r-1,16*r*r+1),F(8*r,16*r*r+1)


def echo(vals):
    r=len(vals)
    c,s=cs(r)
    w=(F(1),F(0),F(0),F(0))
    for A,B in vals:
        g=(c*A[0],c*A[1],s*B,F(0))
        assert sq(g)==c*c+s*s*B*B
        w=qmul(w,g)
    assert 1-F(1,4*r)<=sq(w)<=1
    return w


def quat_norm_and_gap():
    choices=[(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(-12,13)),
             (F(8,17),F(15,17))]
    rng=Random(2569753)
    cnt=0
    for r in range(1,49):
        c,s=cs(r)
        assert c*c+s*s==1 and s<=F(1,2*r)
        for _ in range(5):
            vals=[(rng.choice(choices),F(rng.randrange(-19,20),19)) for j in range(r)]
            got=echo(vals)
            explicit=F(1)
            for a,b in vals:
                explicit*=c*c+s*s*b*b
            assert sq(got)==explicit
            cnt+=1
        for m in (F(1,3),F(2,3),F(1)):
            w,x,y,z=echo([((F(1),F(0)),m)]*r)
            assert x==z==0
            assert (w+y)**2 /(2*(w*w+y*y))>=F(1,2)+F(1,17)
            w,x,y,z=echo([((F(1),F(0)),-m)]*r)
            assert x==z==0
            assert (w+y)**2 /(2*(w*w+y*y))<=F(1,2)-F(1,17)
            cnt+=2
    print("exact quaternion norm/gap:",cnt)


def z_word(bits, sig):
    t=(1,0)
    for j,b in enumerate(bits):
        if b:
            z=(0,1 if j==0 or sig else -1)
            t=c_mul(t,z)
    return t,c_conj(t)  # sqrt(2) times vector amplitudes


def trans(a,b,sig):
    vec=z_word(a,sig)
    bra=z_word(b,sig)
    if sig==0:                         # X
        out=vec[1],vec[0]
    else:                              # -Y
        out=c_mul((0,1),vec[1]),c_mul((0,-1),vec[0])
    raw=c_add(conj_prod(bra[0],out[0]),conj_prod(bra[1],out[1]))
    return F(raw[0],2), F(raw[1],2)


def disjoint_supports():
    checks=0
    P=list(product((0,1),repeat=2))
    for v,w in product(P,repeat=2):
        code=(sum(v)+sum(w))&1
        assert trans(v,w,code)[0] in (-1,1)
        assert trans(v,w,code^1)==(0,0)
        assert trans(v,w,code)[1]==0
        # Baseline is independent of the hidden bit and known exactly.
        ex=(sum(v)-sum(w))%4
        roots=[(1,0),(0,1),(-1,0),(0,-1)]
        c,s=cs(1)
        for sigma in (0,1):
            t=trans(v,w,sigma)[0]
            block=echo([(roots[ex],t)])
            assert block==(c*roots[ex][0],c*roots[ex][1],s*t,0)
        checks+=1
    states=list(product(P,repeat=2))
    for n in range(1,5):
        for seq in product(states,repeat=n):
            label=sum(((sum(a)+sum(b))&1)<<j for j,(a,b) in enumerate(seq))
            for sig in range(1<<n):
                val=F(1)
                for j,(a,b) in enumerate(seq):
                    val*=trans(a,b,(sig>>j)&1)[0]
                    if not val:
                        break
                assert bool(val)==(sig==label)
            checks+=1
    print("exclusive real basis supports:",checks)



def low_radius():
    from itertools import combinations
    checked = 0
    m = 3
    for r in (1, 2, 4, 7):
        for h in (0, 1, 2):
            for sites in combinations(range(4*m*r), h):
                for k in range(r):
                    odd = [0]*m
                    for site in sites:
                        if site // (4*m) == k:
                            odd[(site % (4*m))//4] ^= 1
                    assert not all(odd)
                checked+=1
        for den in (8*r, 12*r, 24*r):
            q=F(1,den)
            c,s=(1-q*q)/(1+q*q),2*q/(1+q*q)
            w=(F(1),F(0))
            for k in range(r):
                w=c_mul(w,(c,s))
            assert sq(w)==1
            eps=1-c**(2*r)
            assert r*s*s/2 <= eps <= r*s*s
            assert 4*w[1]**2 >= r*eps
            assert (2*w[0]*w[1])**2 >= r*eps/4
    print("radius-two exact collisions:",checked)


if __name__ == "__main__":
    quat_norm_and_gap()
    disjoint_supports()
    low_radius()
    print("PASS")
