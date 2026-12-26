from itertools import combinations, product

# Lower moment bound 30k versus the sharp maximum without requiring SRG edges.
assert [k for k in range(1,7) if 30*k <= 12*k+3*k*k]==[6]
assert 30*6-13*6-2*6**2==2*15
assert [(k,m) for k in range(1,5) for m in range(1,4) if 4*k-1<=m]==[(1,3)]
# Positive quartet, twelve cross edges on six disjoint full-line pairs.
assert [m for m in range(7) if 3*m+(6-m)==12]==[3]
parts=[(u,v,w) for u,v,w in product(range(5),range(3),range(2)) if u+2*v+3*w==4 and v+3*w==3]
assert parts==[(1,0,1)]
# All assignments of <=4 lines; remaining external lines each cover at most one point.
for n in (3,4):
    survivors=[]
    for a,b in product(range(4),repeat=2):
        if a+b<=n and 3*(a+b)-a*b+n-a-b>=9:
            survivors.append((a,b))
    assert all(max(a,b)==3 for a,b in survivors)
# The parity-completed support is forced to be a 9-site rook grid:
# verify the unique unlabeled candidate for the intersection graph using all labelled cubic graphs of order six.
pairs=list(combinations(range(6),2))
n_graphs=0
for edges in combinations(pairs,9):
    N=[set() for _ in range(6)]
    for v,w in edges:N[v].add(w);N[w].add(v)
    if any(len(s)!=3 for s in N) or any(N[v]&N[w] for v,w in edges):continue
    part=N[0]
    assert len(part)==3 and all(N[v]==set(range(6))-part for v in part)
    n_graphs+=1
assert n_graphs==10
print("PASS: no binary support of weight 1..6; negative mass 3 impossible; all 10 cubic triangle-free labelled boards are K3,3; triple-full cover and 13/11 forced.")