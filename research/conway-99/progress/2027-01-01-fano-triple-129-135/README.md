# All four unmarked Fano triple maps are injective at every rank

Zhang, Yongxian

Select an unordered triple of distinct unoriented genuine Fano axes through a physical vertex p. Each pair must either meet just in p (call it red), or meet in p and a negative tip adjacent to p after all three axes are oriented to be positive at p (call it blue). No tip may be used by all three. Let b be the number of blue pairs. These are actual intersections, not just prescribed absolute Gram products. In particular no product-four pair is admitted; a product-two pair whose other intersection is a nonneighbour of p is not admitted. The no-triply-used-tip assumption is automatic at station rank 38 by the [two-per-edge theorem](../2027-01-01-fano-coedge-at-most-two/README.md).

Write L_b for the number of such marked triples in the graph and U_j for genuine charge-one labels of cost j. There is one charge-positive receipt per triple, **without marking any vertex of that receipt**:

| b | genuine receipt | maximum number of preimages |
|---|-----------------|----------------------------|
| 0 | 129, with 2 or 3 positive edges | 1, without a rank restriction |
| 1 | 131 | 1, without a rank restriction |
| 2 | 133 | 1, without a rank restriction |
| 3 | 135 | 1, without a rank restriction |

In particular L_b ≤ U_(29+2b) at every rank, with U_29 restricted to two or three positive edges when b=0. No rank-38 cycle bound, numerical census or assumption of realizability is needed.

**Translation.** Put S=f+g+h after orienting at p. The ordinary-root field is d_p=3e_p-Ae_p, of charge one, square 23, with d_p·f=7f(p) for a neutral Fano and d_p·d_q=2-7[p~q] at distinct vertices. Define Y=d_p−S. The three inner products in S are 1 or 2, giving S²=48+2b, p contributes 3 and Y²=29+2b. Y is a unit label, not just a raw norm: on the 14 tips of p the three axes have twelve negative incidences, with exactly b distinct tips used twice. A used-once tip contributes zero, a used-twice tip +1, and the 2+b unused tips −1. Away from the link and p, the eighteen private positives and the nine far negatives of the three axes are all distinct, contributing respectively −1 and +1. Thus Y has 9+b positive and 20+b negative sites and Y(p)=0.

For b=0 each positive of Y lies in one of three far-negative triples. A pair of arms has s=0 or 1 far–far matching edges, and uses 1+s common mate pairs at p by the [red-key bound](../2027-01-01-red-fano-pair-125-one-edge/README.md). Since the twelve used tips are distinct, at most two of them are mated outside their union. Of the seven mate pairs, therefore five or six connect different arms. Each of the three pairwise counts is 1 or 2, giving (1,2,2) or (2,2,2). The nine positives span precisely 2 or 3 edges. Only this extra statement about the positive graph needs the red-key bound.

**Same mark.** If p is known, S is recovered. Its inner product with a parent in the chosen orientation is 16 plus its number of blue neighbours among the other two parents. Every other Fano line has absolute product at most 12 with S, by the [Fano angle list](../2026-12-24-no-orthogonal-fano/README.md). Consequently the oriented parents and their unordered triple can be read from S.

**Different marks.** Suppose T is another triple sum for the same Y, with different mark q. Both sums have the same norm and S−T=d_p−d_q, hence
~~~
S·T = 27+2b−7[p~q].
~~~
Adjacent marks are impossible. Since Y(p)=Y(q)=0, S(q)=T(p)=−1. Exactly one parent of S is negative at q and one of T negative at p; all three parents of each sum are positive at their own mark. In the resulting three-by-three cross table their row and column contribute at most −2 at the crossing and at most −1 at each of the other four cells. Here a sign disagreement forces negative product, and two such disagreements force product at most −2; these are the rank-free [sign facts](../2026-12-31-fano-125-127-inverse/README.md). The only possible shared line in those five cells would have opposite orientations. The other four cells are distinct-line pairs and contribute at most 4 each. Thus S·T<=10, not the required 20+2b.

For nonadjacent p,q each is completely outside the other three supports: the sum there is zero, and the admissible overlaps within a triple have no cancellations. Hence the two triples have six distinct axes. Moreover at every station where S and T are both nonzero they have the **same sign**. This follows from S=d_p−Y, T=d_q−Y: apart from p,q each of d_p,d_q is 0 or −1, and Y is unit. The summands in each triple also never cancel at a site. Thus each cross pair has nonnegative product equal to its support intersection size, with any common signs aligned. Its possible positive products are 1, 2, 4.

### The positive square obstruction

Call a cross cell strong if its product is 4. We use only the following rank-free observation in the [signed contact proof](../2026-12-31-fano-heavy-neighbor-eight/README.md): for two **weak** parents u,v (product +1 or +2), a third axis a with products +4 to both must meet their common support. The later degree bound in that proof is not used. Here is the argument to make the scope explicit.

The two aligned contact squares on a come from [heavy pairs](../2026-12-31-fano-four-no-cheap-edge/README.md). On either side of a heavy pair, each sign has two shared sites, four private sites adjacent to exactly one opposite shared site, and a single remaining site blind to the other axis. Indeed the two opposite shared sites have exactly their two square neighbours in common, and their other two neighbours each give the four. The last site is the unique blind one of its sign by the [endpoint table](../2026-12-30-fano-anypair-native/README.md).

Suppose the squares are disjoint. In the blue case the common edge of u,v lies outside a. At least one of its ends is bright for a, since a's blind set is independent. This end has the same sign on u and v, so must meet an opposite root in each square. That gives two distinct neighbours of the same sign on a, impossible.

In the red case the [three opposite-blind roots](../2027-01-01-red-fano-pair-125-one-edge/README.md) on each parent all have its sign at the common mark. On a Fano shore labelled by nonzero binary triples with odd dot product as cross adjacency, the two blind roots corresponding to a contact square are the sums over the binary field of its two positive and its two negative labels, respectively. They are precisely the off-square sites missing both opposite shared sites. In any two disjoint squares, each square contains one of the two blind roots for the other, with **opposite signs** on the two squares. This last seven-point fact can be checked directly on the 168 ordered disjoint square pairs, as below. By alignment the resulting two roots, one on each parent and blind to the other, have opposite parent signs. This contradicts the common positive mark.

### Counting the strong cells

For nonadjacent p,q let the three parents at p index rows, the three at q columns. If one column is strong on two rows, the squares must meet by the observation above. The column cannot contain p. Therefore the rows must be a blue pair and the column contains their unique shared negative tip. The transpose statement holds as well.

* With b=0 no column can have more than one strong cell. There are at most three.
* With b=1 a column with two strong cells must use the unique blue pair. Three such columns would give a full row, impossible by the transposed rule. Thus at most five cells are strong.
* With b=2 a full column or row is impossible: its three parental pairs would all have to be blue. Six strong cells would require two in every row. Any two of the three rows would then share a strong column, making all three pairs blue after all. Thus at most five cells are strong.
* With b=3 a full column must contain all three different shared negative tips of the rows. Two full columns would share at least three sites, but their supports meet in exactly two. At most seven cells are strong.

If m cells are strong, the cross sum is at most 4m+2(9−m). These bounds give 24,28,28,32 respectively, all strictly less than the required 27,29,31,33. Thus in every case Y determines p and all three parents. This is an injection on the entire graph, not just at one chosen mark.

**Replay.** Run `python3 -IB verify.py`. The script checks the signed square fact, physical counts, link alternatives and all 512 cross tables for each pair of labelled blue graphs. No external dependency is needed.

