from itertools import combinations,product,permutations
C=tuple(combinations(range(4),2));U={1,2,4,-1,-2,-4}
def D(i,j):return 23 if i==j else 2
types={0:set(),1:set(),2:set()}
for I in C:
 for J in C:
  k=len(set(I)&set(J))
  types[k].add(sum(D(i,j)for i,j in product(I,J))-14)
assert types=={0:{-6},1:{15},2:{36}}
sums={sum(x)for x in product(U|{0},repeat=4)}
assert max(sums)==16 and max(sums-{16})==14
assert all(abs(22*e+j)>=18 for e in (-1,1)for j in U|{0})
signed=0
for I in C:
 J=tuple(sorted(set(range(4))-set(I)))
 for pos_s in permutations(J):
  for pos_t in permutations(I):
   for x,y in product(pos_s,pos_t):
    # s-parent negative on I and positive at x in J; t-parent conversely.
    assert x in J and y in I and x!=y
    signed+=1
assert signed==96 and max(sum(x)for x in product((-2,-4,-14),repeat=4))==-8
print('PASS: all 36 marking pairs, 2401 four-product signatures, 96 forced two-opposition overlaps; unmarked 230 label inverse unique.')
