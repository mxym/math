#!/usr/bin/env python3
"""Exact checkpoints for the critical Pauli-l1 tail counterexample."""
from fractions import Fraction


def had(v):
    step=1
    while step<len(v):
        for i in range(0,len(v),2*step):
            for j in range(i,i+step):
                a,b=v[j],v[j+step]
                v[j],v[j+step]=a+b,a-b
        step*=2
    return v


def gate_word(C,t,R):
    if len(C)<=2:
        return [(sum(1<<i for i in C),1<<t)]
    m=len(C)
    a=R[0]
    k=1+(m-1)//2
    F=gate_word(C[:k],a,R[1:])
    G=gate_word((*C[k:],a),t,R[1:])
    return F+G+F+G


def make(m):
    depth=(m-2).bit_length()
    R=tuple(range(m+1,m+1+depth))
    W=gate_word(tuple(range(m)),m,R)
    assert len(W)<=4**depth
    return W,depth,m+1+depth


def test_m(m):
    W,D,n=make(m)
    target=1<<m
    controls=target-1
    for x in range(1<<n):
        y=x
        for c,t in W:
            if y&c==c:
                y^=t
        assert y==(x^(target if x&controls==controls else 0))
    # True successive backwards operators are diagonal real signs;
    # Walsh here is an independent explicit small-checkpoint verification.
    f=[(-1)**bool(x&target) for x in range(1<<n)]
    peak=Fraction(1)
    for c,t in reversed(W):
        f=[f[x^(t if x&c==c else 0)] for x in range(1<<n)]
        L1=Fraction(sum(abs(v) for v in had(f[:])),1<<n)
        peak=max(peak,L1)
    # First apply X on every control to use physical all-zero input.
    f=[f[x^controls] for x in range(1<<n)]
    v=had(f[:])
    den=1<<n
    tiny=den>>(m-1)
    assert v[target]==den-tiny
    assert all(v[target|a]==-tiny for a in range(1,1<<m))
    assert sum(c!=0 for c in v)==1<<m
    assert Fraction(sum(abs(c) for c in v),den)==3-Fraction(4,1<<m)
    assert f[0]==-1 and peak<=3**(3*D+1)
    print('controls',m,'gate count',len(W),'actual small max l1',peak,
          'exact dense endpoint',Fraction(sum(abs(c) for c in v),den))


def bent(m):
    a=(1<<m)-1
    v=[(-1)**((x&a)&(x>>m)).bit_count() for x in range(1<<(2*m))]
    w=had(v)
    assert all(abs(z)==1<<m for z in w)


def validate_radius(L,gap):
    assert 1<L and L*L<2
    # L < cos(pi/8)+sin(pi/8) itself.
    assert 2*(L*L-1)**2<1
    # Positive square-root inequality implies r > 1-gap^2/2.
    a=2-gap*gap-L
    assert a>0 and 2-L*L>a*a


if __name__=='__main__':
    assert __debug__
    validate_radius(Fraction(5,4),Fraction(1,3))
    validate_radius(Fraction(26,25),Fraction(1,20))
    for m in range(3,8):
        test_m(m)
    for m in range(1,6):
        bent(m)
    # Large verifier only compiles the explicit word; no state or coefficient scan.
    W,d,n=make(128)
    print('128 controls, exact primitive count',len(W),'scratch',d,
          'proven total checkpoint l1 cap',3**(3*d+1))
