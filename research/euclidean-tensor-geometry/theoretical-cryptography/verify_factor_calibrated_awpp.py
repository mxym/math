"""Finite exact arithmetic replays for the calibrated AWPP characterization."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def require(test):
    if not test:
        raise RuntimeError("certificate failed")


def leaf(tree, bits, pos=0):
    if isinstance(tree, int):
        return tree, pos
    sign, pos1 = leaf(tree[bits[pos]], bits, pos + 1)
    return sign, pos1


def gap(tree):
    if isinstance(tree, int):
        return tree
    return gap(tree[0]) + gap(tree[1])


def clean_amp(tree, t):
    # The prepared and postselected Fourier character is identically 1,
    # so each term has common denominator 2^(t+1) before output |+>.
    S = 0
    for y in product((0, 1), repeat=t):
        sig, pos = leaf(tree, y)
        keep = not any(y[pos:])
        for e in range(2):
            S += sig if keep else (1 if not e else -1)
    return F(S, 1 << (t + 1))


def amp_replays():
    cases = [
        (1, -1),
        ((1, 1), (-1, 1)),
        ((1, (1, -1)), (1, (1, 1))),
        (((-1, 1), -1), (1, ((1, 1), (1, 1)))),
        (((1, 1), (1, 1)), (1, -1)),
    ]
    k = 0
    for left, right in cases:
        for t in range(3, 10):
            a0,a1 = (clean_amp(r,t) for r in (left,right))
            require((a0,a1) == (F(gap(left),1<<t),F(gap(right),1<<t)))
            q = (gap(left)+gap(right))
            if q > 0 and q & (q-1) == 0:
                f = F(gap(right),q)
                if 0 <= f <= 1:
                    Q = f*f+(1-f)*(1-f)
                    exponent = 2 * (t - (q.bit_length()-1)) + 1
                    require((a0*a0+a1*a1)/2 == Q/(1<<exponent))
                    require(abs((a1*a1-a0*a0)/(a0*a0+a1*a1)) >= abs(2*f-1))
            k += 1
    return k


def calibration():
    tests = [0, 0, 0]
    for w, a, k in product(range(26),range(1,26,2),range(1,5)):
        q = F(99,100)
        p = q/(1<<a)
        size = w
        if w > a:
            p /= 8**(w-a)
            size += 2*(w-a)
            tests[0] += 1
        elif w < a:
            size += a-w
            tests[1] += 1
        else:
            tests[2] += 1
        M = size+k
        require(p*(1<<(M-k)) == q)
    return tests


def cheb():
    # Exact integer rational evaluations of the AWPP amplification bound.
    for s in range(1,30):
        r = 18*(s+2)+1
        p = sum(comb(r,j) * 2**(r-j) for j in range((r+1)//2, r+1))
        require(p*(1<<(s+2)) <= 3**r)
    return 29


def pauli(q,r):
    a,b,j = q
    c,d,h = r
    return (a^c,b^d,(j+h+2*((b&c).bit_count()&1))%4)


def exp(q):
    a,b,j = q
    if a & ~b:
        return 0,0
    ph=(j-(a&b).bit_count())%4
    require(not ph&1)
    return (-1 if ph==2 else 1), b.bit_count()


def signed_tables():
    # Four commuting examples, with active Y phases and cancelling terms.
    cases = [
         (2, [(0,3,0)], (3,3,2)),
         (3, [(3,4,0),(0,3,0)], (4,1,0)),
         (4, [(2,2,1),(9,9,2),(4,4,1)], (0,0,0)),
         (5, [(1,2,0),(2,1,0),(4,0,0),(8,8,1)], (16,16,1)),
    ]
    tested=0
    for n,H,R in cases:
        d=len(H)
        T=1+(n+1)//2
        for sig in range(1<<d):
            G=[(0,0,0)]
            for j,(a,b,i) in enumerate(H):
                p=(a,b,(i+2*(sig>>j&1))%4)
                require(all(pauli(g,p)==pauli(p,g) for g in G))
                G += [pauli(g,p) for g in G]
            require(all(pauli(g,R)==pauli(R,g) for g in G))
            counts={}
            for g in G:
                for Q in (g,pauli(g,R)):
                    sign,v=exp(Q)
                    counts[v]=counts.get(v,0)+sign
            A=sum(c*(1<<(T-1-v//2)) for v,c in counts.items() if not v%2)
            B=sum(c*(1<<(T-1-(v+1)//2)) for v,c in counts.items() if v%2)
            require(abs(B)<=(1<<(d+T)))
            S=1<<(d+8)
            l=isqrt(2*S*S)
            require(l*l<=2*S*S<(l+1)*(l+1))
            lower,upper=sorted([F(S*A+y*B,S*(1<<T)) for y in (l,l+1)])
            require(upper-lower<=F(1,256))
            # Independently use coefficient powers in a,b with a+b sqrt(2).
            powers=[(F(1),F(0))]
            for _ in range(n):
                p,q=powers[-1]
                powers.append((q,p/2))
            a,b=0,0
            for g in G:
                for Q in (g,pauli(g,R)):
                    s,v=exp(Q)
                    p,q=powers[v]
                    a+=s*p/2
                    b+=s*q/2
            require((a,b)==(F(A,1<<T),F(B,1<<T)))
            tested+=1
    return tested


def main():
    print("irregular signed-tree Fourier replays:",amp_replays())
    print("downward, upward, trivial calibration:",calibration())
    print("amplification precisions:",cheb())
    print("exact signed Pauli tables and quadratic-field conversion:",signed_tables())
    print("calibrated AWPP arithmetic: exact checks pass")


if __name__=="__main__":
    main()
