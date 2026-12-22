from itertools import combinations

n=12
E={tuple(sorted((i,(i+1)%8))) for i in range(8)}
E.update(tuple(sorted(e)) for i in range(4) for e in ((i,8+i),(i+4,8+i)))
assert len(E)==16
adj=[set() for _ in range(n)]
for x,y in E:
    adj[x].add(y)
    adj[y].add(x)
assert [len(r) for r in adj]==[3]*8+[2]*4

def induced_cycle(S):
    T=set(S)
    if any(len(adj[v]&T)!=2 for v in S):
        return False
    found={S[0]}
    stack=[S[0]]
    while stack:
        v=stack.pop()
        for w in (adj[v]&T)-found:
            found.add(w)
            stack.append(w)
    return found==T

for k in (3,4,5):
    assert not any(induced_cycle(S) for S in combinations(range(n),k))
C6=[S for S in combinations(range(n),6) if induced_cycle(S)]
assert len(C6)==12
assert sum(sum(v>=8 for v in S)==1 for S in C6)==8
assert sum(sum(v>=8 for v in S)==2 for S in C6)==4

# Optional independent check of the two-root coloring assertion.
for psize in range(2,7):
    for P in combinations(range(8),psize):
        P=set(P)
        Q=set(range(8))-P
        if any(len(adj[v]&(P if v in P else Q))>1 for v in range(8)):
            continue
        assert sum(bool(set(S)&P) and bool(set(S)&Q) for S in C6)>=10

print("12-site antipodal subdivision: 12 induced hexagons (8+4); at least 10 meet both wing labels")
