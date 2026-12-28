"""Finite arithmetic audit of the physical parity proof; Python standard library."""
from itertools import product, combinations
from collections import Counter

def population(R):
    rows=[]
    for h,o in product(range(2), range(3)):
        if h and o:continue
        n=26-R-h+o
        if n<0:continue
        a=1 if h else 2-o
        assert 0<=n+a<=28-R
        rows.append((2*R-4*o,h,n,a))
    return rows
Rrows={R:population(R) for R in range(25,29)}
assert Rrows=={25:[(50,0,1,2),(46,0,2,1),(42,0,3,0),(50,1,0,1)],26:[(52,0,0,2),(48,0,1,1),(44,0,2,0)],27:[(50,0,0,1),(46,0,1,0)],28:[(48,0,0,0)]}
for R,S in combinations(range(26,29),2):
    w={x[0] for x in Rrows[R]} & {x[0] for x in Rrows[S]}
    assert w==({48} if (R,S)==(26,28) else set())
# Enumerate the possible numbers of negative/positive edits adjoining a candidate neighbor.
for k in range(4):
    sig=set()
    for n in range(k+1):
        a=k-n
        for l,i,j in product(range(2),range(n+1),range(a+1)):
            if -3-l+j-i == -6:
                assert j==0 and i==3-l and n>=2 and a<=1
                sig.add((l,i))
    assert sig==({(1,2),(0,3)} if k==3 else {(1,2)} if k==2 else set())
for l,m in product(range(2),repeat=2):
    initial=8+18-2*l*m
    cancelled=6-l-m
    far=l+m
    assert initial-cancelled+far*far<=24
# Two nonneighbor roots with <=2 edits, matched spare signs.
for sign,hit in product((-1,0,1),range(2)):
    if not sign and hit:continue
    a=2+sign*hit
    if a>2:continue
    assert a in (1,2)
    if a==1:assert sign==-1 and hit==1 and 8+18-2==24
    if a==2:assert hit==0 and 8+2*(10-a)+2==26
# Direct complete graph edge coloring; all cuts are only necessary.
def possible(r,m,need10=False):
    pairs=list(combinations(range(m),2)); E={}
    def search(i):
        if i==len(pairs):return (10 not in E.values()) if need10 else True
        a,b=pairs[i]
        for t in range(8,29-r):
            others=list(E.items()); ranks=[x for _,x in others]
            if r+t in (27,28) and t in ranks:continue
            if r+t==28 and any(r+x in (26,27) for x in ranks):continue
            if r+t in (26,27) and 28-r in ranks:continue
            if t==8 and any(x==8 and (a in edge or b in edge) for edge,x in others):continue
            if t==9 and any(E.get(tuple(sorted((a,c))))==E.get(tuple(sorted((b,c))))==9 for c in range(m) if c not in (a,b)):continue
            if need10 and t==10:continue
            E[a,b]=t
            if i+1==len(pairs) and m==4:
                # Exclude 4 true 018 axes on the cross edges when the diagonals are 8.
                if sum(x==8 for x in E.values())==2 and sum(x==9 for x in E.values())==4:
                    del E[a,b];continue
            if search(i+1):return True
            del E[a,b]
        return False
    return search(0)
for r,m in [(17,4),(18,2),(19,2),(20,2),(21,1)]:
    assert possible(r,m) and not possible(r,m+1)
assert not possible(17,4,need10=True)
tariff={r:[(2*t,2 if r+t==25 else 1) for t in range(8,29-r)] for r in range(17,21)}
assert tariff=={17:[(16,2),(18,1),(20,1),(22,1)],18:[(16,1),(18,1),(20,1)],19:[(16,1),(18,1)],20:[(16,1)]}
print('PASS R25..28 parity and correction signatures',Rrows)
print('PASS adjacent/nonadjacent residual bounds; fiber maxima at r=17..21: 4,2,2,2,1')
print('PASS global transverse-axis prices',tariff)
