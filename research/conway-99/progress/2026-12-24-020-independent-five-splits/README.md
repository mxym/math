# Five is the unconditional capacity of an independent 020 for 016 decompositions; stronger rank-38 surplus planes

Zhang, Yongxian

The title means an **upper bound of five**; attainment is not asserted. Let d be any genuine neutral unit 020, with two independent shores P,N of size ten. Write X for its actual 10×10 P-to-N incidence. Each row and column has sum four, since the signed field is in the minus-four eigenspace. Write a decomposition as d=f−h with f,h two signed genuine 016 fields (norm squared 16), so their ordinary product is 6. At the six common nonzero sites J they agree in sign, and everywhere else in their original supports they are private. Use [the shared-axis and frame theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-rank38-016-joint-axis-and-frame.md): distinct decompositions of this fixed orientation have disjoint J; different cross-summands cannot share a line or have product larger than 6. Equivalently, the fixed-orientation signed summands of two decompositions are signed-unit compatible on all overlaps. The following finite argument shows **m(d)≤5** on every such independent axis, without a rank hypothesis or absent marking.

### Why any six need a seven-edge kernel

At v∈J its height on d is 4−degree_J(v). Its footprint costs
```
C(J) = sum over v in J of binom(4−deg_J(v),2).
```
The total second moment over all zeros of independent d is 30. The six-site J is bipartite with pair codegrees ≤2, hence spans at most seven edges. If it spans ≤6 then its six heights have sum ≥12, so C(J)≥6. Seven edges force 3+3, the graph K3,3 minus two disjoint edges, and C(J)=4. Call this type J7. Six simultaneous decompositions therefore require **at least three J7**, and every one of the six must cost ≤10. A candidate J of cost ≤10 must have at least five edges (for ≤4 the height sum is ≥16); neither side can then contain fewer than two vertices, since the maximum degree is four. Thus for the other five decompositions one must include every J split 2+4, 3+3 or 4+2, not just balanced cuts.

### A physical X, not an abstract 4-regular graph

Choose one of the required J7 as reference. Give its unique full row and column index zero and its missing pairs indices (1,1),(2,2). Its two original true 016 decks are the fixed signed 8×8 C8 (including the transpose: independent normalization proves they are equivalent). There are 128 assignments of the ordered 3+3 distinguished sites and exactly 16 different normalized matrices, minimizing over private column relabeling and sorting the private rows. Insert any two of these at the shared J7 and impose their actual old edges. The unknown cross-private edges on an independent d join the five f-positive private sites to the five h-positive private sites, and the five f-negative private sites to the five h-negative private sites. At any private point, its required degree to the other private shore is exactly its number k of old adjacent J sites: the other source is zero there and sees equally many of either sign, all its same-d-shore contacts being impossible. In particular k≤2. Enumerate two binary 5×5 tables with those row and column margins, and reject only excessive actual codegrees 2−Aij after gluing. Exactly **57,920** labelled 26-site mothers (twenty X sites and six distinct reference sites) remain. These are covering representatives, not counts of possible graphs. In each resulting X, the real reference J fixes six actual masks of its neighbors among the twenty D sites.

### Necessary cuts on the same twenty vertices

Let A⊂P, B⊂N be a candidate second decomposition's f-private sites; its h-private sites are P minus A and N minus B, with h's signs reversed there. Their total |A|+|B|=10. Replacing (f,h) by (−h,−f) yields the identical unordered decomposition of d=f+(−h), so normalize to 0∈A. The six common sites have 8−|A| positives and 8−|B| negatives. With e edges on J, the private old block must have 32−(24−e)=8+e edges, on each original source. The signed degrees imply a vertex in B has at least two X-neighbors in A (at most two can belong to the other source), whereas a vertex outside B has at most two. Thus for a fixed A every column with more than two contacts must be in B, those below two must be out, and **every** allowed choice among the exactly-two columns is tested. This also shows e is fixed by A and |B|. If two decompositions share s of their ten f-private sites then the ordinary product of these two f's is s: all shared-J sets are disjoint from each other and from X. Their other cross product is 10−s, and both are at most six; hence **4≤s≤6**. Equal cuts cannot represent different true decompositions. No graph cut distance is assumed from an abstract lattice alone.

