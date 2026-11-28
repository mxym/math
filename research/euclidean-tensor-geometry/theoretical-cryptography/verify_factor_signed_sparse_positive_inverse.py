#!/usr/bin/env python3
"""Exact rational checks for the signed, isospectral inverse reduction."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run this checker with ordinary Python (no -O).")


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return list(map(list, zip(*a)))


def mv(a, x):
    return [sum(j*k for j, k in zip(row, x) if j and k) for row in a]


def mm(a, b):
    bt = tr(b)
    return [mv(bt, row) for row in a]


def abs_mat(a):
    return [[abs(c) for c in r] for r in a]


def matrix_rot(n, bit, u):
    q = eye(1 << n)
    c, s = (1-u*u)/(1+u*u), 2*u/(1+u*u)
    for i in range(1 << n):
        if not (i >> bit) & 1:
            j = i ^ (1 << bit)
            q[i][i], q[j][j], q[i][j], q[j][i] = c, c, -s, s
    return q


def sign_gate(n, mask, enable=True):
    m = eye(1 << n)
    if enable:
        for i in range(1 << n):
            if i & mask == mask:
                m[i][i] = -1
    return m


def one_slot(n, choices, u=Q(1,5)):
    gates = []
    for k, bit in enumerate(choices):
        rp = matrix_rot(n, k, u)
        gates.extend([sign_gate(n, 1 << k, bit), rp, rp if bit else tr(rp)])
    return gates


def make_path(steps, marked):
    dim = len(steps[0])
    T = len(steps)
    D = dim*(T+1)
    a, b = marked, T*dim+marked
    B = [[Q(0)]*D for _ in range(D)]
    for t in range(T):
        for i, j in product(range(dim), repeat=2):
            B[dim*(t+1)+i][dim*t+j] = B[dim*t+j][dim*(t+1)+i] = Q(steps[t][i][j],2)
    # Conjugate on the two marked clock endpoints by the nontrivial
    # rational orthogonal transformation. The other rows are untouched.
    for i in range(D):
        x,y=B[i][a],B[i][b]
        B[i][a]=(3*x+4*y)/5
        B[i][b]=(-4*x+3*y)/5
    for j in range(D):
        x,y=B[a][j],B[b][j]
        B[a][j]=(3*x+4*y)/5
        B[b][j]=(-4*x+3*y)/5
    A = [[Q(i == j)-c for j,c in enumerate(r)] for i,r in enumerate(B)]
    assert A == tr(A) and all(A[i][i] == 1 for i in range(D))
    assert max(sum(map(bool,row)) for row in A) <= 6
    assert not B[a][b]
    return A,B


def gauss(a, b):
    n = len(a)
    a = [row[:] + [rhs] for row,rhs in zip(a,b)]
    determinant = Q(1)
    for i in range(n):
        assert a[i][i] > 0                    # SPD case no pivoting
        piv = a[i][i]
        determinant *= piv
        for j in range(i+1,n):
            if a[j][i]:
                rat = a[j][i]/piv
                for k in range(i,n+1):
                    a[j][k] -= rat*a[i][k]
    ans = [Q(0)]*n
    for i in range(n-1,-1,-1):
        ans[i] = (a[i][-1]-sum(a[i][j]*ans[j] for j in range(i+1,n)))/a[i][i]
    return ans, determinant


def attenuated_clock():
    """Independent tridiagonal solve vs scalar determinant polynomials."""
    tests = 0
    for t in range(1, 11):
        for g in (Q(1,5), Q(3,4), Q(15,16), Q(1)):
            K = [[(Q(1) if i == j else -g/2 if abs(i-j) == 1 else Q(0))
                  for j in range(t+1)] for i in range(t+1)]
            source = [Q(1)] + [Q(0)]*t
            sol, det = gauss(K, source)
            pols = [Q(1),Q(2)/g]
            for i in range(t):
                pols.append((Q(2)/g)*pols[-1]-pols[-2])
            assert sol[0] == (Q(2)/g)*pols[t]/pols[t+1]
            assert sol[t] == (Q(2)/g)/pols[t+1]
            assert det == (g/2)**(t+1)*pols[t+1]
            tests += 1
    return tests

def path_case(steps, w):
    d, T = len(steps[0]), len(steps)
    A,B = make_path(steps,w)
    e = [Q(j == w) for j in range(len(A))]
    inverse_col, det = gauss(A,e)
    assert mv(A,inverse_col) == e
    assert det == Q(T+2,2**(T+1))**d    # exact full determinant, not just one entry
    v = [Q(j == w) for j in range(d)]
    for U in steps:
        assert mm(tr(U),U) == eye(d)
        v = mv(U,v)
    assert inverse_col[w] == Q(2*(T+1),T+2) + Q(48,25*(T+2))*v[w]
    assert sum(x*x for x in v) == 1
    diag_mom = []
    for j in range(T):
        diag_mom.append(e[w])
        e = mv(A,e)

    # Exact rational test below 5*sqrt(3)/8: the positive trial vector
    # (4,7,8,7,4) on five sites already has ratio greater than 1.
    BB = abs_mat(B)
    trial_clock = (4,7,8,7,4)
    trial = [Q(0)]*len(A)
    for t,c in enumerate(trial_clock,1):
        for j in range(d):
            trial[t*d+j] = c
    assert sum(z*t for z,t in zip(mv(BB,trial),trial)) > sum(z*z for z in trial)
    return abs_mat(A), tuple(diag_mom), inverse_col[w], any(sum(map(bool,r)) == 6 for r in A)


def signed_paths(b, w, signs, t):
    # Direct transition probabilities with a cemetery state omitted.
    p = defaultdict_q()
    p[w,1] = Q(1)
    for _ in range(t):
        n = defaultdict_q()
        for (i,h),v in p.items():
            for j, c in enumerate(b[i]):
                if not c:
                    continue
                n[j,h*(1 if c>0 else -1)] += v*abs(c)*signs[j]/signs[i]
        assert sum(n.values()) <= 1
        p = n
    return p[w,1]-p[w,-1]


def defaultdict_q():
    from collections import defaultdict
    return defaultdict(Q)


def walk_examples(rng):
    done = 0
    for n in (2,3,4,6):
        for _ in range(12):
            b = [[Q(0)]*n for i in range(n)]
            for i in range(n):
                for j in range(i,n):
                    b[i][j] = b[j][i] = Q(rng.randrange(-3,4),20*n)
            signs = [rng.randrange(1,5) for j in range(n)]
            assert all(sum(abs(c)*signs[j]/signs[i] for j,c in enumerate(r)) <= 1
                       for i,r in enumerate(b))
            for start in range(n):
                e=[Q(j == start) for j in range(n)]
                for t in range(8):
                    assert e[start] == signed_paths(b,start,signs,t)
                    e=mv(b,e)
                    done += 1
    return done


def main():
    rng = Random(20261128)
    sizes = []
    six_seen = False
    for n in (1,2):
        R = matrix_rot(n,0,Q(1,5))
        prefix = [eye(1<<n), R,tr(R),R,tr(R),eye(1<<n)]
        post = [eye(1<<n)] if n==1 else [R]
        w = 0
        results = []
        for bits in product((False,True),repeat=n):
            C = one_slot(n,bits)
            bridge = sign_gate(n,1)          # Use +Z and flip global sign.
            bridge = [[-x for x in row] for row in bridge]
            steps = prefix+C+[bridge]+[tr(U) for U in reversed(C)]+post
            a, m, inv, six = path_case(steps,w)
            results.append((a,m,inv))
            six_seen |= six
        for a,m,inv in results[1:]:
            assert a == results[0][0] and m == results[0][1]
        assert len({r[-1] for r in results}) > 1
        sizes.append(len(results))
    # A support pattern attaining six entries at a neighbor of an endpoint.
    r=matrix_rot(2,0,Q(1,5))
    q=[r,r,r,tr(r),r,r]
    six_seen |= path_case(q,1)[-1]
    assert sizes == [2,4] and six_seen
    walks = walk_examples(rng)
    damp = attenuated_clock()
    assert walks == 1440 and damp == 40
    print("PASS", sum(sizes)+1, "rational inverse/determinant cases;", sizes,
          "fixed-magnitude groups; six-entry witness;", walks, "signed return identities;",
          damp, "attenuated clocks")


if __name__ == "__main__":
    main()
