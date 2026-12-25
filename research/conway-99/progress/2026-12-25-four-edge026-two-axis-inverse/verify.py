"""Exact finite auxiliaries for the general combinatorial proof, standard library."""
from itertools import combinations,permutations
assert [a for a in range(5) if 2*a*(4-a)<=4]==[0,4]
assert min(sum(1 for i in S for j in T if ((i in U) != (j in V))) for S,T in [(range(4),range(4))] for x in range(5) for y in range(5) if (x,y) not in ((0,0),(4,4)) for U in [range(x)] for V in [range(y)])==4
flips=[3,5,6]
for seed in range(8):
    targets={seed}
    for v in flips:
        targets|={i^v for i in targets}
    assert len(targets)==4 and all((t^seed).bit_count()%2==0 for t in targets)
assert 99-16==83 and 16*14-72==152
assert 12*16+2*16*16-72==632
assert 632-3*152+2*83==342 and 8*4**2+8*5**2==328
assert (342-328)//2==7 and 2*(40-28)-20==4
for w in range(3,17):
    for k in range(3):
        assert k*(w-2)<=(w-1)*(w-2)//2+(k==2)
assert 12>7+3 and 8>7 and 8>7-2+2
rows=range(4)
pats={}
for pi in permutations(rows):
    W=[{j for j in rows if j not in (i,pi[i])} for i in rows]
    f=sum(i==pi[i] for i in rows); cap=2*sum(map(len,W))
    assert cap==2*(8+f)
    if cap<20:continue
    pats[f]=pats.get(f,0)+1
    if f==2:
        for V in [W,[{j for j in rows if i in W[j]} for i in rows]]:
            assert all(any(len(V[a]&V[b])==2 for a,b in combinations(S,2)) for S in combinations(rows,3))
    else: assert f==4 and cap==24
assert pats=={2:6,4:1}
print('PASS: disjoint true matchings, no triple at fixed E, <=2 physical axes, two axes require common negative-field free root and four disjoint squares; remaining core not excluded.')
