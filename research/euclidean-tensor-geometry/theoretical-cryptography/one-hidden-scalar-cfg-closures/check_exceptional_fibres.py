from itertools import product
from random import Random

# Coordinates of a hidden lifted slot evaluated at diag(2^n, (-1)^n).
def feature(n,i):
    return (1, 2**n, (-1)**n)[i]

def model(k, terms, z, ns):
    ans = 0
    for (i, exponents), v in terms.items():
        term = v * z**i
        for n, power in zip(ns, exponents):
            term *= feature(n,power)
        ans += term
    return ans

def derivative(k, terms, z, j, ns):
    return model(k, terms, z, ns[:j]+(2,)+ns[j:])-model(k, terms, z, ns[:j]+(0,)+ns[j:])

rng = Random(0x3D73)
panels = openings = good = bad = replaces = lines = 0
for k in (1,2,3):
    keys = list(product(range(3),repeat=k))
    for run in range(30):
        root = (run % 5)-2
        terms = {}
        for exps in keys:
            c = rng.randrange(-4,5)
            if 1 in exps and run % 3:
                terms[(1,exps)] = c
                terms[(0,exps)] = -root*c
            else:
                terms[(0,exps)] = c
        for z in range(-2,3):
            panels += 1
            # Independent coefficient expansion, before evaluating the hidden slots.
            analytic = any(sum(terms.get((i,e),0)*z**i for i in (0,1)) != 0
                           for e in keys if 1 in e)
            local = []
            for j in range(k):
                small = list(product(range(3),repeat=k-1))
                large = list(product(range(5),repeat=k-1))
                found = [x for x in small if derivative(k,terms,z,j,x)]
                assert bool(found) == any(derivative(k,terms,z,j,x) for x in large)
                openings += len(large)
                if found: local.append((j,found[0]))
            assert bool(local) == analytic
            if not local:
                good += 1
                for ns in product(range(6),repeat=k):
                    value = model(k,terms,z,ns)
                    for j in range(k):
                        ns = ns[:j]+(ns[j] % 2,)+ns[j+1:]
                        assert model(k,terms,z,ns) == value
                        replaces += 1
            else:
                bad += 1
                for j, others in local:
                    values = {model(k,terms,z,others[:j]+(n,)+others[j:])
                              for n in range(0,16,2)}
                    assert len(values) == 8
                    lines += 1

# The pointwise derivative test fails at one witnessing parse.
def crossing(x,y):
    return (x-1)*(y-1)

assert {crossing(2**n,1) for n in range(9)} == {0}
assert {crossing(1,2**m) for m in range(9)} == {0}
assert len({crossing(2,2**m) for m in range(9)}) == 9

# Direct number-field controls for finiteness of all coordinate observations:
# write C(a,b)=a+b sqrt(2) as the exact pair (a,b).
def mul(x,y):
    a,b=x
    c,d=y
    return a*c+2*b*d,a*d+b*c

nf = 0
for a,b,c,d in product(range(-2,3),repeat=4):
    u,v=(a,b),(c,d)
    values={tuple(x+y for x,y in zip(mul(u,(2**n,0)),mul(v,((-1)**n,0))))
            for n in range(12)}
    assert (len(values)<=2)==(u==(0,0))
    nf+=1

print("Visible panels / large open tests / good / exceptional:",panels,openings,good,bad)
print("Signature replacements / expanding affine fibres / number field panels:",replaces,lines,nf)
