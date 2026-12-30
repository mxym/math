# The balanced three-eight-word K6,6 is impossible

Zhang, Yongxian

In a hypothetical rank-38 Conway graph, let twelve original-native Hoffman 22-cocliques have singleton graph K6,6 (edge = intersection one, otherwise eight). Suppose the twelve labels are partitioned into three groups G₀,G₁,G₂ each containing two labels of either bipartition side, and each union of two groups is a binary indicator relation. **This configuration cannot occur**, without any monitored-family restriction. This does not exclude an unmarked K6,6 lacking the stated relations.

Write L_i and R_i for the two pairs of labels in G_i. Each two-group union is a [K4,4 eight-word](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de). Its entire 99-station profile consists of three stations belonging to all four labels of each part, five stations per within-part pair, one per cross pair, and seventeen empty. Multiplicity four is always a whole part.

**All single anchors.** Let k_i count the memberships of a station in G_i. The three k_i have the same parity. No k_i can exceed two: multiplicity four on a pair of groups requires two from each, and pair totals are 0,2,4. Thus either all three k_i are one, or each is zero/two. If two groups are occupied in the latter case, both are whole pairs on the same side. Use symmetry of label names to fix a left anchor C in G₀. Let p count stations belonging to all six left labels; 0≤p≤3. Write masks with bits 4i,4i+1 on the left and 4i+2,4i+3 on the right of G_i, taking C as bit zero. On C the even group-count patterns have the following complete account:
* the two mixed pairs in G₀ containing C each occur once;
* the pure pair L₀ alone occurs 2+p times; L₀∪L₁ alone and L₀∪L₂ alone each occur 3−p times; the union of all three L_i occurs p times.

Indeed, the pure pair L₀ has eight common stations and its overlaps with the other whole pairs are the two three-site high banks. The remaining twelve stations of C each select one symbol from G₁ and one from G₂. Their 4-by-4 integer population has margins (5,5,1,1) in each direction, since across two groups a left-left pair has eight common stations, three of them in the pure high bank, and a mixed pair has one. Every upper-left 2-by-2 cell has entries t satisfying 3≤p+t≤4, by the [physical triple-eight intersection bound](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md) on C and the two selected labels. Enumerate all such integer tables without quotienting any anchor types. There are 24 at p=1 and four at p=2.

Use the actual real station Gram with diagonal 28, mixed entries 9·membership−2, and Hoffman-label Gram H with diagonal 22, same side 4, opposite side −5. The 22 stations on C have Gram 27I+J. For the eleven other labels let u_i=|C∩C_i|, n_ij=|C∩C_i∩C_j| and h_i=H_Ci. Since 9u_i−44=7h_i, the exact Schur complement multiplied by 27 has entries

    27H_ij+h_i h_j−81 n_ij+18(u_i+u_j)−88.

The four p=2 tables fail positive semidefiniteness; all 24 p=1 tables pass. The checker uses fraction-free congruence and treats zero diagonal rows separately.

**All twelve anchors simultaneously.** Transport those 24 labeled anchor tables to each of the twelve labels by an explicit label relabeling. Two selected anchor tables must agree, as multisets of full twelve-bit station masks, on their common sites. Backtrack over all jointly compatible choices, taking the most constrained unchosen anchor first and retaining every consistent continuation. They give 576 distinct complete 99-site populations (the empty mask is fixed by the sum). Quotient by permutations of the three groups, global interchange of left and right, and independent swaps within each of the six pairs. These are equivalences of labeled candidate problems, not automorphisms asserted in the actual graph. There are seven orbits; the replay checks orbit closure.

**Outside the anchor.** Fix C again. For each possible exterior mask b, an actual exterior station has exactly four neighbors in C. Enumerate all multisets of their anchor masks, respecting the available multiplicities and requiring each neighbor mask to avoid b (the cocliques are independent). The unknown column counts are nonnegative integers. The following exact population equalities even forbid nonnegative real counts:
1. Every exterior mask has its prescribed multiplicity.
2. Each site in C has fourteen exterior neighbors. For each label i missing from an anchor mask t, each station of mask t has four neighbors in label i; all these neighbors are exterior to C.
3. Two distinct anchor sites have exactly two common (exterior) neighbors. For different types of sizes m,n this supplies 2mn pairs of incidences. Within a type of size m it supplies m(m−1), with coefficient binom(k,2) for a block using k of that type.

The signed integer certificates have nonnegative value on **every** enumerated column and strictly negative value on the required right side. From the original 28 tables to 576 compatible populations and seven orbit representatives, all seven close: 86,435 block columns, 79 nonzero price terms in total, minimum strict deficit 200. No solver is used in the replay.

Run `python3 -IBu verify.py` in this directory; the only input is the accompanying prices.json. The use of this theorem on the kw 25-label layer is separate.

