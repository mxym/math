"""Exact finite regression tests for FactorArfConditionalReadout.md."""
import itertools
import random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

RNG = random.Random(214677934)
POPC = int.bit_count


def transpose(a):
    return list(map(list, zip(*a)))


def mv(a, v):
    return sum((sum(row[j] for j in range(len(row)) if v >> j & 1) & 1) << i
               for i, row in enumerate(a))


def dot(a, b):
    return POPC(a & b) & 1


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in transpose(b)] for row in a]


def inverse2(a):
    n = len(a)
    aug = [[x & 1 for x in row] + [int(i == j) for j in range(n)]
           for i, row in enumerate(a)]
    for k in range(n):
        j = next((j for j in range(k, n) if aug[j][k]), None)
        if j is None:
            return None
        aug[j], aug[k] = aug[k], aug[j]
        for j in range(n):
            if j != k and aug[j][k]:
                aug[j] = [x ^ y for x, y in zip(aug[j], aug[k])]
    return [row[n:] for row in aug]


def det8(a):
    n = len(a)
    a = [row[:] for row in a]
    det = 1
    for k in range(n):
        j = next(j for j in range(k, n) if a[j][k] & 1)
        if j != k:
            a[j], a[k] = a[k], a[j]
            det = -det
        x = a[k][k] % 8
        det = det * x % 8
        for j in range(k+1, n):
            # An odd residue modulo 8 is its own inverse.
            c = a[j][k] * x
            for l in range(k+1, n):
                a[j][l] = (a[j][l] - c*a[k][l]) % 8
    return det % 8


def quad(a, ell):
    n = len(a)
    lower = [sum((a[i][j] & 1) << j for j in range(i)) for i in range(n)]
    return [dot(y, ell) ^ (sum(dot(y, lower[i]) for i in range(n) if y >> i & 1) & 1)
            for y in range(1 << n)]


def fwht(x):
    a = x[:]
    k = 1
    while k < len(a):
        for i in range(0, len(a), 2*k):
            for j in range(i, i+k):
                a[j], a[j+k] = a[j]+a[j+k], a[j]-a[j+k]
        k *= 2
    return a


def deg(f):
    n = len(f).bit_length()-1
    a = f[:]
    for i in range(n):
        for j in range(len(a)):
            if j >> i & 1:
                a[j] ^= a[j ^ (1 << i)]
    return max((POPC(i) for i, x in enumerate(a) if x), default=-1)


