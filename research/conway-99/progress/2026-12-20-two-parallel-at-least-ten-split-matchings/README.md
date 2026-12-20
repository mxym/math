# Two parallel six-grid roots require at least ten split prism matchings

Research progress, 2026-12-20. Zhang, Yongxian.

Take the established exterior groups X and Y of five six-point prisms each, and the remaining thirty-point third group Z. There are 25 physical matchings between pairs of X/Y prisms. Say a matching *splits* if it does not send all three vertical hue-pairs to three vertical hue-pairs. **At least ten of the 25 matchings split.** This is a restriction on the remaining parallel two-root case, not its exclusion.

We use the previous parity-rank lower bound four, the square singular-value bound and the three spectral gaps from the [parallel-rank-three](../2026-12-20-two-parallel-no-rank-three/README.md) and [exact-spectrum](../2026-12-20-two-parallel-exact-spectrum.md) notes; the [cases through six split blocks are excluded separately](../2026-12-20-two-parallel-at-least-seven-split-blocks/README.md). The new computation only concerns seven, eight, or nine split blocks.

## Small support without a rank-four assumption

Let N be the 15-by-15 unsigned count matrix: its (i,j) block counts the matching from the three hue-pairs of X prism i to those of Y prism j. Every block has row and column sums two; totals across a group are 2 on the physical same hue and 4 on different hues. A zero parity block is twice a permutation. In a nonzero parity block the ones form either one alternating four-cycle or one six-cycle on three plus three hue labels. The four-cycle forces a double edge in its omitted row and column; the six-cycle specifies all counts. Consequently a four-bit integer (the top-left two-by-two parity square) determines every nonzero physical count block. Because the five-block row and column totals are even, these four-bit labels form an XOR circulation on the bipartite split support. Every active prism has degree at least two. For e in {7,8,9} there are at most four active prisms in each part, and we may exchange X,Y to order the part sizes.

The replay enumerates all subsets of e pairs up to independent prism relabelings. For each support choose a spanning forest; assign an arbitrary nonzero four-bit value to its chords and derive the tree-edge labels by peeling leaves. Reject zero tree values. Reduce under automorphisms of that support preserving its two parts and simultaneous permutations of the three physical hues. Compute the actual binary rank of the resulting 15-by-15 matrix; discard only ranks already below four. Finally list all choices of the pure twice-permutation blocks meeting both row and column totals (the last row is uniquely determined). Counts below refer to this particular quotient and fill convention, not to graph isomorphism classes.

| split blocks | binary rank | parity assignments | unsigned quota fills | pass singular-value test | pass quadratic intervals |
|---|---:|---:|---:|---:|---:|
| 7 | 4 | 5 | 164 | 32 | 0 |
| 8 | 4 | 56 | 1036 | 88 | 4 |
| 8 | 6 | 3 | 156 | 20 | 0 |
| 9 | 4 | 259 | 570 | 16 | 0 |
| 9 | 5 | 12 | 10 | 0 | 0 |
| 9 | 6 | 10 | 42 | 7 | 0 |

The rank-six line matters: it comes from an eight-cycle support, and is not covered by a rank-four-only search. With nine split blocks there are also six support shapes; all ranks 4,5,6 have been tested, and no higher rank occurs. The script prints the shapes and asserts the full rank-wise census for each of 7,8,9, so no unlisted rank can pass silently. Transposing an entire support if its larger part was on the left preserves all tests.

## Spectral tests are exact integer inequalities

On ten hue contrasts per group, write U for the integer basis obtained from (e_1-e_3,e_2-e_3) in each prism. The real adjacency on X/Y has upper bound 3 on these nonconstant vectors; its compression to this subspace is off-diagonal with N/2. Thus 36 UᵀU − (NᵀU)ᵀ(NᵀU) is positive semidefinite. Next let R be the eight-dimensional differences in both the prism index and hue index, G=RᵀR. For every stripe for which any prism splits two hues, enumerate the possible odd differences d: each split gives +(e_a−e_b) or its negative in that prism, and all three total hue sums must vanish; a simultaneous sign is immaterial. Each candidate dyad is (Rᵀd)(Rᵀd)ᵀ. Write A and B for the sums of one selected dyad per stripe on each side. For the intervals (l,h,s)=(1,3,+1),(-2,-1,+1),(-4,3,-1), the compressed quadratic-form test from the rank-three note reads
```
s [ (NᵀR)ᵀ(NᵀR) + A + 4lhG      −(l+h) 2RᵀNR
    −(l+h) 2RᵀNᵀR                (NR)ᵀ(NR) + B + 4lhG ]  >= 0 .
```
For positive s overestimate A/B by summing all legal dyads for each stripe; for negative s retain only forced single-dyad stripes before negating. Failure of the resulting upper matrix excludes all physical signings. All inertia decisions in the checker use exact fraction-free symmetric congruences over Python integers; NumPy is used solely for small integral matrices, not eigenvalue approximations.

## Empty cap cells eliminate the four remaining arrays

A vertex z of Z has one projection in each of the ten X/Y prisms. Its two five-letter physical hue words u,v each contain its own hue once and each other hue twice. For a fixed pair of prisms i,j and hues a,b, exactly 4−N_ij(a,b) vertices z have (u_i,v_j)=(a,b). To see this sum the target common-neighbor counts over the four X/Y physical site pairs of the two specified stripes: total 8−N. There is no common H neighbor; the intrinsic X prism contributes two two-step paths and the intrinsic Y prism two, since each site of a prism has exactly one neighbor at every hue and the crossing is a matching. All remaining common neighbors are in Z. Thus **every** one of the 225 color cells must occur (its target is always at least two).

The five X and five Y neighbors of z must pair via five physical X–Y edges. Its unique H neighbor and same-hue Z mate pair with each other, and its two other Z neighbors pair in their transversal triangle. An alternative proof is that an X–Y matched edge has no cap in H, X or Y, so its unique cap lies in Z; an X or Y site has five cross edges capped by five distinct Z neighbors. Consequently each z has a perfect matching σ of its five X to five Y prism labels. It uses only cells with N_ij(u_i,v_j)>0. If N_ij(a,b)=2, the two actual edges in the cell need two distinct Z caps, and only 4−2=2 sites can co-occur in this cell, so both must select this edge in their σ. All such doubled cells visible to a word pair are therefore mandatory.

Enumerate the 30 words in each group for each choice of minority hue, and the 120 candidate σ. For each of the four remaining arrays just 18 word-pair/σ possibilities remain. Each array misses at least one positive-demand physical color cell altogether, an integer contradiction without a linear solver. Run `python3 replay.py` with NumPy for each explicit absent cell. No condition on the number or labels of the third root's cubic components is imposed.