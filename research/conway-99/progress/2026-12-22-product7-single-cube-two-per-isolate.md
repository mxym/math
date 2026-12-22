# At most two cubical product-seven single-opposition sources per isolated 121 pivot

Assume no genuine 026 or 228. Counting actual charged 121 fields and unordered pairs of unoriented true020 lines as in 8bd9bc7a24fbe4918728224edb7420344ee8c98b, one isolated positive t of h has at most TWO single-opposition cubical sources. Therefore K71 ≤ 6 U121. With 8cff5b4bd10e17031da35e369f84941be0185aac this gives K71 + K72 ≤ 9 U121 and K71 + 2 K72 ≤ 12 U121. No rank or additional forbidden shell is used. Here is a reduction to 24 assignments, independent of the original 226,800-assignment exploratory check.

Recall the eight neutral sites Z in N(t), four other h-positive sites R (two primary endpoints p,q and two isolates i,j), and ten far old-negative sites A. An A has two R parents and two Z parents; the latter form the edges of a simple graph L on Z. The R-parent pair multiplicities are pq:1, ij:1, pi:2, pj:2, qi:2, qj:2. For a cubical source, the 020 fields f,F are the two owners. Within R each owns one primary and one isolate; in Z each owns four sites. Within L a Z-color cut S must divide its ten edges into four internal edges per side and two crossing edges. An A on an internal edge has that owner. An A on a crossing edge has both R parents of its owner. There is exactly one crossing edge per owner and exactly two A with both R parents of each owner; the one on an internal edge sees all four of its owner's private neighbors, hence misses its cube. These facts, uniqueness of the full ownership given the Z cut, at most two cuts, and at most two cube completions for one ownership, were proved in 8bd9bc7a.

There are exactly four degree-three and four degree-two Z sites, with a physical distinction among the degree-threes. In N(t) the six near h-negatives match to six Z, leaving two Z as mates of each other. A neutral Z site sees either one or two h-positives, hence respectively three or four old negatives. Besides t, a positive neighbor is possible only at one of the other two isolates; because t has both its common neighbors with each primary already among the near negatives, neither primary contributes. There is exactly one exceptional neutral neighbor of t and each other isolate, by the dark-witness 121 theorem (cost21-six-exceptional-dark-witnesses.md). Each exceptional z sees two positives and every neighbor outside the negative shore misses all positives. Its N(t)-mate is thus old negative, not Z. So the two exceptional Z and the two mutually mated Z each have degree three in L (count far negative neighbors, subtract the near mate if present). All other Z have degree two.

If only one cut is viable, the previous bound of two cubes per cut suffices. If two cuts coexist, suppose one has two completions and call that cut the first. Up to complement the second cut swaps either one or two vertices each way. A two-by-two swap cuts at least two of the four old internal edges on EACH side (two vertices on each half allow only one edge within each half); this is already four crossings, impossible. In a one-by-one swap, each moved vertex initially has internal degree at least one (a simple graph with four edges on four sites has no isolate). Exactly two crossings in the second cut then require internal degree one on both moved vertices, and both old crossings change to internal. The two internal four-edge graphs are consequently triangles with pendant edges. Each pendant tip has original degree ≥2, so the two old crossings connect one pendant tip to the opposite triple in each direction. They cannot enter the opposite hub (its degree is already three before crossings); therefore use one of the two nonhub triangle vertices on each side.

Relabel so the first side is {0,1,2,3}, the other {4,5,6,7}. The edge list, indexed e0 through e9, is
           01,02,03,12,45,46,47,56,17,35.
The second cut is {0,1,2,7} against the rest. Its degree-three sites are the same four 0,1,4,5 and none moves. The two exceptional Z sites adjacent to the two isolates in R must have the opposite owner from that isolate (all R and Z owners occupy the negative shore). Consequently neither isolate in R changes its owner when the cuts are oriented as listed.

In the first cut the crossing e9=35 must belong to the first side: site 3 has just one internal edge and needs at least two incident A of its own color (in addition to t and at most one cube point). Likewise e8=17 belongs to the other side. Normalize the R labels 0=p,1=q,2=i,3=j so the first owner has 0,2. The R-parent labels of e9 and e8 are then 02 and 13. In the first cut the Z hubs 0,4 already see t and three internal A of their own field, so they miss the cube (and every completion). On each side its other three Z sites see t and exactly two own A, so meet the cube. Each owner has six private negative sites (four Z and two R), and exactly four are used for its cube's four outside positive-corner contacts. Thus exactly one R is blind on each side as well as its hub.

