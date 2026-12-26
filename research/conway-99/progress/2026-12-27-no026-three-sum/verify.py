from itertools import product,combinations,permutations
from collections import Counter
# Exact row-by-row enumeration of all signed, labelled symmetric six-root Grams.
R=[r for r in product((-4,-2,2,4),repeat=5) if sum(r)==-14]
assert len(R)==15
H=Counter()
def visit(rows):
    i=len(rows)
    if i<6:
        for r in R:
            if all(r[j]==rows[j][i-1] for j in range(i)):visit(rows+[r])
        return
    def g(i,j):return rows[i][j-(j>i)]
    m=sum(g(i,j)==2 for i,j in combinations(range(6),2))
    heavy=sum(abs(g(i,j))==4 for i,j in combinations(range(6),2))
    H[m]+=1
    if m==0:
        assert any(sorted(g(i,j) for i,j in combinations(T,2))==[-4,-2,-2] for T in combinations(range(6),3))
    elif m==1:
        # A shared positive of that sole positive pair requires two negative
        # entries in two other lines; the corresponding pair must be positive.
        assert sum(g(i,j)>0 for i,j in combinations(range(6),2))==1
    else:assert m==3 and heavy==12 and 18*heavy>6*(36-6)
visit([])
print('six distinct directed roots, raw signed row-sum matrices by +2 pairs:',sorted(H.items()))
# For a fixed signed three-step multiset enumerate every equal-sphere path.
# At each edge the current vertex must dot the directed step in exactly 7.
hist=Counter(); phases=set()
for a,b,c in product((-4,-2,2,4),repeat=3):
    G=[[14,a,b],[a,14,c],[b,c,14]]
    dists={}
    for I in permutations(range(3)):
        dots=tuple(7+sum(G[i][j] for j in I[:I.index(i)]) for i in range(3))
        if max(map(abs,dots))>8:continue
        dists.setdefault(dots,[]).append(I)
    for dots,ps in dists.items():
        hist[len(ps)]+=1
        assert len(ps)<=2
        if len(ps)==2:
            I=ps[0];assert ps[1]==I[::-1]
            i,j,k=I;h=G[i][k]
            assert h in (2,4) and G[i][j]==G[j][k]==-h and dots[j]==7-h
            phases.add((h,dots[j]))
assert phases=={(2,5),(4,3)}
print('path multiplicities by actual root order on a fixed signed triple:',sorted(hist.items()),'phases',sorted(phases))
print('PASS')