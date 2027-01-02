# Two single-point contacts among four concurrent Fano axes

Zhang, Yongxian

At Seidel rank 38, on every palette of a hypothetical SRG(99,14,1,2), four distinct Fano axes through a site must include **at least two** pairs that meet only at that site. For any selected family of F such axes (no common point required of the whole family), write b,h for its numbers of pairs of absolute product two and four and n_i for the number of vertices on exactly i supports. Then

    2b + 4h ≤ 14F − n₁ − n₂.

At F=25 this gives **h≤20**. For the genuine *unoriented* 018,026 counts N,T it follows that **T+13N≥680**, in particular T≥680 if N=0. These are necessary restrictions, not an exclusion of the entire rank or a claim of realizability.

## Reduction to three rooted patterns

Orient the four axes positive at the common site p. Call a pair red, blue or strong if the absolute product is 1, 2 or 4. Their overlaps are respectively p alone, an edge through p or a square through p, with signs agreeing on the entire intersection. Use the [physical pair table](../2026-12-30-fano-anypair-native/), the [heavy-square theorem](../2026-12-31-fano-four-no-cheap-edge/) and the [two-per-edge bound at rank 38](../2027-01-01-fano-coedge-at-most-two/). In particular the fourteen neighbors (tips) of p form seven matched pairs; each axis uses four tips on its negative shore, no two matched, and at most two axes use the same tip. A blue pair uses one shared tip and a strong pair uses two.

There is [at least one red pair](../2027-01-01-fano-four-through-red/). Suppose there is exactly one. Write h₀ for the number of strong pairs among these six pairs. The five-blue case is [impossible](../2027-01-01-fano-four-at-most-four-blue/). If h₀=1 and the strong and red pairs are disjoint, the other two axes are both blue to both strong owners, [already excluded](../2027-01-01-fano-strong-square-common-blue/). The tip count gives 5+h₀≤8. In the saturated h₀=3 case each axis needs one plus its red degree as its strong degree, since its four tips are all shared. The strong graph would be a path with its two internal vertices the red pair, which is impossible since they would be joined strongly. For h₀=2 with adjacent strong edges the center must meet the red pair by the same tip inequality. Thus up to relabeling we have only:

| Chart | Strong | Red | Raw tip pairings | Tip types | After red bound | Signed choices | Orbits |
|:--|:--|:--|--:|--:|--:|--:|--:|
| all | 01 | 13 | 7,128 | 118 | 75 | 10,456 | 6,638 |
| h2_0 | 01,02 | 03 | 8,040 | 11 | 6 | 1,136 | 436 |
| h2_1 | 01,23 | 13 | 8,760 | 26 | 11 | 1,532 | 773 |

The chart name “all” refers only to the first row. For each pair insert its prescribed number of common tips. Fill each axis to four with private tips and the root link to fourteen with unused tips. Enumerate every matching, forbidding a repeated axis on a matched pair and requiring a matched crossing of the tip sets of each blue pair by the [mate-crossing lemma](../2026-12-26-all-rank-fano-light-edge/). The [red pair](../2027-01-01-red-fano-pair-125-one-edge/) uses at most two common mate classes. Sort each matching and take the least image under axis permutations preserving its strong and blue edges. These are changes of coordinates, not graph automorphisms.

Every unordered pair of nonmate tips has a unique second common neighbor, remote from p. These 84 labels biject with the 84 remote vertices since each such vertex sees two tips. For each axis its six other positives are precisely the six pairs from its four tips. There is one shared positive for each strong pair. Its three remote negatives form a matching on the six tips of its three untouched mate classes: every such tip sees p, so is bright and needs exactly one negative neighbor, whereas tips paired to a used tip already have a negative neighbor. There are eight matchings on the six labels avoiding mates (one edge between every two classes). Require all remote negatives distinct and outside all positives. Canonicalize the four negative matchings by all lifts of axis permutations preserving this tip board, including exchanges among tips of the same type. The generator records all orbit representatives. No restriction from an unpublished classification of exterior graphs is made.

## Checking the twelve remote negative rows

Each such vertex y of home axis i, with tip label L, has twelve remote neighbors. Their tip labels must use t exactly 2−[t∈L]−[mate(t)∈L] times, by the codegree with t. Its four neighbors on the positive shore of i are remote and their labels use each of its four home tips twice. They are precisely the complement of a matching in the six positive labels. This saturates the tip demand on the home four-set.

