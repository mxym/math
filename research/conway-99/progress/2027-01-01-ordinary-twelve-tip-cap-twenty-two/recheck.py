"""Independent literal four-set extension on a named full graph and one gap."""
from itertools import combinations as C

def replay(M, uv, H, gap):
    M={tuple(sorted(t)) for t in M}; full={(a,b) for a,b in C(range(12),2) if H[a]>>b&1}
    assert len(full)==37 and all(bool(H[a]>>b&1)==bool(H[b]>>a&1) for a,b in C(range(12),2))
    assert not(full & M) and gap not in full|M
    priv=set(C(range(12),2))-full-M-{gap}
    assert len(priv)==23
    root={}
    for leaf,(i,j) in enumerate(C(range(2,6),2),6):root[(0,leaf)]=tuple(sorted((0,leaf,i,j)))
    assert root.keys()<=priv
    pinned={tr for B in root.values() for tr in C(B,3)}
    opts={e:[] for e in priv-set(root)}
    for B in C(range(1,12),4):
        edges=set(C(B,2));pe=edges&priv
        if len(pe)!=1 or len(edges&full)!=5:continue
        tr=frozenset(C(B,3))
        if not(pinned&tr):opts[next(iter(pe))].append((tr,B))
    selected=list(root.values())
    def solve(active,used):
        if not active:
            a=[sum(t in b for b in selected) for t in range(12)]
            return all(n>=5 for n in a) and all(10<=a[t]<=12 for t in uv) and all(any(x in b and y in b for b in selected)for x,y in full)
        active={k:[(tr,B) for tr,B in v if tr.isdisjoint(used)]for k,v in active.items()}
        k=min(active,key=lambda x:len(active[x]));items=active.pop(k)
        for tr,B in items:
            selected.append(B)
            if solve(active,used|tr):return True
            selected.pop()
        return False
    assert not solve(opts,set())
