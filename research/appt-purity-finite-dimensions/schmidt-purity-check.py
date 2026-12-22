"""Exact checks for the hyperplane bound with small Schmidt purity. Python 3.10+."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("hyperplane-uniform-check.py")))
Poly, check, certify = (base[s] for s in ("Poly", "check", "certify"))


def tests(k, inner):
    x, z = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    X, Z = x*x, z*z
    H, J, V = 1+X, 1+Z, 1-Z
    L = H*J-x*V
    A, B, C = (k-4)*X-2*H*H, X*(k-4-4*H), k*X*X+4*H*H-4
    D = k*L*L-4*H*H*J*J+(2*H*H-4*X)*V*V
    E = k*L-8*H*H*J-(2*H*H-4)*x*V
    F = k*X*L+(2*H*H-4)*x*V

    def determinant(n, m):
        return D*(m*m*A+2*n*m*X*B+n*n*X*C)-X*(m*E+n*F)*(m*E+n*F)

    yield determinant(1, 2), (1, 2, 1)
    B += 4*X*H
    C -= (4+inner)*X*H
    E += 2*X*H*x*V
    F -= 2*X*H*x*V
    yield determinant(1, 2), (1, 2, 1)
    if k == 21:
        yield determinant(200*J, 683*(J+2*z)), (5, 7, 5)
        yield determinant(400*(X-1)*J, 683*(X*J+4*z)), (7, 10, 5)
    else:
        yield determinant(6400*J, 683*(25*J+36*z)), (3, 5, 3)
        yield determinant(400*(X-1)*J, 683*(X*J+4*z)), (5, 6, 3)


if __name__ == "__main__":
    h, p = Q(1, 5), Q(3, 10)
    a, b, c = 4*h/(1-h)**2, 4*h*h/(1-h), 8*h/(3*(1-h)**3)
    check(c/p > a+p)
    check(1+(b+c/p)**2/(4*(c/p-a-p)) < 5*(1-2*h))
    check(Q(7, 50) < 2*Q(9, 34)**2)
    for i, (f, left) in enumerate([*tests(21, 25), *tests(20, 21)], 1):
        d = (1, 1, 2, 4, 1, 1, 2, 2)[i-1]
        for j in range(d):
            right = j, j+1, d
            m, n, low = certify(f, left, right)
            print(f"test {i}, z interval {right}, degrees {m} x {n}, minimum {low}")
            check(low > 0)
    print("OK: squared norm bound 21/4 at purity <= 2/9 and 5 at purity <= 7/50")
