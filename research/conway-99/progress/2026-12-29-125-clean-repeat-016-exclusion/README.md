# The ordinary-016 complementary case is impossible for two zero-cap, same-key genuine 125s

Zhang, Yongxian

Suppose two genuine 125s have the same two positive matching edges X, and neither has a negative edge whose cap is positive. Their unoriented difference is **not** an ordinary 016, at any rank and for any palette. Together with the preceding [Fano exclusion](https://github.com/mxym/math/commit/6f66daba0656aa58273b0b2b122b59ecefd0d233), this leaves only genuine complementary Hoffman 222 or genuine 226 receipts. At each matching key at most two zero-cap sources occur. This does not rule out general 016 contacts, a source with a positive-capped negative edge, either of the two remaining types, or a whole rank.

**The complete support and the four corners.** Use the unordered-source notation of the [all-rank physical inversion](https://github.com/mxym/math/commit/a28775a3b69ac064c440cb3a7d856a63237d7dd9). For a genuine 125 on X its exterior one-neighbor and two-neighbor layers are B1 (32 sites) and B2 (10 sites); its positive shore is X plus a private triple in B0, and its negatives are B2 plus eight in B1. In a distinct pair with c common B1 negatives the unit neutral difference has square 22−2c. Thus for 016 one has c=3. Of its eight vertices per shore, three are the respective private positive triples P,N, and five, called p,n, are in B1. Choose the source orientation so Y₁ has positive X∪P and named negative sites n, while Y₂ has positive X∪N and named negative sites p. All signs agree outside the signed 016 support.

Use the all-rank [five signed support census](../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md) and [height census](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). We include all five crossing matrices, even any eliminated by a stronger published theorem. Each is 4-regular bipartite on two independent eights. Outside it the numbers of neighbors in both shores are equal, called height h, with exactly 11,64,8 exterior sites of heights 0,1,2. At a corner x∈X two binary choices, one in each of its free matched neighbor pairs, determine the extra B1 negatives of a zero-cap source there. In an actual pair each differing bit gives two opposite signed support points adjacent to each other, **both capped at x**. Their heights over all four corners sum to 8−c=5. Thus five disjoint support edges are grouped over X, with group sizes (2,1,1,1) or (2,2,1,0). In a group of two edges the four ends in one N(x) must induce a matching, and the two ends in either shore can have at most one commoner in the opposite shore, as x is another commoner. These conditions are necessary; the generator does not suppose that a labelled blank for a height-zero corner denotes a particular vertex of the 11. All realizations of that blank are covered by the same subsequent board test.

For each signed support list all permissible disjoint groups as above, then every matching on the four corners. These are representative markings of the **fully induced 20-station board** S: the sixteen signed points plus the four matched corners, with exactly the specified adjacencies to the support and between X. Deduplicate identical orderings of the same physical grouping, then quotient only by simultaneous relabelings which genuinely preserve the two colored shores and the given support graph. The code enumerates all row permutations and recovers their column permutations by equality of complete column masks. Every marked orbit is generated and removed as a set, with no overlap. The five totals are:

| signed support deck | marked boards | relabeling orbits | orbits needing signed prices |
|---|---:|---:|---:|
|8|36,480|4,560|326|
|6+2|27,936|4,656|597|
|4+4|37,248|1,178|76|
|4+2+2|22,320|1,400|275|
|2+2+2+2|17,856|96|42|

**Both real fields on the same graph.** All other stations are one of the following four categories, in order (X neighbors, common field value, population): (2,−1,10), (1,−1,3), (1,0,19), (0,0,47). This is because five one-neighbors of each sign are named and their common negative one-neighbors number three. For a point with fully known neighbors inside S (its mask), define, in either source,
~~~
 ν = 4 Y(z)+2 + #(positive neighbors in S) − #(negative neighbors in S).
~~~
Every positive of each source is in S; therefore ν is precisely the number of its negative neighbors outside S, identical for the two sources. It has to belong to [0,14−deg_S(z)].

In a two-positive-edge 125, writing d for the internal degree at a negative point, its positive degree is 2+d. The 46 positive-to-negative edges give Σd=10 and five negative edges. Positive-pair codegrees sum to 40. The negatives use Σbinom(2+d,2)=38+Σbinom(d,2); the other possible witnesses are zeros (none positive). Hence d≤2, every zero sees at most two positives, and for either source there are exactly two exceptional centers inclusive:
~~~
 #(zeros seeing two positives) + #(negatives seeing four positives) = 2.
~~~
An exterior negative edge (both ends off S) is common to both sources. In the first, its named negatives n form an independent set. Thus the number of such edges is 5−Σ_(s∈n)ν(s), and their doubled count is the sum of ν over all unnamed negatives.

**Finite physical necessity and exact audit.** Enumerate every possible exterior station by its category and its full mask on S: try all subsets of the required size in X and every pair of equally sized subsets of the two 016 shores, each size at most two. Reject any mask overusing physical codegree, inconsistent with ν or the signed center conditions, or forming a triangle +,−,− with two adjacent named neighbors in either source. Supply one nonnegative integer multiplicity for each remaining exterior column. In addition to exact populations, the following is the full system (240 nonnegative rows):
* 190 named-pair residual common-neighbor counts 2−A_uv−(A²)_uv, where A is the named adjacency;
* 20 remaining total degree demands and 20 remaining negative degree demands ν(u), one per named point for each;
* the four unnamed categories; the double-counted exterior negative-edge margin; the two residual exceptional-center counts; and the three residual exterior-height counts after removing X.

Immediate contradictions include a negative margin, impossible degree, invalid compulsory signed center, or an uncovered positive row. A single column exceeding a nonnegative margin on any row has zero multiplicity (integrality), so is first dropped. Otherwise each surviving orbit has an explicit signed integer combination nonnegative on all its admissible columns and strictly negative on the required margins. Thus no possible integer assignment is lost. No floating-point score is part of the verification. The finite totals are 141,840 boards, 11,890 relabeling orbits and 1,316 strict-price tails. Arbitrary graph automorphisms are not assumed.

**Consequences for the whole-graph stock.** The genuine 228 receipts (c=3) can now be removed from the zero-cap repeat bank, exactly as the Fano result removed genuine 230 receipts. With the same conventions,
~~~
 M ≤ 57 G222 + Σ_(genuine W of type 226) floor(18−6e₊(W)).
~~~
In fact genuine 226 positives are independent, but the formula does not need that. If one fixes X and has three different zero-cap sources, encode each in the same eight binary positions, two per corner. Distinct sources with c=0 or c=2 have distance 8−c≥6. (Equal bit strings cannot represent distinct sources, since c≤4 for any distinct pair.) Three pair distances would sum to at least 18, but in each of eight binary coordinates the three pair distances contribute either zero or two. Contradiction. Hence every X has at most two zero-cap sources, and M counts the repeated zero-cap keys exactly once each.

Run `python3 -IB verify.py` from this directory. This regenerates all labelled candidate orbits, compiles a fresh C++17 standard-library verifier in a temporary directory, checks the full orbit ledger and integer column prices, and independently checks the binary triple bound. No third-party library or solver is needed.