A candidate J7 cut must have each private 5×5 block extend to one of the true decorated C8s. Under the actual X labels, all such embeddings on both sides are enumerated. For any pair of embeddings using the same labeled J7 pattern, record six masks giving the neighbors of the six new sites on the twenty X vertices. This gives a physical price for each of the 190 D-site pairs: the number (0, 1 or 2) of these six masks containing that pair. Their common supply is precisely
```
b(i,j)=2−A_X(i,j)−|N_X(i)∩N_X(j)|  (i≠j).
```
No two J classes, including the reference J7, may use the same physical residual incidence twice. The verifier represents capacities 0,1,2 by two bit planes and subtracts every candidate's exact pair-use word, rejecting negative entries. The relaxed compatible-J7-only maximum from the marked reference, after imposing this common X supply, is 1,2,3,4,5 on respectively 38,972,16,536,1,770,612,30 of the mothers. Thus no sixth J7 can coexist. We need the stronger conclusion that no six cuts, of *any* eligible types, can coexist.

### The last costs and cross-summand compatibility

To enumerate *all* remaining types, consider every choice of a=4,5,6 private positive rows and b=10−a private negative columns in the 8×8 true old deck. Read the actual induced signed bipartite J on the complementary six sites; discard only C(J)>10. Match the private block to X[A,B] or the oppositely oriented other block X[P minus A,N minus B]^T. Specifically, permute the ordered private columns in all ways, select every injection of private rows with the matching binary signature (including all ties), and put the signed leftover J into canonical order by genuine permutations of its two parts. Retain all attaining permutations, not only one when J has symmetry. The two old embeddings are joined only when their signed J pattern **agrees**. Their six literal D-neighbor masks and exact costs are then known. The preliminary table sizes keyed by ordered private columns and sorted private rows are 2,520, 7,772, 90 for a=4,5,6; transpose equivalence is checked independently, not inferred from equal shape counts.

For each reference board, a depth-first search may skip or use each alternative cut once. When using it, it must be compatible in the 4–6 sense with all previously chosen cuts; try every exact cost and pair-use word obtainable from its matched C8s. All 190 residual inequalities and the *single* common total cost budget 30 are enforced simultaneously, sharing the reference word too. Deleting unknown off-D constraints only weakens the test. Of the 57,920 physical reference boards, 55,508 already cannot contain three compatible J7, and 1,898 more fail the six-cut test with cheaper provisional prices for the non-J7 cuts. The remaining **514** all fail when their full real signed C8 masks are charged. Counts by the four disjoint contiguous replay ranges are:
```
[0,14500)      13814 + 593 +  93
[14500,30000)  14881 + 471 + 148
[30000,44000)  13475 + 393 + 132
[44000,57920)  13338 + 441 + 141
```
Every one of the six hypothetical decompositions was accounted for on the same real X. Thus m≤5. Combined with [the one-edge theorem](https://github.com/mxym/math/commit/832c81438eea234ca07162c6b44d3ec94defa84d), the ordinary physical 020 capacity by one-shore edge count is now **(5,3)**, replacing (7,5). In particular 2T6+5L28≤5N020−2E20, using the separately proved zero cap on paying high-four 020 axes. This statement does not rule out all 020s or exhibit any extremizer.

### Original rank-38 consequences

Put S=8N016+9N018+N026+B in the original four-family ledger. The [three-axis quartets](https://github.com/mxym/math/commit/deed8cb04fa8c23f49a384c5efc201566a9a9234) allow the same u,v nonorthogonal adjustment in the frame rows as before, now maximizing 70m+u binom(m,2)−(u−v) max(0,2(m−4)) over m≤5/3 on ordinary 020s, respectively; the other ordinary axes keep their established bounds. No selected long receipt is needed for this transfer: drop all such nonnegative demands before forming the original 138-coordinate rows. The two exact inequalities are
```
S + (2254317/438635) N018 ≥ 98890447452345152/1231224320075,
S + (10395967/1976393) N018 ≥ 159235991792/1976393.
```
The constants are about 80,318.790 and 80,568.992. Both planes are valid with or without 018, 026, 020 or Fano. Since R−B≥S−55440, **no 018 implies R−B≥25,129 throughout rank 38**, improving 24,761; this is **not** a uniform unconditional bound when 018 are present. The same-slope plane improves its predecessor as an unconditional weighted statement. No upper supply contradiction or complete rank exclusion follows solely from these bounds.

`python3 -I geometry.py` checks all 57,920 mothers; alternate arguments can select the four ranges in the table. `python3 -I frame138.py /path/to/rank38-four-families-raw` independently checks 61 and 56 exact affine prices on the hash-verified atlas/unres data. Both scripts use only Python's standard library and integer or rational arithmetic.

Independent cold replay of all four disjoint ranges reproduced every board and the three bins (55,508 / 1,898 / 514), with zero survivors; the exact 138-coordinate frame and raw prices both passed. All five processes exited 0.
