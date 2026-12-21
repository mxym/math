# Every ten-edge eight-set in a 337 has a four-by-four structure

Zhang, Yongxian

Fix a 337 marking b and suppose signed-unit 026 is absent. Let S be **any** eight negative vertices spanning ten edges, not necessarily a whole component. Four vertices have degree two in S and are pairwise nonadjacent. The remaining four have degree three in S and span exactly two edges. In particular no such eight-set contains a tight six-set. This gives a short independent derivation of the size-eight whole-component skeleton but holds even when edges leave S.

By the [seven-site bound](README.md) no vertex has degree less than two in S. The full negative degree of a negative vertex is 2 plus its number of positive neighbors, hence at most four. Suppose two degree-two vertices are adjacent. Removing them deletes exactly three edges, leaving a seven-edge six-set T. Each deleted vertex touches T and they are adjacent to each other, contrary to the [independent outer negative boundary of a tight six-set](PACKING.md). Hence all k degree-two vertices are independent. Handshaking gives k≥4, while their 2k edges into the rest require 2k≤20−2k, hence k≤5. For k=5 the remaining three vertices have degrees 4,3,3, and all ten edges are between the two degree classes. Each of the five degree-two sites uses a pair of the three higher-degree ones. The degree-four site sees both original positives p,q. Each degree-three site sees at least one of them. Thus the two pairs involving the degree-four site have room for at most one common neighbor inside S apiece; the third pair has room for at most two. Four slots cannot accommodate five degree-two sites. This proves k=4 and the degree sequence (3,3,3,3,2,2,2,2); subtracting the eight edges across the degree cut leaves the two upper edges. If a tight six were contained, restoring the two omitted sites must add exactly three edges: minimum degree two in S forces the omitted pair adjacent and both of degree two, already excluded.

**Small shape list.** Label the four upper vertices 0,…,3. A row gives their two edges, followed by the unordered multiset of four upper pairs used by the four unlabeled lower sites. Before assigning original root contacts, the five possibilities surviving the common-neighbor cap, up to permutations of the four upper vertices, are
```
01 02 | 01 13 23 23
01 02 | 03 12 13 23
01 23 | 01 02 13 23
01 23 | 02 02 13 13
01 23 | 02 03 12 13
```
These are necessary uncolored incidence types, not asserted graph realizations. For a whole component, full negative degree equals degree in S. The four upper sites are therefore exclusive contacts, the four lower sites far, and c=0. Their [whole-component height formulas](COMPONENT-HEIGHTS.md) give x=y=2. The nine more finely **root-colored** shapes (12 when p,q are ordered) refine these five uncolored types; they are not an alternative count of the same equivalence relation.

**A rank-free family transfer not requiring a whole component.** With D=3I−A, f=b+1+D1_S has charge two and cost 34. No original positive can miss S. Indeed if p missed S, all four upper sites would see q. A lower site cannot see q as this would give its edge to q two common upper neighbors, so q has exactly four S-neighbors. Then f_p=2, f_q=−2; f−d_p would have charge one and cost 21 but still have value −2 at the nonadjacent q, contradicting the signed-unit 121 classification. The roles may be reversed. Any exterior negative sees at most one S-site, since [nine negatives](README.md) span at most eleven edges. On S, f equals one at a lower site, zero at an upper site. On old zeros it is 1−h, and at roots 2−x or 2−y. Thus f has **no positive double**. It is therefore either a unit 234, or has one negative double, which yields a genuine 337 by adding its site mark. Indeed an entry ≤−2 in a charge-two cost-34 field allows translation to a charge-three field of cost ≤37; an entry below −2 is impossible by the signed sum −33, and a second negative double would persist when adding the site mark, contradicting the unit nature of the resulting cost-37 field. These translations preserve fixed-extension eligibility.

In the negative-double case f has five positive entries, four at the lower sites, and the unique double's site must see four of these five to yield the two positives of the 337. If the double is at an original zero, that zero thus sees three lower sites, no upper site, and the one remaining f-positive (it has exactly three contacts to S). Each old root sees at most four S-sites, since f has no entry below −2. A double at an original root can only occur when that root sees four S-sites. This is a necessary transfer, not a proof of existence of either field distribution.

Finally, if unit 228 is also absent, **the external negative neighbors of any such eight-set are independent**. Two adjacent negative boundary sites would make a ten-site set with at least 13 edges, and indeed precisely 13 since each touches S just once. The multiple-mark field 2(b+1)+D1_{10 sites} then has charge −2 and cost 28, independently of whether the ten-set is a whole component; all such fields are signed-unit. This boundary consequence uses the extra absence of 228; the four-by-four core itself does not.

## Reproduction (standard Python 3)
```python
from itertools import combinations, combinations_with_replacement, permutations
V=range(4); possible=list(combinations(V,2)); result=[]
for A in combinations(possible,2):
 for L in combinations_with_replacement(possible,4):
  if any(sum(v in e for e in A+L)!=3 for v in V): continue
  def image(parts,m):
   return tuple(sorted(tuple(sorted(m[v] for v in e)) for e in parts))
  if (A,L)!=min((image(A,m),image(L,m)) for m in permutations(V)):continue
  ns=[set() for _ in range(8)]
  def join(i,j):ns[i].add(j);ns[j].add(i)
  for i,j in A:join(i,j)
  for k,pair in enumerate(L,4):
   for j in pair:join(k,j)
  if any(len(ns[i]&ns[j])>2-(j in ns[i]) for i,j in combinations(range(8),2)):continue
  result.append((A,L))
for A,L in result:print(A,L)
assert len(result)==5

```
