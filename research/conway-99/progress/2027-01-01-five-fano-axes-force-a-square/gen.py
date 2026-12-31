"""Regenerate the all-weak five-axis diagrams from scratch."""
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
    cells=sorted([0]*(4-len(red))+[(1<<a)|(1<<b)for a,b in links+list(strong)*2]+[1<<a for a,d in enumerate(degree) for _ in range(4-d)])
    assert len(cells)==14
    rename=[]
    for p in permutations(range(5)):
        if all(tuple(sorted((p[i],p[j]))) in red for i,j in red) and (not strong or all(tuple(sorted((p[i],p[j]))) in strong for i,j in strong)):
            rename.append({c:sum(1<<p[i] for i in range(5) if c>>i&1)for c in cells})
    keys=set()
    for M in pairings(cells):
        if not all(any(((x>>i)&(y>>j))&1 or ((y>>i)&(x>>j))&1 for x,y in M)for i,j in links):continue
        if any(sum(bool(((x>>i)&(y>>j))&1 or ((y>>i)&(x>>j))&1)for x,y in M)>2 for i,j in red): continue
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


def cases(r):
    seen=set()
    E=list(combinations(range(5),2))
    for R in combinations(E,r):
        if R in seen:continue
        for p in permutations(range(5)):
            seen.add(tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in R)))
        yield R

def emit(r):
    num=0
    for i,R in enumerate(cases(r)):
        a=pencils(R,())
        count=0
        for M in a:
            for row in remote(M):
                print(num,*row);num+=1;count+=1
        print('case',r,i,R,len(a),count,file=sys.stderr,flush=True)
    print('total',r,num,file=sys.stderr,flush=True)
if __name__=='__main__':
    for r in range(4,-1,-1):emit(r)
