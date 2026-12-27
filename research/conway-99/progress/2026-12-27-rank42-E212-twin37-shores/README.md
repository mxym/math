# E212: two repeated exceptional stations cannot be adjacent

Zhang, Yongxian

Assume the [three-class E212 ledger](https://github.com/mxym/math/commit/45754170ab3b6d29705801187c6351dd48d832dc), and take its final row only: physical E=C=212, u=35, m=2, n=37, real defect rank six. Let p,q be the two exceptional stations with equal transfer column s; H comprises the other 35 exceptional stations, O the other 62 ordinary stations. The physical graph rank here is 42. We prove:

- p and q are nonadjacent, and have the same s-coordinate, either +1 or zero. If that coordinate is zero, **both** common neighbors lie outside the 37 exceptional stations.
- If the two stations are positive, either one or two common neighbors lie outside; no graph or entire E212 class is excluded by this result. The two single-repeat rows of the E212 ledger are not under this argument.

**Native two-shore calculation.** Let a be adjacency of p,q, let l of their 2−a common sites be in O and h=2−a−l inside. The [native difference](https://github.com/mxym/math/commit/7e4a800dea88d62bf8093a3daa28bcd07321743b) forces the two anchors and all 24 exclusive neighbors into the exceptional set. The r=11−h vertices R not touching either anchor account for the rest. Write v=e(R), and j_i,j_o for their incidences to the inside/outside common sites. Apply the [published integer shore inequalities and two-sided four-walk test](https://github.com/mxym/math/commit/1095a4559940e80b85732df8da0ab908588afe0b) at n=37,k=6, retaining rather than discarding its necessary arithmetic tuples. This gives 14,424 distinct (anchor degree,e,T,M,four-cycle count) rows. For l=0 there are none. For l=1 there are 351 rows giving these ten (e,T): (114,12), (115,12/13), (116,13/14), (117,14/15), (118,14/15/16). For l=2 there are 14,073 rows and 67 (e,T) pairs with e≥110. If a=1 the anchor wedge count gives e≤115, so only the first three l=1 pairs persist. These necessary rows do not assert existence.

**True physical signs.** Symmetry of the transfer matrix and its equal p,q columns imply s_p=s_q. There are six positive sites, seventeen negative sites, and no edges among positives; negatives span precisely one edge. Each positive sees six negatives. Each zero site sees i positives and i+2 negatives for a height i≤2 [sign-neighborhood theorem](../2026-12-25-rank42-unique123-high-footprints). On O the ordinary mutual copy map f is an involution, and s_x=−A_{p,f(x)}=−A_{q,f(x)}. Indeed the x-column of the symmetric transfer is d_{f(x)} there. Thus O contains exactly l negative sites and no positives. If the anchors were negative, at most one other negative vertex could touch either of them (there is only one negative edge in the whole graph), yet H contains 15−l≥13 negatives and R has at most eleven vertices. The anchors therefore cannot be negative.

Suppose the anchors are both zero and l=1. Let i,j≤2 be their positive neighbor counts. If t of the outer common sites are negative and b_+,b_- of the inner common sites are positive/negative, the exact counts of positives and negatives in R are
```
P_R = 6−i−j+b_+ ,
N_R = 17−l−(i+j+4−2t−b_-).
```
Here b_++b_-≤h and 0≤t≤l. Requiring P_R+N_R≤11−h forces i=j=2, t=b_+=b_-=0. Thus R contains 2 positives, 8 negatives and either 0 (a=0) or 1 (a=1) zeros. Within R the signed vertices span at most 2·6+1=13 edges, and one zero can add at most six edges to them. In the nonadjacent case the wedge identity is e=100−j_i−2j_o+v; it requires v≥14. This contradicts v≤13. In the adjacent case e=93−2j_o+v requires v≥21, contradicting v≤19. Consequently no zero pair has l=1. An adjacent pair requires l≤1 and cannot be positive (positives are independent). This closes adjacency altogether.

**Replay.** Use Python's standard library: `python3 -I -B verify.py NATIVE_SEVEN_TEN_DIR ORIGINAL_NATIVE_PAIR_DIR`. These are the verifier directories at [1095a455](https://github.com/mxym/math/commit/1095a4559940e80b85732df8da0ab908588afe0b) and [0b877652](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489). The code regenerates all tuples, checks the sign splits and the integer contradictions. Only the one new shore size is replayed.

Independent cold replay (fresh cloud, upstream input programs): 3,593 initial arithmetic candidates; successive shore-stage counts 5,228 / 43,383 / 43,322 / 14,424. Both signed R-edge contradictions pass; exit 0.
