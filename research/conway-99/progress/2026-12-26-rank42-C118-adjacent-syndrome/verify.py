from itertools import permutations,product,combinations
# All labelings of the 6-by-6 perfect matching: every non-center in Q has two neighbors in Q.
for perm in permutations(range(6)):
 E={(0,1)} | {(0,2+i)for i in range(6)} | {(1,8+i)for i in range(6)} | {(2+i,8+j)for i,j in enumerate(perm)}
 degrees=[sum(i in e for e in E)for i in range(14)]
 assert degrees==[7,7]+[2]*12
for i,j in product((0,2),repeat=2):assert not (i+j)%2
for p,t in combinations(range(14),2):
 for z in range(14,35):
  S=set(range(35));Q=set(range(14));v={p,t}|((S-Q)-{z})
  assert len(v)==22 and v^Q^{p,t,z}==S
assert max(2+sum(ds)for ds in product((6,7),repeat=3))==23<26
print('PASS adjacent case: 720 core matchings; 1911 three-site support identities; parity weight <=23 <26')