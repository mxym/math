"""Exact finite checks for the affine-flat interface width theorem."""
from fractions import Fraction as F
from math import comb

def b(v,j):
    return 1-2*((v>>j)&1)

def signed_pattern_union_check(h):
    masks=range(1<<h)
    radius=h//8
    # A signed ternary row (zero = absent) induces a Hamming ball on
    # binary targets. Filling every zero with +1 can only enlarge it.
    for row in range(1<<h):
        active=(((1<<h)-1)^row)
        for signs in range(1<<h):
            if signs & ~active:
                continue
            original=0
            enlarged=0
            for target in masks:
                err=((target^signs)&active).bit_count()+row.bit_count()
                new_err=(target^signs).bit_count()
                assert new_err<=err
                original+=err<=radius
                enlarged+=new_err<=radius
            assert original<=enlarged==sum(comb(h,i) for i in range(radius+1))

def pair_code(d):
    M=2<<d
    # Model rows (tag, sign_mask). On tag=0 all code signs are +;
    # on tag=1 the signs are +/- the requested coordinate sign.
    # This finite interface has orthogonal discriminating pairs and
    # exact monomial transport, at physical width d+1, not polynomial
    # in the log(d) logical basis size.
    def second(s):
        return (s>>d)&1
    def code(s,j,sgn):
        return b(s,j)*sgn if second(s) else 1
    for j in range(d):
        assert sum(code(s,j,1)*code(s,j,-1) for s in range(M))==0
        assert all((code(s,j,1)-code(s,j,-1))//2 ==
                   (b(s,j) if second(s) else 0) for s in range(M))
    for pattern in range(1<<d):
        for s in range(M):
            for j in range(d):
                for sign in (-1,1):
                    assert code(s^pattern,j,sign)==code(s,j,sign*b(pattern,j))
    # All active rows are dense; any fixed one sees all sign patterns
    # exactly once, as in the target-counting step of the proof.
    s=1<<d
    assert len({tuple(b(s^pattern,j) for j in range(d))
                for pattern in range(1<<d)})==1<<d

def logical_discriminators(n):
    for v in range(1,1<<n):
        pivot=(v&-v).bit_length()-1
        def rename(x):
            if x>>pivot&1:
                for k in range(n):
                    if k!=pivot and v>>k&1:
                        x^=1<<k
            return x
        assert rename(0)==0 and rename(v)==1<<pivot
        for s in (-1,1):
            # Exact unnormalized H numerators of (|0>+s|pivot>)/sqrt(2).
            low,high=1+s,1-s
            assert F(low*low+high*high,4)==1
            assert F(high*high,4)==(1-s)//2

if __name__=="__main__":
    assert ((F(1,3)-F(1,50))/2)**2 > F(1,50)
    assert 2*F(1,40)**2/F(1,50)==F(1,16)
    for d in range(2,8):
        pair_code(d)
    for h in range(1,9):
        signed_pattern_union_check(h)
    for n in range(1,10):
        logical_discriminators(n)
    print("Exact ternary Hamming coverage and finite coherent monomial code checks")
    print("Exact native phase-discriminator outcomes for logical widths 1 through 9")
