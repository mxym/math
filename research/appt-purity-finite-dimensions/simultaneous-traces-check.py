"""Integer verification of the pair inequalities for simultaneous traces."""
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("hyperplane-uniform-check.py")))
Poly, check, certify = (base[s] for s in ("Poly", "check", "certify"))


def boxes():
    # Including the endpoints, use the upper bounds 1.45*h, (.06+.82*h)*(1-h), .2.
    return [(0, 28, 100), (280, 502, 1000), (502, 770, 1000)]


def polynomial(i, j):
    x, y = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    u, v, q = x*x, y*y, x*y

    def beta(h, index):
        return (290*h, (12+164*h)*(1-h), 40)[index]

    return ((40+(153-200*u-200*v)*q)*(1-u)*(1-v)
            -beta(u, i)*(1-u-q)*(1-v)-beta(v, j)*(1-v-q)*(1-u))


if __name__ == "__main__":
    grid = boxes()
    for i, left in enumerate(grid):
        for j, right in enumerate(grid[:i+1]):
            m, n, z = certify(polynomial(i, j), left, right)
            print(f"pieces {i}, {j}, degrees {m} x {n}, minimum {z}")
            check(z >= 0)
    print("OK: simultaneous trace tests")
