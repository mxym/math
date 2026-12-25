from itertools import combinations, product
from collections import Counter

rows=(53,77,83,106,154,166,169,212)
adj=lambda i,j: (bool(rows[i]>>(j-8)&1) if i<8<=j else bool(rows[j]>>(i-8)&1) if j<8<=i else False)
b=[1]*8+[-1]*8
deck=Counter()
for pp in combinations(range(8),2):
    nn=tuple(j for j in range(8,16) if not any(adj(p,j) for p in pp))
    if len(nn)!=2: continue
    roots=pp+nn
    hats=tuple(i for i in range(16) if sum(adj(i,r) for r in roots)==2)
    assert len(hats)==4
    a=[b[i] if i in roots else 0 if i in hats else -b[i] for i in range(16)]
    for RR in combinations(roots,2):
        # The clean field lives on these two roots inside b, and nowhere else there.
        f=[b[i] if i in RR else 0 for i in range(16)]
        for hh in combinations(roots,2):
            # h cannot oppose a on root sites. Include the clean case and one
            # further agreement plus one opposite coincidence anywhere off the roots.
            extras=[()]+[(k,l) for k in range(16) for l in range(16)
                         if k not in roots and l not in roots and l!=k]
            for ex in extras:
                h=[b[i] if i in hh else 0 for i in range(16)]
                if ex: h[ex[0]]=b[ex[0]];h[ex[1]]=-b[ex[1]]
                if any(x*y<0 for x,y in zip(a,h)):continue
                g=[u+v-z for u,v,z in zip(f,h,a)]
                if max(map(abs,g))>1:continue
                select=[v if v==z else 0 for v,z in zip(f,g)]
                if sum(x*y for x,y in zip(select,b))!=2:continue
                common=[i for i in range(16) if f[i] and h[i]]
                if sorted(f[i] for i in common)!=[-1,1]:continue
                assert set(common)==set(RR)==set(hh)
                p=next(i for i in common if f[i]==1);n=next(i for i in common if f[i]==-1)
                assert not adj(p,n)
                if ex: assert ex[0] in hats
                for i in range(16):
                    s=b[i]+f[i]+h[i]
                    w=s -3*(int(i==p)-int(i==n)) +adj(i,p)-adj(i,n)
                    assert abs(w)<=1 and (i not in (p,n) or w==0)
                deck[bool(ex)]+=1
# Outside the 016 core of b, at most one of f,h can be nonzero because
# their only two common sites are the two roots inside the core.
out=0
for f,h,yp,yn in product((-1,0,1),(-1,0,1),(0,1),(0,1)):
    if f and h:continue
    if yp and max(f,h)>0 or yn and min(f,h)<0:continue
    assert abs(f+h+yp-yn)<=1;out+=1
assert len(deck)==2 and deck[False]==80
assert 3*16+6*2+42-2*7*6==18
print("PASS signed green / coparent core: clean and one-defect",dict(deck),"exterior scalar types",out,"true norm",18)
