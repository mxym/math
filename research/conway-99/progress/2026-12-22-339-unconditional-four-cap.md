# Remove the fivefold exception completely: four native far matchings per physical positive triple

Zhang, Yongxian

**Result.** On every hypothetical Conway graph, in any rank without any missing-shell assumption, no given independent positive triple P supports more than FOUR of the exceptional true 339 fields whose twelve far negative sites form six disjoint edges. This only excludes the fivefold saturation, not any one matching field or the entire six-family face. It does not cover the separate six-far-negative cycle exception. Use the fivefold station geometry/ten native triples proved in the [companion note](2026-12-22-339-fivefold-native-edge-demand.md). All previously derived price claims for a putative fivefold are consequently vacuous, not new population lower bounds in an arbitrary graph.

Recall that each of the 30 privately rooted vertices u has a label among C(5,2), given by membership in the private zero decks for its two exceptional colors. For each pair ij exactly three private sites have that label; T_ij is this triple. Each of the three old roots has precisely four occurrences of each color in its private 10-set. The labels among a private site's five private neighbors form a loopless 2-regular multigraph on the five colors, either a C5 or a C3 plus a doubled edge (digon). Either it is a common neighbor of precisely one distinct pair of sites in some same label T or it is no such witness. For each T let r(T) denote the number of its pairs that share the same private root, e(T) its internal edge count. Its required number of private common-neighbor witnesses is exactly 6−e(T)−r(T); the three old roots supply r(T), H and all five F sectors supply zero. Each triple is the whole +1 shore of a genuine 339; e(T)=2 is impossible because the sum of the three site vectors minus that field produce a neutral signed-unit 014 with an impossible zero common neighbor of two same-sign sites. Any triangle T must be transversal, since a private root cannot also cap one of its edges. Put d(T)=3−e(T)−r(T). Then the total number of private sites lacking a digon is exactly −Σ_T d(T).

Use pure, mixed and transversal for the three root-occupancy patterns 300,210,111, with r=3,1,0 respectively. On a pure/mixed label e≤1; on a transversal e≤3. Thus Σd≤0 implies #pure≥#mixed. We need only three tiny root-inventory shapes. There are 148 0..3 vectors on the ten edges of K5 with weighted degree four at each color; take three such vectors with column-sum 3 everywhere. Of these precisely 391 ordered arrays survive #pure≥#mixed (with all five colors and all three roots still labeled). Up to their independent relabelings there are three orbits:
```
 (#pure,#mixed,#transverse)     other information used
 (0,0,10)                      all transverse
 (4,4,2)                       transverses 03,13; complementary 24 pure
 (6,0,4)                       pure graph K4; four transversals form its complementary star
```
Below is the independent standard-library replay. This finite step merely classifies degree-constrained color multiplicities, not possible Conway graphs. No solver is needed.

**Triangle matching fact.** If T_ij really is a triangle, each x in this T has two private neighbors with that label. They use up both occurrences of colors i,j in its five private neighbors. The other three neighbor labels are exactly the three pairs of the complementary three colors, once each. In particular such a triangle has a perfect matching to each disjoint label's three-site group: each of its three sites sends exactly one edge there and nobody exterior can have two neighbors in an actual triangle because the pair's physical cap is already used. Two real triangles ij and ik send one neighbor apiece to every y in the complementary group T_ab (a,b the two colors outside i,j,k). Hence, if y has a digon, its doubled label must be ab: the two fixed labels use i twice and j,k once each. When T_ab has at most one edge, no y in this group can have a digon, since it would require two internal neighbors.

**Exclusion of the three orbits.**
1. On the all-transversal orbit, Σd≤0 forces every e=3. The ten triangles are linked by perfect matchings exactly when their labels are disjoint. Each matching edge has no private cap (the disjoint-label graph of K5, Petersen, is triangle-free; within two groups all cross edges form a matching), no F cap since its colors are disjoint, and no H cap. It needs a common private root. Every u has three such edges, hence would have three neighbors in its own root's link, a matching. Impossible.
2. On the four-pure/four-mixed/two-transversal orbit, reaching Σd≤0 forces every pure and mixed group to have exactly one edge and both transversal groups to be triangles, all private sites have a digon. The two transversals 03 and 13 share color 3, their complementary group 24 is pure, and the preceding triangle matching fact forces all three of its sites not to have a digon. Contradiction.
3. On the six-pure/four-transversal orbit relabel so the pure groups are the six pairs within {1,2,3,4}, the transverse groups i5. Write k for the number of these four transversal groups that are not triangles. Each nontriangle transverse contributes d≥2; each pure group contributes at worst d=−1. Thus the number of private sites without a digon is at most 6−2k, in particular k≤3. Each pair of the 4−k real triangles forces a different complementary pure group to lack all three digons. We need 3·C(4−k,2)≤6−2k, false for k=0,1,2. At k=3 all six pure groups are forced to have one edge, the three nontriangle transverse groups one edge each, and every private site has a digon. Rename the sole real triangle as 45. Its three disjoint labels 12,13,23 are pure. Every y in the union of their three groups (9 sites) has one neighbor in T45. Its doubled label cannot use 4 or 5, hence must be one of 12,13,23. But each of these three pure single-edge groups can receive only 6−e−r=6−1−3=2 private witness sites, six in total. Nine cannot fit. This is the final contradiction.

**Standalone multiplicity replay (Python 3).** The ten edge positions are lexicographic on pairs of colors 0..4. Expected output: 148,391,3, then the representative integer rows shown underneath.
```python
from itertools import combinations, permutations
E=list(combinations(range(5),2))
def allocations():
 def rec(k,deg,row):
  if k==10:
   if deg==[4]*5: yield tuple(row)
   return
  i,j=E[k]
  for t in range(1+min(3,4-deg[i],4-deg[j])):
   dd=deg[:]; dd[i]+=t; dd[j]+=t
   if all(dd[v]+3*sum(v in e for e in E[k+1:])>=4 for v in range(5)):
    yield from rec(k+1,dd,row+[t])
 return list(rec(0,[0]*5,[]))
A=allocations(); pool=set(A); exact=[]
for a in A:
 for b in A:
  c=tuple(3-x-y for x,y in zip(a,b))
  if c not in pool:continue
  kinds=[''.join(map(str,sorted(x))) for x in zip(a,b,c)]
  if kinds.count('003')>=kinds.count('012'):exact.append((a,b,c))
P=[tuple(E.index(tuple(sorted((p[i],p[j])))) for i,j in E) for p in permutations(range(5))]
def canonical(t):
 return min(tuple(sorted(tuple(a[k] for k in p) for a in t)) for p in P)
reps=set(map(canonical,exact))
print(len(A),len(exact),len(reps))
for t in sorted(reps):print(t)
```
```
((0,0,1,3,2,1,1,2,0,0),(0,3,1,0,1,1,2,0,0,2),(3,0,1,0,0,1,0,1,3,1))
((0,0,1,3,3,1,0,1,0,1),(0,3,1,0,0,1,3,1,0,1),(3,0,1,0,0,1,0,1,3,1))
((1,1,1,1,1,1,1,1,1,1),(1,1,1,1,1,1,1,1,1,1),(1,1,1,1,1,1,1,1,1,1))
```


An independent implementation regenerated all 148 one-root arrays, all 391 eligible ordered triples, and exactly the same three canonical orbits, without using the displayed representative list as input.
