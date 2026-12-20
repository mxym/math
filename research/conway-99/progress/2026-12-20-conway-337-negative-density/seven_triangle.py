"""Integer-only replay: two zero-parent decks on a seven-negative triangle component."""
from itertools import combinations, product

# 0,1 are the poles. 0,1,2 form the triangle; 0,3,4,5,6,1 is the other path.
E={(0,1),(0,2),(1,2),(0,3),(3,4),(4,5),(5,6),(1,6)}
W=[{j for j in range(7) if tuple(sorted((i,j))) in E} for i in range(7)]
pairs=list(combinations(range(7),2))
remaining={(i,j):2-(j in W[i])-len(W[i]&W[j]) for i,j in pairs}

def side(pole):
    singles=[pole]+sorted(W[pole])
    extras=sorted(set(range(7))-set(singles))
    # Every site in singles uses exactly one, distinct, named slot.
    # Every other site uses two distinct slots.
    for pp in product(list(combinations(range(4),2)),repeat=3):
        rows=[{i} for i in singles]
        for i,(a,b) in zip(extras,pp):
            rows[a].add(i);rows[b].add(i)
        if any(len(s&t)>1 for s,t in combinations(rows,2)):continue
        if any(len(W[i]&s)+(i==pole)+(i in s)>2 for s in rows for i in range(7)):continue
        if any(not remaining[i,j] and {i,j}<=s for s in rows for i,j in pairs):continue
        yield rows

P=list(side(0));Q=list(side(1));total=hits=0
for left,right in product(P,Q):
    rows=left+right
    if any(sum({i,j}<=s for s in rows)>remaining[i,j] for i,j in pairs):continue
    if any(len(s&t)>2 for s in left for t in right):continue
    total+=1
    hits+=any(s&{0,1,2} and ({3,4}<=s or {5,6}<=s) for s in rows)
print(len(P),len(Q),total,hits)
assert (len(P),len(Q),total,hits)==(64,64,112,112)
