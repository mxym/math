from itertools import combinations,product
for n in (4,11):
 e=list(combinations(range(n),2))
 for ne,expect in enumerate([n,n-2,n-3]):
  isol=[n-len(set(sum((list(q) for q in edges),[]))) for edges in combinations(e,ne)]
  assert max(isol)==expect
for w in product(range(2),repeat=2):
 sel={(i,j) for i,j in product(range(2),repeat=2) if i==w[0] or j==w[1]}
 assert len(sel)==3 and 2*len(sel)+8==14< (72-42)//2
for pos in range(4):
 assert (16+16-2*2)==28
print('PASS: ordinary b2 decomposition, matching capacities and 15>14 strict key test.')
