"""Conway99: count compatible circular rung orders and their physical cap matchings."""
from itertools import combinations, permutations, product
from collections import Counter


def ladder(twist):
    edges = []
    for i in range(4):
        edges.append(frozenset([2*i, 2*i+1]))
        for b in range(2):
            edges.append(frozenset([2*i+b, 2*((i+1)%4)+(b ^ (twist if i==3 else 0))]))
    assert len(set(edges)) == 12
    axes = []
    for r in combinations(range(12),4):
        if len(set.union(set(),*(set(edges[x]) for x in r))) != 8: continue
        def cross(e,f):
            return sum(bool(h & edges[e]) and bool(h & edges[f]) for h in edges)
        a = {e: {f: cross(e,f) for f in r if f!=e} for e in r}
        if any(sorted(row.values())!=[0,2,2] for row in a.values()): continue
        e = min(r)
        forder = next(p for p in permutations(r) if p[0]==e and p[1]<p[-1]
                       and all(a[x].get(y)==2 for x,y in zip(p,p[1:]+p[:1])))
        axes.append(forder)
    assert len(axes) == (1 if twist else 3)
    if not twist: assert sorted(sum((list(p) for p in axes),[]))==list(range(12))
    return edges,axes


def orders(tu,tv):
    E,A = ladder(tu); F,B = ladder(tv)
    for i,r in enumerate(A):
        for j,s in enumerate(B):
            for off,direction in product(range(4),[-1,1]):
                cyc = sum(([r[k],s[(off+direction*k)%4]] for k in range(4)),[])
                pick = [set() for k in range(8)]
                ok = set()
                for u,v in product(range(12),repeat=2):
                    h = [len(F[v]&F[x]) if k%2 else len(E[u]&E[x]) for k,x in enumerate(cyc)]
                    # The designated apex of rung k sees both rung ends and one
                    # end from each of the two opposite-side rungs at offsets 3,5.
                    for k in range(8):
                        if h[k]==2 and h[(k+3)%8]==h[(k+5)%8]==1: pick[k].add((u,v))
                    if all(h[k]+h[(k+1)%8]+h[(k+2)%8]<=2 for k in range(8)):
                        ok.add((u,v))
                assert [len(p) for p in pick]==[2]*8
                yield (i,j),pick,ok


def admits(orders, enforce_height):
    ok = set.intersection(*(z[2] for z in orders)) if enforce_height else set(product(range(12),repeat=2))
    choices = sorted((p&ok for z in orders for p in z[1]),key=len)
    def visit(k,M,R):
        if k==len(choices): return True
        for a,b in choices[k]:
            if M.get(a,b)!=b or R.get(b,a)!=a: continue
            if visit(k+1,M|{a:b},R|{b:a}): return True
        return False
    return visit(0,{},{})


for tu,tv,num in [(0,0,72),(0,1,24),(1,1,8)]:
    O=list(orders(tu,tv))
    assert len(O)==num and all(admits([o],True) for o in O)
    # Even without height, two prospective cycles cannot reuse a side's
    # vertical axis with two different axes on the other side: see proof.
    # Equal axes have a single physical circular order by its actual apexes.
    pairs=[(x,y) for x,y in combinations(O,2) if x[0][0]!=y[0][0] and x[0][1]!=y[0][1]]
    weak=sum(admits(pair,False) for pair in pairs)
    full=sum(admits(pair,True) for pair in pairs)
    assert (len(pairs),weak,full)==((1152,576,0) if tu==tv==0 else (0,0,0))
    print('twists',tu,tv,'orders',num,'two-order candidates / no height / height:',len(pairs),weak,full)
print('PASS: at most one actual eight-cycle per unordered physical pair of ladders.')
