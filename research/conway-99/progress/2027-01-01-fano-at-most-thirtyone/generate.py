"""Regenerate the two four-single, all-weak diagrams from scratch."""
from itertools import combinations,permutations,product
import sys
from collections import Counter
T=range(14)
idx={p:i for i,p in enumerate((p for p in combinations(T,2) if p[0]^1!=p[1]))}
def pairings(entries):
    if not entries:
        yield ()
        return
    a,*r=entries
    for k,b in enumerate(r):
        if a&b or (k and b==r[k-1]):continue
        for more in pairings(r[:k]+r[k+1:]):
            yield ((a,b),)+more

def pencils(red):
    # Each non-red pair uses a tip; each incidence missing from K5
    # needs one more single tip; two places are empty.
    links=[(a,b)for a,b in combinations(range(5),2) if (a,b) not in red]
    cells=sorted([0,0]+[(1<<a)|(1<<b)for a,b in links]+[1<<a for e in red for a in e])
    rename=[]
    for p in permutations(range(5)):
        if all(tuple(sorted((p[i],p[j]))) in red for i,j in red):
            rename.append({c:sum(1<<p[i] for i in range(5) if c>>i&1)for c in cells})
    keys=set()
    for M in pairings(cells):
        if not all(any(((x>>i)&(y>>j))&1 or ((y>>i)&(x>>j))&1 for x,y in M)for i,j in links):continue
        # Every equality of keys gives explicit allowed renamings.
        keys.add(min(tuple(sorted(tuple(sorted((r[x],r[y]))) for x,y in M))for r in rename))
    return sorted(keys)

def remote(M):
    sets=[{j for j,mask in enumerate(sum(M,()))if mask>>i&1}for i in range(5)]
    plus={idx[p]for S in sets for p in combinations(sorted(S),2)}
    assert len(plus)==30
    def triple(X):
        if not X:
            yield ()
            return
        x=min(X)
        for y in sorted(X-{x,x^1}):
            v=idx[x,y]
            if v not in plus:
                for rest in triple(X-{x,y}):yield (v,)+rest
    neg=[list(triple(set(T)-S-{x^1 for x in S})) for S in sets]
    for pick in product(*neg):
        if len(set(sum(pick,())))!=15:continue
        yield [a for S,N in zip(sets,pick)for a in (sum(1<<x for x in S),*N)]

def records(which):
    red=[((0,1),(0,2)),((0,1),(2,3))][which]
    all_m=pencils(red)
    assert len(all_m)==(140,148)[which]
    for M in all_m:yield from remote(M)

if __name__=='__main__':
    for j in range(2):
        rr=list(records(j))
        assert len(rr)==(4823,7569)[j]
        for i,row in enumerate(rr):print(i,*row)

