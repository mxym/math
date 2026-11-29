#!/usr/bin/env python3
"""Exact six-variable Walsh certificate for the shared fourth gate."""
from itertools import product
from random import Random


def table(fn,d=6):
    return sum(fn(x)<<x for x in range(1<<d))


def w_all(t,d):
    a = [1-2*((t>>x)&1) for x in range(1<<d)]
    h = 1
    while h < len(a):
        for j in range(0,len(a),2*h):
            for i in range(j,j+h):
                a[i],a[i+h] = a[i]+a[i+h],a[i]-a[i+h]
        h *= 2
    return a


mask = (1<<64)-1
linear = [table(lambda x,a=a:(x&a).bit_count()&1) for a in range(64)]
p = [table(lambda x,i=i:int(((x>>(2*i))&3)==3)) for i in range(3)]
span = [((p[0] if a&1 else 0) ^
         (p[1] if a&2 else 0) ^
         (p[2] if a&4 else 0)) for a in range(8)]
w = span[7]
operands = [a^b^c for a,b,c in product(linear,span,(0,mask))]
affine = {a^b for a,b in product(linear,(0,mask))}


def verify_reduction():
    rng = Random(1251)
    for _ in range(150):
        f0,f1 = rng.getrandbits(64),rng.getrandbits(64)
        fw = w_all(f0 | (f1<<64),7)
        old0,old1 = w_all(f0,6),w_all(f1,6)
        assert fw[:64] == [a+b for a,b in zip(old0,old1)]
        assert fw[64:] == [a-b for a,b in zip(old0,old1)]
        for a in range(64):
            assert old0[a] == 64-2*(f0^linear[a]).bit_count()
            assert old1[a] == 64-2*(f1^linear[a]).bit_count()


def fits(f0,f1,lin=linear):
    for maska in lin:
        a = (f0^maska).bit_count()-32
        b = (f1^maska).bit_count()-32
        if abs(a)+abs(b)>8:
            return False
    return True


def exhaust(alpha,gamma,c):
    flip_u,flip_v = alpha*mask,gamma*mask
    single,pair = 0,0
    for u in operands:
        u1 = u^flip_u
        for v in operands:
            f0 = (u & v)^c
            f1 = (u1 & (v^flip_v))^c
            if fits(f0,f1):
                single += 1
                assert f0^w in affine and f0^f1 in (0,mask)
                if fits(f0^w,f1^w):
                    pair += 1
    return single,pair


if __name__ == "__main__":
    assert len(set(operands))==1024
    assert {abs(x) for x in w_all(w,6)}=={8}
    verify_reduction()
    total = 0
    for a,b in [(0,0),(1,0),(1,1)]:
        for c in (0,1):
            s,t = exhaust(a,b,c*p[0])
            assert s==(384 if a==0 else 128) and t==0, (a,b,c,s,t)
            total += len(operands)**2
            print("PASS",a,b,c,"single passes and paired passes:",s,t)
    print("PASS full ordered operand pairs, independent transform fixtures:",total,150)