If the two completions exist, their disjoint cube difference is a genuine 016. The two hubs and t, the two indicated blind R, and each owner's internal A with same-colored R parents are all height zero for this 016. If such an A touched its own hub it would give the five-distinct-vertex path (its blind R, A, its hub, t, the other hub). This contradicts the universal zero-height forest theorem (research/conway-99/unpublished-neighbor-sieve/n16-zero-star-forest.md: each component is a path on at most four sites or a claw). For either first-cut side there is only ONE internal edge not meeting the hub, namely e3=12 and e7=56. Thus e3,e9 both have R-label 02, and e7,e8 both have R-label 13.

In the second cut the crossing e6=47 belongs to its first side (tip 7) and e2=03 to its other side (tip 3), by the same degree argument. Each must take a same-owner R pair. Since the pairs 02 and 13 already had their two occurrences, and the isolate owners did not change, the only possibilities are 12 on e6 and 03 on e2. The second owner split of R is {1,2} vs {0,3}. The unused e0,e1,e4,e5 labels are exactly a permutation of 01,23,03,12, giving 24 cases. The following verifier checks actual common-neighbor capacities and the zero-height forest on just the 23 known sites t,R,Z,A. It does not use external signatures, or extra h-negative placements. Eight labelings pass both coloring degree requirements; eight choices in total also satisfy the 23-site necessary codegree conditions. Four of these have a zero-height component on at least five vertices, and each of the other four has a zero-height triangle. Thus there cannot be two completions of either one of two distinct viable cuts. Together with the one-cut case this proves the assertion.

```python
from itertools import permutations, combinations
from collections import Counter

E=[(0,1),(0,2),(0,3),(1,2),(4,5),(4,6),(4,7),(5,6),(1,7),(3,5)]
S={0,1,2,3}; T={0,1,2,7}
def owners(L,B,W):
    out=[]
    for (z,z1),(a,b) in zip(E,L):
        if (z in B)==(z1 in B): side=(z in B)
        elif (a in W)==(b in W): side=(a in W)
        else: return
        if sum(c!=side for c in (z in B,z1 in B,a in W,b in W))>1:return
        out.append(side)
    if sum(out)!=5:return
    if any(not 2<=sum(out[j]==(z in B) and z in E[j] for j in range(10))<=3 for z in range(8)):return
    if any(not 3<=sum(out[j]==(r in W) and r in L[j] for j in range(10))<=4 for r in range(4)):return
    return out
ct=Counter()
for g0,g1,g4,g5 in permutations([(0,1),(2,3),(0,3),(1,2)]):
    ct['labels']+=1
    L=[g0,g1,(0,3),(0,2),g4,g5,(1,2),(1,3),(1,3),(0,2)]
    if any(sum(z in E[j] and r in L[j] for j in range(10))>2 for z in range(8) for r in range(4)):continue
    o=owners(L,S,{0,2})
    if o is None or owners(L,T,{1,2}) is None:continue
    ct['two']+=1
    for z,z1 in combinations([0,1,4,5],2):
        if (z,z1) in E:continue
        for zi,zj in permutations({0,1,4,5}-{z,z1}):
            if any((z in B)==(z1 in B) or (zi in B)==(2 in W) or (zj in B)==(3 in W) for B,W in [(S,{0,2}),(T,{1,2})]):continue
            N=[set() for j in range(23)]
            def add(x,y):N[x].add(y);N[y].add(x)
            add(8,9);add(10,zi);add(11,zj);add(z,z1)
            for j in range(8):add(22,j)
            for j,((x,y),(a,b)) in enumerate(zip(E,L)):
                for u in (x,y,8+a,8+b):add(12+j,u)
            if any(len(N[x]&N[y])>2-(y in N[x]) for x,y in combinations(range(23),2)):continue
            ct['cores']+=1
            c=[j in S for j in range(8)]+[r in (0,2) for r in range(4)]+o
            Z={22}|{x for x in range(22) if (x<8)+sum(c[y]==c[x] for y in N[x] if y<22)==4}
            assert len(Z)==7
            def reach(x):
                D={x}
                for _ in range(7):D|=set.union(*(N[y] for y in D))&Z
                return len(D)
            if max(map(reach,Z))>4:continue
            ct['small']+=1
            if any(x in N[y] and x in N[z] and y in N[z] for x,y,z in combinations(Z,3)):continue
            ct['survive']+=1
assert ct=={'labels':24, 'two':8, 'cores':8, 'small':4} and ct['survive']==0
print('PASS',ct)

```