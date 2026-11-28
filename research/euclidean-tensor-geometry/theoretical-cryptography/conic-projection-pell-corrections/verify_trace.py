#!/usr/bin/env python3
"""Independent orbit/cross-cell checker with exact quadratic-field traces."""
from math import isqrt

UNITS = {2: (3, 2), 3: (2, 1), 5: (9, 4)}
# X=(A*U+B*V+C)/L, where U+V*sqrt(d) is varied through a seed orbit.
SEEDS = (
    ((1, 0), (0, 1, -1, 1)),
    ((1, 0), (1, 0, 1, 2)),
    ((2, 1), (1, 0, 1, 2)),
    ((6, 1), (2, 1, -2, 3)),
    ((7, 2), (2, 1, 1, 4)),
)
# (p,q,c,d0,m,ell,klo,khi): shared line (pX+c+sqrt(D)*(qX+d0))/m.
# klo/khi modify the radicands; ell shifts the upper endpoint numerator.
CELLS = (
    (0, 1, 0, 1, 1, 0, 0, 2),  # Shrinking addition cell, Pell norm +1.
    (0, 1, 0, 1, 1, 1, 1, 1),  # Unit-width removal cell.
    (1, 2, -1, 2, 3, 1, 2, -1),
    (-2, 1, 2, 3, 4, 3, -1, 2),
    (3, 2, 1, 1, 2, 0, -1, 2),
    (-1, 2, -3, 1, 3, 4, 1, 0),
)


def prod(a, b, d):
    return (a[0]*b[0] + d*a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def conjugate(a):
    return a[0], -a[1]


def rotor_period(w, e, mod, d):
    seed = tuple(k % mod for k in w)
    v = seed
    for period in range(1, mod*mod+1):
        v = tuple(k % mod for k in prod(v, e, d))
        if v == seed:
            return period
    raise AssertionError("unimodular residue state did not return")


def less_than_positive_sqrt(z, rad):
    return z < 0 or z*z < rad


def contained(y, x, d, cell, nominal):
    p, q, c, d0, m, ell, klo, khi = cell
    lo = d*(q*x+d0)**2 + (0 if nominal else klo)
    hi = d*(q*x+d0)**2 + (0 if nominal else khi)
    a = m*y - p*x - c
    b = a - ell
    assert lo > 0 and hi > 0
    return a > 0 and a*a > lo and less_than_positive_sqrt(b, hi)


def direct(x, d, cell, nominal):
    # Independent min-integer calculation from the original lower endpoint.
    p, q, c, d0, m, ell, klo, _ = cell
    a = d*(q*x+d0)**2 + (0 if nominal else klo)
    y = (p*x+c+isqrt(a))//m + 1
    assert m*y-p*x-c > 0 and (m*y-p*x-c)**2 > a
    return contained(y, x, d, cell, nominal)


def run():
    identities = 0
    phase_checks = 0
    orbit_cells = 0
    backward_cells = 0
    changed = [0, 0]
    for d, eps in UNITS.items():
        for seed, xpars in SEEDS:
            A, B, C, L = xpars
            for backward in (False, True):
                # Reparametrize the negative exponent tail by conjugating seed.
                w = conjugate(seed) if backward else seed
                state = w
                neg_power = (1, 0)
                periods = [rotor_period(w, eps, L*cell[4], d) for cell in CELLS]
                residues = [{} for _ in CELLS]
                for k in range(51):
                    u, v = state
                    xn = A*u+B*v+C
                    for i, cell in enumerate(CELLS):
                        p, q, c, d0, m, ell, klo, khi = cell
                        H = m*L
                        trace_num = p*(xn-C)+q*(A*d*v+B*u)
                        # Verify (4) in the integer basis at this exponent.
                        lhs = (p*xn-trace_num, q*xn)
                        err = prod(prod((-B, A), conjugate(w), d), neg_power, d)
                        rhs = (p*C+q*err[0], q*C+q*err[1])
                        assert lhs == rhs
                        identities += 1
                        phase = k % periods[i]
                        residue = (xn % L, trace_num % H)
                        if phase in residues[i]:
                            assert residues[i][phase] == residue
                            phase_checks += 1
                        else:
                            residues[i][phase] = residue
                        if xn % L or xn < L:
                            continue
                        x = xn//L
                        coarse = abs(p*C)+abs(q*C)*d
                        coarse += abs(q)*(abs(A)*d+abs(B))*(abs(w[0])+d*abs(w[1]))
                        J = (coarse+H-1)//H + abs(c)+abs(d0)*d+abs(ell)+max(abs(klo),abs(khi))+2
                        pivot = trace_num//H
                        vtrue = any(contained(pivot+j, x, d, cell, False) for j in range(-J,J+1))
                        vnom = any(contained(pivot+j, x, d, cell, True) for j in range(-J,J+1))
                        assert vtrue == direct(x, d, cell, False)
                        assert vnom == direct(x, d, cell, True)
                        if vtrue != vnom:
                            changed[int(vtrue)] += 1
                        orbit_cells += 1
                        backward_cells += backward
                    state = prod(state, eps, d)
                    neg_power = prod(neg_power, conjugate(eps), d)
    assert all(changed) and backward_cells
    print(f"quadratic trace identities {identities}; repeated phase checks {phase_checks}")
    print(f"exact orbit-cell occupations {orbit_cells}; conjugated tail {backward_cells}")
    print(f"cell discrepancies removed {changed[0]}; added {changed[1]}")


if __name__ == "__main__":
    run()
