from itertools import combinations, product

def splits(i):
    six = frozenset(range(7)) - {i}
    return [(a, six-a) for t in combinations(sorted(six),3)
            if min(six) in (a:=frozenset(t))]

def compatible(p,q):
    return any(len(p[0]&q[j]) == len(p[1]&q[1-j]) == 2
               for j in range(2))

counts=[]
for n in (1,2,3,4):
    pool=[splits(i) for i in range(n)]
    assert all(len(p)==10 for p in pool)
    counts.append(sum(all(compatible(p,q) for p,q in combinations(row,2))
                      for row in product(*pool)))
assert counts==[10,30,6,0], counts
print("PASS: compatible split systems (ordered holes, unordered cells):", counts)
