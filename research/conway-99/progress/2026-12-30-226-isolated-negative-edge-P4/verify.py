from itertools import combinations,product
from collections import Counter
# Negative endpoint a, inner u,v, other endpoint b: 0,1,2,3. The three edge hats z,h,w:4,5,6.
E={tuple(sorted(e)) for e in [(0,1),(1,2),(2,3),(0,4),(1,4),(1,5),(2,5),(2,6),(3,6),(4,6)]}
def adj(i,j):return tuple(sorted((i,j))) in E
def D(i):return sum(3*(i==j)-adj(i,j) for j in range(4))
B=(0,1,0,1,-1,-1,-1);C=(1,0,1,0,-1,-1,-1)
assert tuple(b+c-D(i) for i,(b,c) in enumerate(zip(B,C)))==(-1,0,0,-1,0,0,0)
assert 21*4+2*4**2-14*3==74 and 7*2+4*4==30
for s in range(7,26):
    assert 104-2*s+74-120==58-2*s and 52-s-30==22-s
assert [s for s in range(7,23) if s not in (7,22) and min(s,29-s) not in (8,12,13)]==[9,10,11,14,15,18,19,20]
for mask in range(256):
    bits=[mask>>i&1 for i in range(8)]
    assert sum(bits[i]*bits[i+1] for i in range(0,8,2))>=sum(bits)-4
# The canonical Fano complement design, point and block labels are separately numbered 1..7.
P=set(range(1,8)); N=P.copy()
G={i:{j for j in N if (i&j).bit_count()%2}for i in P}
assert all(len(G[i])==4 for i in P) and all(len(G[i]&G[j])==2 for i,j in combinations(P,2))
assert [e for e in range(5) if 16+2*e<=16+8-e]==[0,1,2]
ct=Counter()
for a,b in product(N,repeat=2):
    if a==b:continue
    Na,Nb=G[a],G[b]
    for al,be in product(P-Na,P-Nb):
        if al==be:continue
        d={p:int(p in Na)+int(p in Nb)+(p==al)+(p==be) for p in P}
        if min(d.values())<1 or max(d.values())>2:continue
        w,=(P-Na-Nb); assert (w==al) != (w==be)
        # Reflect the path to normalize alpha=w; the other 84 orientations are also counted.
        ct['orient']+=1
        if w!=al:continue
        ct['normal']+=1
        pp=sorted(p for p in P if d[p]==2); ns=sorted(N-{a,b})
        assert set(pp)==(Na&Nb)|{be}
        for cp in product(range(2),repeat=3): # 1 assigns original B-negative, 0 assigns original C-negative
            if cp[pp.index(be)]:continue
            for cn in product(range(2),repeat=5):
                ct['tried']+=1
                if any(cp[i]==cn[j] and ns[j] in G[pp[i]] for i in range(3) for j in range(5)):continue
                ct['color']+=1
                assert sum(cn)-sum(cp)-1==4
                if sum(cn)-sum(cp)-1==0:ct['survive']+=1
assert ct=={'orient':168,'normal':84,'tried':10752,'color':84}
print('PASS 256 slot masks, all neutral shell costs, 168 oriented complementary Fano frames, 10752 colorings ->84 ->0; low Fano 3e<=8.')
