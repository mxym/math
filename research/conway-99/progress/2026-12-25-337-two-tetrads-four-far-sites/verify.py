from itertools import combinations, permutations, product
edges=[(1<<i)|(1<<j) for i,j in combinations(range(4),2)]
triples=list(permutations(edges,3))
dist=tuple(combinations(range(3),2))
bad=0
for p,q in product(triples,repeat=2):
    if all(not(p[i]&p[j]) or not(q[i]&q[j]) for i,j in dist):bad+=1
assert len(triples)**2==14400 and bad==0
print('PASS: 14400 ordered double-tetrad triples, zero three-way physical contact triangles')
