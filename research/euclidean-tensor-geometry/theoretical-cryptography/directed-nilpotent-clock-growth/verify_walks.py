"""Exact graph-walk and endpoint checks for directed-clock slices."""
from fractions import Fraction
from math import gcd

ONE = (0, 0, 0)
A = (1, 0, 0)
B = (0, 1, 0)

def hmul(u, v):
    x, y, z = u
    p, q, r = v
    return x+p, y+q, z+r+x*q

def bouquet(k, l):
    arcs = []
    nxt = 1
    for t, label in ((k, A), (l, B)):
        seq = [0] + list(range(nxt, nxt+t-1)) + [0]
        nxt += t-1
        for i in range(t):
            arcs.append((seq[i], seq[i+1], label if i == 0 else ONE))
    return nxt, arcs

def iterate(nodes, arcs, start, T):
    state = [set() for _ in range(nodes)]
    state[start].add(ONE)
    yield state
    for _ in range(T):
        other = [set() for _ in range(nodes)]
        for u, v, z in arcs:
            other[v].update(hmul(y, z) for y in state[u])
        state = other
        yield state

root_slices = 0
residue_cubic_checks = 0
endpoint_events = 0
coeff_checks = 0
for k in range(1, 6):
    for l in range(1, 6):
        nodes, arcs = bouquet(k, l)
        g = gcd(k, l)
        d = k*l//g
        exact_leading = Fraction(g, 6*k*k*l*l)
        for n, state in enumerate(iterate(nodes, arcs, 0, 55)):
            expected = {
                (i, (n-k*i)//l, z)
                for i in range(n//k+1) if (n-k*i)%l == 0
                for z in range(i*((n-k*i)//l)+1)
            }
            assert state[0] == expected, (k, l, n)
            root_slices += 1
            for destination in range(1, nodes):
                # A terminal walk first completes some number of whole
                # cycles, then takes the *fixed* nonempty cycle prefix.
                cursor = 0
                prefix = ONE
                t = 0
                for leg, label in ((k, A), (l, B)):
                    if cursor < destination < cursor+leg:
                        t = destination-cursor
                        prefix = label
                        break
                    cursor += leg-1
                assert t > 0
                reduced_n = n-t
                endpoint = {
                    hmul((i, (reduced_n-k*i)//l, z), prefix)
                    for i in range(reduced_n//k+1)
                    if (reduced_n-k*i)%l == 0
                    for z in range(i*((reduced_n-k*i)//l)+1)
                }
                assert state[destination] == endpoint, (k, l, n, destination)
                endpoint_events += 1

        def formula(n):
            return sum(i*((n-k*i)//l)+1 for i in range(n//k+1) if (n-k*i)%l == 0)

        for rho in range(0, d, g):
            values = [formula(rho+d*t) for t in range(3, 12)]
            for start in range(0, len(values)-3):
                a, b, c, e = values[start:start+4]
                assert Fraction(e-3*c+3*b-a, 6*d**3) == exact_leading
                residue_cubic_checks += 1
            # Independently integrate x*(1-k*x)/l over [0,1/k].
            xmax = Fraction(1,k)
            volume = (xmax*xmax/2-k*xmax**3/3)/l
            assert volume / Fraction(l,g) == exact_leading
            coeff_checks += 1

def dmul(u, v):
    x, s, c = u
    y, t, d = v
    return x+(-y if s else y), s^t, c^d

alphabet = [(x, 1, c) for x in range(2) for c in range(2)]
state = {(0,0,0)}
dihedral_points = 0
cover_checks = 0
layers = [state]
for n in range(1,121):
    state = {dmul(z, a) for z in state for a in alphabet}
    expected = {(x, n%2, c) for x in range(-(n//2), (n+1)//2+1) for c in range(2)}
    assert state == expected
    dihedral_points += len(state)
    layers.append(state)

for n in range(1,17):
    for R in range(2,8):
        # A cheap explicit left-translate cover by consecutive intervals.
        want = layers[R*n]
        a = min(x for x,_,_ in layers[n])
        b = max(x for x,_,_ in layers[n])
        shift_parity = ((R-1)*n)%2
        if shift_parity:
            a,b = -b,-a
        lo = min(x for x,_,_ in want)
        hi = max(x for x,_,_ in want)
        centers = [(x-a,shift_parity,0) for x in range(lo,hi+1,n+1)]
        assert want <= {dmul(y,z) for y in centers for z in layers[n]}
        assert len(centers) == (len(want)+len(layers[n])-1)//len(layers[n])
        cover_checks += 1

central = {ONE}
for n in range(1,81):
    central |= {hmul(z,(0,0,1)) for z in central}
    assert central == {(0,0,j) for j in range(n+1)}
print("bouquet exact root / exact terminal states / residue cubic differences / integrals:",
      root_slices, endpoint_events, residue_cubic_checks, coeff_checks)
print("finite quotient points / exact translate covers / intrinsic central slices:",
      dihedral_points, cover_checks, 80)