def arf_checks():
    tests = 0
    for n in (0, 2, 4, 6, 8):
        for _ in range(40):
            while True:
                A = [[0]*n for _ in range(n)]
                for j in range(n):
                    for i in range(j):
                        A[i][j] = A[j][i] = RNG.randrange(-40, 41)
                B = inverse2(A)
                if B is not None:
                    break
            lin = [RNG.randrange(-20, 21) for _ in range(n)]
            ell = sum((v & 1) << j for j, v in enumerate(lin))
            s = sum(1-2*x for x in quad(A, ell))
            assert abs(s) == 1 << (n//2)
            S = [row[:] for row in A]
            N = [row[:] for row in A]
            L = [[A[i][j] if i>j else 0 for j in range(n)] for i in range(n)]
            for i in range(n):
                S[i][i], L[i][i] = 2*lin[i], lin[i]
                for j in range(i):
                    N[i][j] = -N[i][j]
            want = ((-1)**(n//2) * (1+4*(s<0))) % 8
            assert det8(S) == want and det8(N) == 1
            # Deliberately choose noncanonical, possibly negative inverse lifts.
            B0 = [[x+2*RNG.randrange(-10, 11) for x in row] for row in B]
            N_B = mm(N, B0)
            E = [[(x-int(i == j))//2 for j, x in enumerate(row)]
                 for i, row in enumerate(N_B)]
            assert all((x-int(i == j)) % 2 == 0 for i, row in enumerate(N_B)
                       for j, x in enumerate(row))
            Bmod4 = mm(B0, [[int(i == j)-2*x for j,x in enumerate(row)]
                            for i,row in enumerate(E)])
            assert all((x-int(i == j)) % 4 == 0 for i,row in enumerate(mm(N,Bmod4))
                       for j,x in enumerate(row))
            U = mm(Bmod4, L)
            tr = sum(U[i][i] for i in range(n))
            e2 = sum(U[i][i]*U[j][j]-U[i][j]*U[j][i]
                     for i in range(n) for j in range(i))
            assert (1+2*tr+4*e2) % 8 == want
            assert all(Bmod4[i][i] % 4 == 0 for i in range(n))
            tests += 1
    return tests


def cross_affine_tests():
    tests = 0
    for m in (2, 3, 4):
        for j in range(25):
            z_range = range(32 if j == 0 else 64)
            lin_masks = [u for u in z_range if POPC(u) <= 2]
            cross = [[RNG.choice(list(z_range)) for _ in range(1, m)]]
            cs = [RNG.getrandbits(len(lin_masks)) for _ in range(2*m)]
            T = []
            for z in z_range:
                C = [[int(jj == ii) for jj in range(m)] for ii in range(m)]
                for k, c in enumerate(cross[0], 1):
                    C[0][k] = 1 if (dot(c, z) ^ (c&1)) else 0
                t = sum((int(u&z == u)) << i for i, u in enumerate(lin_masks))
                ell = sum(dot(c,t) << i for i,c in enumerate(cs))
                if j == 0 and m == 2:
                    C[0][1] = (z >> 4) & 1
                    ell = ((z & 3 == 3) << 1) | ((z & 12 == 12) << 2)
                A = [[0]*m + row for row in C] + [row + [0]*m for row in transpose(C)]
                B = inverse2(A)
                assert B == [[0]*m + row for row in transpose(C)] + [row + [0]*m for row in C]
                f = quad(A, ell)
                G = fwht([1-2*x for x in f])
                assert all(abs(x) == 1 << m for x in G)
                assert all(G[k] == (-1)**f[mv(B,k)]*G[0] for k in range(len(G)))
                T.append(int(G[0]<0))
            assert deg(T) <= 5
            if j == 0 and m == 2:
                assert T == [int(z==31) for z in z_range] and deg(T) == 5
            tests += len(T)
    return tests


def conj_mixed_hadamard(n, z):
    """Conjugate H^4 tensor I by affine permutation and real quadratic signs."""
    # C maps an original input word to the affine-permuted word. Reverse the
    # last-input bit into both the first and third inputs; retain invertibility.
    C = lambda y: (y ^ (5 if y >> (n-1) & 1 else 0)) ^ ((1<<(n-1)) | 3)
    perm = [C(y) for y in range(1<<n)]
    assert len(set(perm)) == 1<<n
    gauge = lambda u: ((u&9 == 9) ^ (u&18 == 18) ^ (u&6 == 6))
    mat = []
    for u in perm:
        mat.append([0 if (u^v) >> 4 else (-1)**(dot(u&15,v&15)^gauge(u)^gauge(v))
                    for v in perm])
    a, b = int(z&3 == 3), int(z&12 == 12)
    q0 = lambda u: ((POPC(u&15)*(POPC(u&15)-1)//2 + (u&1)) & 1)
    f = [q0(v) ^ (a*dot(v,3)) ^ (b*dot(v,6)) ^ dot((z << 4)&((1<<n)-1),v)
         ^ gauge(v) ^ int(z&7 == 7) for v in perm]
    return mat, f, b ^ (a*b)


def check_clifford():
    tests = 0
    for n in (4,5,6):
        sig = []
        for z in range(16):
            mat, f, sign = conj_mixed_hadamard(n,z)
            w = [1-2*x for x in f]
            values = [sum(a*b for a,b in zip(row,w)) for row in mat]
            assert values == [4*(-1)**sign*x for x in w]
            sig.append(sign)
            y0 = next(j for j,x in enumerate(mat[0]) if x)
            cols = [cy^y0 for cy,x in enumerate(mat[0]) if x]
            rows = [ry for ry,row in enumerate(mat) if row[y0]]
            def make_basis(seq):
                s = {0}; b = []
                for x in seq:
                    if x not in s:
                        s |= {x^v for v in s}
                        b.append(x)
                assert s == set(seq) and len(b) == 4
                return b
            U, V = make_basis(cols), make_basis(rows)
            word = func_word
            Y = [y0 ^ word(U,x) for x in range(16)]
            X = [word(V,x) for x in range(16)]
            anchor = int(mat[0][y0] < 0)
            P = [int(mat[x][y0]<0)^anchor for x in X]
            Q = [int(mat[0][y]<0)^anchor for y in Y]
            K = [[int(mat[V[i]][U[j]^y0]<0)^anchor^P[1<<i]^Q[1<<j]
                  for j in range(4)] for i in range(4)]
            R = [f[y]^Q[j] for j,y in enumerate(Y)]
            assert inverse2(K) is not None
            for i,x in enumerate(X):
                for j,y in enumerate(Y):
                    assert int(mat[x][y]<0) == anchor^P[i]^Q[j]^dot(i,mv(K,j))
            def polar(g):
                return [[g[(1<<i)^(1<<j)]^g[1<<i]^g[1<<j]^g[0]
                         for j in range(4)] for i in range(4)]
            Ai = inverse2(polar(R))
            lhs = mm(mm(K,Ai),transpose(K))
            rhs = polar([f[x]^P[i] for i,x in enumerate(X)])
            assert [[x % 2 for x in row] for row in lhs] == rhs
            G = sum((-1)**(x^R[0]) for x in R)
            assert abs(G)==4 and (G<0)^f[y0]^f[0]^anchor == sign
            tests += 1
        assert deg(sig) == 4 and sum((-1)**x for x in sig)==10
    return tests


def func_word(b, x):
    out = 0
    for i, v in enumerate(b):
        if x >> i & 1:
            out ^= v
    return out


if __name__ == "__main__":
    a, b, c = arf_checks(), cross_affine_tests(), check_clifford()
    print(f"mod-8-Arf={a} parametric-Walsh={b} dense-and-partial-Clifford={c} PASS")
