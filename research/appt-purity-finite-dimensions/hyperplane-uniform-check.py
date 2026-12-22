"""Exact arithmetic for the uniform hyperplane bound, Python 3.10+."""
from math import comb
from fractions import Fraction as Q


def check(test):
    if not test:
        raise ArithmeticError("comparison failed")


class Poly(dict):
    """Integer coefficients indexed by x-degree and z-degree."""
    def __add__(self, other):
        result = Poly(self)
        for k, v in poly(other).items():
            result[k] = result.get(k, 0) + v
            if not result[k]:
                del result[k]
        return result

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        result = Poly()
        for (i, j), a in self.items():
            for (k, l), b in poly(other).items():
                key = i+k, j+l
                result[key] = result.get(key, 0) + a*b
        return Poly({k: v for k, v in result.items() if v})

    __rmul__ = __mul__


def poly(p):
    return p if isinstance(p, Poly) else Poly({(0, 0): p})


def tests():
    x, z = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    X, Z = x*x, z*z
    H, J, V = 1+X, 1+Z, 1-Z
    L = H*J-x*V
    n, m = 400*(X-1)*J, 683*(X*J+4*z)
    A, B, C = 21*X-2*H*H, X*(21-4*H), 25*X*X+4*H*H-4
    D = 25*L*L-4*H*H*J*J+(2*H*H-4*X)*V*V
    E = 25*L-8*H*H*J-(2*H*H-4)*x*V
    F = 25*X*L+(2*H*H-4)*x*V
    T = E+8*X*H*J
    R = m*E+n*F
    first = D*A-X*T*T
    yield Poly({(i,j): c for (i,j), c in first.items() if j == 0})
    yield D*(m*A+n*X*B)-X*T*R
    yield D*(m*m*A+2*n*m*X*B+n*n*X*C)-X*R*R


def weights(n, i, a, b, d):
    # (a+b*u)^i (1+u)^(n-i) d^(n-i)
    w = [0]*(n+1)
    for j in range(i+1):
        c = comb(i,j)*a**(i-j)*b**j*d**(n-i)
        for k in range(n-i+1):
            w[j+k] += c*comb(n-i,k)
    return w


def certify(f, left=(5, 9, 5), right=(0, 1, 1)):
    m = max(i for i, j in f)
    n = max(j for i, j in f)
    u = [weights(m, i, *left) for i in range(m+1)]
    v = [weights(n, j, *right) for j in range(n+1)]
    c = [[0]*(n+1) for _ in range(m+1)]
    for (i,j), a in f.items():
        for k, p in enumerate(u[i]):
            for l, q in enumerate(v[j]):
                c[k][l] += a*p*q
    return m, n, min(map(min, c))


def small_case():
    h, p = Q(".236"), Q(".32")
    a, b, c = 4*h/(1-h)**2, 4*h*h/(1-h), 8*h/(3*(1-h)**3)
    check(c/p > a+p)
    check(1+(b+c/p)**2/(4*(c/p-a-p)) < Q(25,4)*(1-2*h))
    check(h > Q(25,106))
    check((Q(683,200)-2)**2 > 2)


if __name__ == "__main__":
    small_case()
    for i, f in enumerate(tests(), 1):
        for right in ([(0,1,2), (1,2,2)] if i == 2 else [(0,1,1)]):
            m, n, low = certify(f, right=right)
            check(low > 0)
            print(f"test {i}, z interval {right}, degrees {m} x {n}, minimum {low}")
    print("OK: hyperplane bound 5/2")
