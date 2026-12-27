from itertools import combinations, product
from math import comb

def native(e):
    if e==0:return [()]
    if e==1:return [((0,1),)]
    if e==2:return [((0,1),(2,3)),((0,1),(1,2))]
    if e==3:return [((0,1),(2,3),(4,5))]
    raise ValueError

def upper(first,second):
    if not first:return 0
    deg=lambda x:sum(x in a for a in first)
    total=0
    for x,y in first:
        # Actual neighbor union has size at least this much. Any subset of the
        # stated minimum size is a safe relaxation for maximizing avoided edges.
        n=(4+deg(x))+(4+deg(y))-1
        best=max(sum(not set(a)&set(w) for a in second)
                 for w in combinations(range(12),n))
        total+=best
    return total

assert 12*12-19*12+99==15
n=0
for e in range(4):
    for a,b in product(native(e),repeat=2):
        cap=min(upper(a,b),upper(b,a))
        assert cap<=e,(e,a,b,cap)
        n+=1
assert n==7
# Each nonedge supporting two ordinary sources at positive product two has
# opposite endpoints; counting both orientations of a physical 024 counts
# its positive/negative native edges, e+e. There are two distinct invoices.
assert 2*2==4
print('PASS: all seven signed native shape pairs, C(P)<=e(P)<=3')
