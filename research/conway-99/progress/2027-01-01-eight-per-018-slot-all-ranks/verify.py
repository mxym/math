from itertools import combinations, product
from math import comb
from collections import Counter
if not __debug__:
    raise RuntimeError("assertions are required")
U=range(4)
pin=list(map(frozenset,combinations(U,2)))
X=frozenset(range(6))
pairs=list(map(frozenset,combinations(X,2)))
# Check the positive deficit cannot be repaid with a high sender.
assert all(6-r>3 for r in range(10) if r+7<=9)
# Compute c and the three fixed ingredients directly on U+h+X.
c=[2]*4+[0]+[-1]*6
G=[set() for _ in c]
for i,P in enumerate([set(U)]+pin,4):
    for u in P:G[i].add(u);G[u].add(i)
sq=21*sum(t*t for t in c)-7*sum(c[i]*sum(c[j] for j in G[i]) for i in range(11))+2*sum(c)**2
cm=sum(t*z for t,z in zip(c,[9]*4+[-9]+[-6]*6))
assert (sq,cm)==(806,108)
rel=[]
for a in range(5):
    for gap in range(12):
        m2=9*18+2*(8*36+2*a-gap)
        z2=sq+m2-14*cm
        r2=z2+21*4+2*16+2*4*(-14+4)
        if r2>=66+6+8:rel.append((a,gap))
assert [t for t in rel if t[0]<=3]==[(3,0)]
# Test the two crossing sizes without any guessed metric on X.
for e in (11,12):
    possible=set()
    for Q in combinations(list(range(6))+[6,7,8,9],4):
        # labels >=6 have one or zero contacts with U; allowing arbitrary singleton
        # neighbours is unnecessary since even their aggregate maximum will fail.
        qmax=sum(2 if i<6 else 1 for i in Q)
        for v in range(5):
            if e==11 and v>3:continue
            if qmax+v<e:continue
            assert qmax==8 and e==v+8
            if e==11:
                if any(1+sum(j in pin[i] for i in Q)>3 for j in U):continue
                a,b=X.difference(Q)
                assert not pin[a]&pin[b]
            possible.add(v)
    assert possible=={e-8}
assert all(18+3+2*k>45//2 for k in (1,2,3))
# A repeated omitted pair partitions X into pairs of disjoint pin edges.
def match(R):
    if not R:yield ();return
    i=min(R)
    for j in sorted(R-{i}):
        p=frozenset([i,j])
        for T in match(R-p):yield (p,)+T
M=list(match(X))
O=[R for R in M if all(not pin[i]&pin[j] for i,j in R)]
assert len(M)==15 and len(O)==1
O=O[0]
tested=0
for R in M:
    if set(R)&set(O):continue
    lines=list(O)*2+list(R)
    assert all(sum(x in p for p in lines)==3 for x in X)
    for i in (6,7,8):
        permitted=[j for j in range(9) if not lines[i]&lines[j]]
        twins=[j for j in permitted if j<6]
        assert len(permitted)==4 and len(twins)==2
        common=[X-lines[i]-lines[j] for j in permitted]
        assert sum(map(len,common))==8
        a,b=(X-lines[i]-lines[twins[0]])
        assert lines[twins[0]]==lines[twins[1]] and len(pin[a]&pin[b])==1
        tested+=1
assert tested==24 and (3*4+6*5)//2==21
print("PASS: three tens, all crossing eleven; 21 repeats; 8 matchings, 24 singleton contradictions")
