"""Small, exact integer audit; graph inputs and their scope are in README.md."""
from itertools import combinations, combinations_with_replacement, product
from math import comb

if not __debug__:
    raise RuntimeError("run without -O")

def left(k, d, m, sum_j):
    return 21*k + 2*d*d + 18*m - 14*m*k - 11*d + 2*sum_j

def excess(z):
    return z * (z+1)

# Products of distinct lines. Allow every integer from -10 to 10 except +/-9.
J = [j for j in range(-10,11) if abs(j) != 9]
triangles = set()
for x,y,z in combinations_with_replacement(J,3):
    if left(5,5,3,x+y+z) < 0:
        continue
    triangles.add((x,y,z))
    assert y == z == 10 and 4 < 18-y-z+x < 16
assert triangles == {(8,10,10),(10,10,10)}
assert all(left(5,3,2,j) < 4*excess(1) for j in J)
assert [j for j in J if left(5,5,2,j) >= 5*excess(1)] == [7,8,10]

# Enumerate q-profiles separately for common and both private parts.
# q=0 is allowed even on private negatives. No presupposed height spectrum.
def groups(j):
    r = j-5
    for tail in combinations_with_replacement(range(5),r-2):
        H = (2,2) + tail
        if H.count(4) > 1:
            continue
        if j == 10 and sum(H)-4 not in (11,12):
            continue
        private = [P for P in combinations_with_replacement(range(5),9-r)
                   if sum(P) + sum(H) == 20]
        for P,Q in product(private, repeat=2):
            outside = sum(excess(2-q) for q in H) + sum(excess(1-q) for q in P+Q)
            if outside + 5*excess(1) <= left(5,5,2,j):
                yield H,P,Q

assert not list(groups(7)) and not list(groups(10))
assert list(groups(8)) == [((2,2,4),(2,)*6,(2,)*6)]

# In the sole degree profile enumerate the four-set T, keeping the pair
# already used twice at B fixed to {0,1}. Minimize the two groups' combined
# common-neighbour costs over T. This even allows a zero load on any row.
P = range(5)
tested = 0
for T in combinations(P,4):
    hits = len(set(T) & {0,1})
    if hits == 2:
        continue
    needs = 4*len(T) - len(T) - 2*hits
    cost = min(sum(comb(x,2) for x in a)
               for a in product(range(3),repeat=6) if sum(a)==needs)
    assert 2*cost == 8 > comb(len(T),2)
    tested += 1
assert tested == 2

# Per-line numbers, counting signs modulo simultaneous reversal.
mono = 2*comb(9,5)
mixed41 = 2*9*comb(5,4)
mixed32 = 2*min(c for a,b,c in product(range(37),repeat=3)
                if a+b+c==comb(9,2) and b+2*c==9*comb(4,2))
exclusive = mixed41+mixed32+18
distinct = exclusive+(mono-18)//2
assert (mono,mixed41,mixed32,exclusive,distinct)==(252,90,36,144,261)
print("PASS: monochromatic <=2; mixed <=1; exclusive >=144N; distinct >=261N")
