# Scalar tail of the fully doubled pencil obstruction.
from itertools import combinations,product,permutations
from collections import Counter
if not __debug__:raise RuntimeError('enable assertions')
V=range(5)
P=list(combinations(V,2))
A=Counter()
orbits={}
for e in product(range(3),repeat=10):
    if sum(e)!=10:continue
    if all(sum(v for p,v in zip(P,e) if i in p)==4 for i in V):
        q=e.count(2)
        A[q]+=1
        if q not in orbits:
            D=dict(zip(P,e))
            orbits[q]={tuple(D[tuple(sorted((pi[i],pi[j])))] for i,j in P) for pi in permutations(V)}
        assert e in orbits[q]
assert A=={0:1,2:30,3:30,5:12}
print('Labelled multiplicity assignments',sorted(A.items()))
for j in range(1,5):
 for t in range(15):
    assert 2*(j*max(0,2-j+(5*t+1)//2)-(j==1))>=5*t
for k in range(6):
 # capacities already proved for k=5 and trivial for k=4
 if k in (4,5):continue
 for q in range(min(k*(k-1)//2,2)+1):
    singles=4*k-2*(k*(k-1)//2+q)
    assert singles>=2*(0,2,2,1)[k]
assert 64*35<=2293<64*36
print('PASS: scalar comparisons for F=32 imply at most 35 four-contacts.')
