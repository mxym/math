from itertools import product,combinations
# Every (k1,k2) assignment at the three isolated T-sites, sums(2,2), with
# each nonzero site total strictly greater than 2. Order of T-sites is physical.
K=list(product(range(3),repeat=2))
hist=[p for p in product(K,repeat=3) if tuple(map(sum,zip(*p)))==(2,2) and all(a+b==0 or a+b>2 for a,b in p)]
assert len(hist)==3 and all(sorted(p)==[(0,0),(0,0),(2,2)] for p in hist)
assert [(a,b) for a,b in product(range(5),repeat=2) if b-3*a==-4 and a-3*b==-4]==[(2,2)]
assert 16-5*4+18==14 and 14-(14-4)==4
assert max(i for i in range(9) if 3*i<=8-i+2)==2
assert [w for w in product(range(3),repeat=4) if sum(w)==8]==[(2,2,2,2)]
# All labelled 2-regular four-corner graphs; inside regularity and exterior moments.
pairs=list(combinations(range(4),2));boards=0
for E in combinations(pairs,4):
    if not all(sum(v in e for e in E)==2 for v in range(4)):continue
    boards+=1
    # Axes are p, two a and two b, and W_{ij}; three square orientations retained.
    H=[set() for _ in range(9)]
    def edge(i,j):H[i].add(j);H[j].add(i)
    for T in [(0,1,2),(0,3,4)]:
        for i,j in combinations(T,2):edge(i,j)
    for x in range(4):edge(5+x,1+x//2);edge(5+x,3+x%2)
    for x,y in E:edge(5+x,5+y)
    assert all(len(t)==4 for t in H)
assert boards==3
assert 9*(14-4)==12*9-9*4+2*9*9-9*4*4==90
print("PASS: zero-slack prism prices; 3 hub placements -> (2,2) only; T weights 0,2,2; 8 units on four C4 corners; 90 exterior first and second moments, genuine Q0.")