On every other axis j the vertex y is outside the support. It is blind or bright. If L contains a j-tip, y must take exactly one j-positive and no remote j-negative. Otherwise take either one remote site of each sign or neither (blind). Only a nonred pair can have a blind negative. Shared remote positives must be counted exactly once. The checker enumerates every subset of the shared positives and requires consistency with **every** incident block. Those in the home shore are already charged to the home tips and those outside are charged once before adding private sites. Complete the residual demands with arbitrary labels outside the four supports by choosing all possible one- or two-element sets of partners for the first tip still needed. The upper bits in the resulting row mask record blind memberships separately.

By the pair table, exactly one remote negative of i must be blind to j for each nonred pair i,j, none for a red pair. The other blind site of i for a nonred pair is a remote positive. For a negative y of i blind to j, this positive must miss the j-tips and be one of the two positives missed by y, since the blind set of j is independent. These two missed labels partition the four i-tips. Exactly one avoids the j-tips in a physical solution: the common tips are nonempty, so at most one can avoid them, and existence forces one. The checker requires this and excludes adjacency from that positive to a j-root or a j-blind. Two negatives blind for the same axis cannot be adjacent or be distinct negatives of the same home axis.

Choose the remaining row of smallest domain, testing all candidates. Adjacency of two assigned vertices must agree in both lists. Their remote common neighbors number exactly 2 minus their adjacency and the size of their tip intersection. If they have two remote common neighbors, those two already share both assigned vertices so cannot share a tip. The additional ledger enforces a cap of two on known common neighbors plus adjacency for every distinct pair. It starts with contributions from p and the fourteen tips and all known edges incident to these vertices. A newly assigned row adds one common neighbor for every pair in its fourteen neighbors and charges each newly identified remote edge only once. No count is rounded, and no timeout or unresolved search is accepted as a proof.

## The 25-axis implication

The [four-per-site theorem](../2027-01-01-fano-four-at-a-point-26-total/) gives k≤4 for the support multiplicity k. At k=4 at most four pairs are nonred by the calculation above. At k=3,2,1,0 use 3,1,0,0. Summing counts each blue pair at two sites and each strong pair at four, proving the displayed inequality.

Now choose 25 axes and put δ=4−k. Use a,b₀,c,z for the numbers of sites with deficits 1,2,3,4. Let X consist of the sites with odd deficit, x=a+c, and D=Σδ². The [deficit identities and cut](../2027-01-01-f25-strong-pairs-28/) give, with w the number of axes blind at each point,
~~~
a+2b₀+3c+4z=46,   x=0 or x≥8,   Aδ=2(δ+w−1),
L=Σδ(k+w)=150−4h ≥ max(3x+4b₀,46+2x−4c).
~~~
Since Σ k(k−1)=600+2b+6h=866+D, substitution in the pair inequality gives D+b₀+c≤84+2h. For h≥21, with h≤37 from L≥0, the elementary integer loop in the verifier leaves only
~~~
(h,a,b₀,c,z) = (21,12,6,2,4), (21,13,3,5,3), (21,14,0,8,2), (21,16,0,6,3).
~~~
All have L=3x+4b₀. Thus w vanishes wherever δ>0. At a site of deficit one the neighbor-deficit sum is zero; all its neighbors have zero deficit. At deficit two the sum is two and so there is exactly one deficit-two neighbor. Thus b₀ is even. At deficit three the sum is four and the only possibility is a single deficit-four neighbor, since the deficit-two sites are already paired. Similarly a deficit-four site must see two deficit-three sites. Thus c=2z, leaving only the last tuple. Here X is independent of size 22 and each deficit-four site sees just two of X. But all outside vertices must see four of X: the 77 counts have sum 14·22 and sum of squares 14·22+2·22·21 by the graph parameters. This is a contradiction.

Finally [26 axes are already excluded](../2027-01-02-f26-bb-atlas/conclusion.md). Use the [679 joint inventory](../2027-01-02-ordinary-grid-transfer-679/) for the full family. It already gives T+13N≥682 for F≤24. At F=25, dropping the nonnegative 964N term and using the grid bound R≤828, the numerator for 2399(T+13N) is at least
~~~
1988781 + 292(375−20) − 18600·25 + 882·2 = 2399·679+284.
~~~
Thus T+13N≥680. The h=21 case really matters: substituting 21 instead would fall short by eight.

## Reproduction

Run `python3 -IBu verify.py` with a GNU-compatible C++17 compiler and Python 3.10 or newer. No solver or input archive is needed. For a half-open piece use `--board all --start 0 --stop 5568` or the corresponding intervals on the three named charts. Only a cover of all three chart ranges is a complete computation. The generator and hashes are checked on each call. The arithmetic alone (`--arithmetic`) assumes the rooted theorem and does not establish it. The C++ search treats any branch reaching its node limit as unresolved, which fails verification just as a surviving assignment would.
