"""Regenerate the four-red diagrams from scratch."""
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

def pencils(red,strong):
    # Every red incidence leaves a tip free; a strong incidence consumes an extra one.
    links=[(a,b)for a,b in combinations(range(5),2) if (a,b) not in red+strong]
    degree=[sum(i in e for e in links+list(strong)*2)for i in range(5)]
    assert max(degree)<=4
    cells=sorted([0]*(len(strong))+[(1<<a)|(1<<b)for a,b in links+list(strong)*2]+[1<<a for a,d in enumerate(degree) for _ in range(4-d)])
    assert len(cells)==14
    rename=[]
    for p in permutations(range(5)):
        if all(tuple(sorted((p[i],p[j]))) in red for i,j in red) and (not strong or all(tuple(sorted((p[i],p[j]))) in strong for i,j in strong)):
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
    assert len(plus)==30-sum(len(x&y)==2 for x,y in combinations(sets,2))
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

def cases(q):
    E=list(combinations(range(5),2))
    seen=set()
    for H in combinations(E,q):
        for red in combinations([e for e in E if e not in H],4):
            if any(sum(i in e for e in H)>sum(i in e for e in red)for i in range(5)):continue
            if (red,H) in seen:continue
            for p in permutations(range(5)):
                def move(a):return tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in a))
                seen.add((move(red),move(H)))
            yield red,H
def make(q,j):
    red,H=list(cases(q))[j]
    K=pencils(red,H);tell=0
    for M in K:
        for row in remote(M):
            print(tell,*row);tell+=1
    print('domain',q,j,red,H,len(K),tell,file=sys.stderr,flush=True)
if __name__=='__main__':
    for q in [0,1,2]:
        assert len(list(cases(q)))==(6,12,14)[q]
        for j,_ in enumerate(cases(q)):make(q,j)

