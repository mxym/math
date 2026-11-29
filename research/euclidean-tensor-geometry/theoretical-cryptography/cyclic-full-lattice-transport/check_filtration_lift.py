from itertools import product
from random import Random


def mm(A, B):
    return [[sum(x*y for x, y in zip(a, b)) for b in zip(*B)] for a in A]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def trans(n, i, j, u):
    A = ident(n)
    A[i][j] = u
    return A


def diag_lift(n, i, j, a, p):
    # w(a) w(-1) gives diag(a,a^-1) in the selected two positions.
    H = ident(n)
    for t in (a, -1):
        for x, y, u in ((i, j, t), (j, i, -pow(t, -1, p)), (i, j, t)):
            H = mm(H, trans(n, x, y, u))
    return H


def det3(A):
    s = 0
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        s += A[0][i]*(A[1][j]*A[2][k]-A[1][k]*A[2][j])
    return s


# The graph map identity at fixed abstract tiny samples; no oracle is run.
lift_panels = graph_checks = 0
for p in (3, 5, 7, 11, 13):
    for a in range(1, p):
        H = diag_lift(3, 0, 2, a, p)
        assert det3(H) == 1
        expected = [a, 1, pow(a, -1, p)]
        assert all(H[i][j] % p == (expected[i] if i == j else 0)
                   for i,j in product(range(3), repeat=2))
        for t in range(8):
            K = ident(3)
            for _ in range(t):
                K = [[x % p for x in v] for v in mm(K, H)]
            for x in range(p):
                graph = [(K[j][0]+K[j][1])*x % p for j in range(3)]
                assert graph == [pow(a,t,p)*x % p, x, 0]
                graph_checks += 1
        lift_panels += 1

# Test the whole additive filtration in (C[t]/t^4, (t)) even
# for composite C and nonfree coefficient submodules of (t).
def mul(x,y,M):
    return tuple(sum(x[i]*y[j-i] for i in range(j+1)) % M for j in range(4))


def power(x,n,M):
    z = (1,0,0,0)
    if n < 0:
        return power(inv(x,M),-n,M)
    while n:
        if n & 1:
            z = mul(z,x,M)
        x = mul(x,x,M); n //= 2
    return z


def inv(x,M):
    t = (0,)+tuple(-v % M for v in x[1:])
    w = mul(t,t,M)
    v = mul(w,t,M)
    return (1,)+tuple((t[j]+w[j]+v[j]) % M for j in (1,2,3))


def level(x,r,D):
    return all(x[i] % D[i] == 0 for i in range(1,r))


def coordinate(x,r,D,M,extra=None):
    assert level(x,r,D)
    b = (1,)+tuple(x[j] if j<r else (0 if extra is None else extra[j])
                  for j in (1,2,3))
    assert level(b,4,D)
    v = mul(x,inv(b,M),M)
    assert all(v[j] == 0 for j in range(1,r))
    return v[r] % D[r]


rng = Random(19103)
algebras = tests = lift_checks = all_exponents = survivors = 0
for M in (4,6,8,9,10,12,15):
    d = [i for i in range(1,M+1) if M % i == 0]
    for D1,D2,D3 in product(d,repeat=3):
        if D1**2 % D2 or D1*D2 % D3:
            continue
        D = (1,D1,D2,D3)
        algebras += 1
        for r in (1,2,3):
            for _ in range(7):
                def sample():
                    return (1,)+tuple(rng.randrange(M//D[j])*D[j] if j<r else rng.randrange(M)
                                      for j in (1,2,3))
                x,y = sample(),sample()
                b = (1,)+tuple(rng.randrange(M//D[j])*D[j] for j in (1,2,3))
                z = mul(x,y,M)
                qx,qy,qz = [coordinate(v,r,D,M) for v in (x,y,z)]
                assert qx == coordinate(x,r,D,M,b)
                assert qz == (qx+qy) % D[r]
                assert level(x,r+1,D) == (qx == 0)
                lift_checks += 1
                tests += 1
        A = [(1,)+tuple(rng.randrange(M) for _ in range(3)) for _ in range(2)]
        ns = [(i,j) for i,j in product(range(-2,3),repeat=2)]
        vals = {n:mul(power(A[0],n[0],M),power(A[1],n[1],M),M) for n in ns}
        goal = rng.choice(list(vals.values())) if algebras % 2 else (1,0,0,0)
        selected = ns[:]
        for r in (1,2,3):
            selected = [n for n in selected if
                        coordinate(mul(vals[n],inv(goal,M),M),r,D,M) == 0]
            assert selected == [n for n in ns if level(mul(vals[n],inv(goal,M),M),r+1,D)]
            all_exponents += len(ns)
        survivors += len(selected)

print("Unimodular lift panels / exact graph coordinates:", lift_panels, graph_checks)
print("Composite nil algebras / layer identities / lift changes / signed exponent tests / final hits:",
      algebras, tests, lift_checks, all_exponents, survivors)
