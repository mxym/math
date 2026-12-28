# Ordinary 016 lines cannot have absolute product three

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2), two different genuine unoriented 016 lines have absolute ordinary inner product in {0, 1, 2, 4}. In particular the pair coefficient b₃ is zero throughout rank 38, even when genuine 026s occur.

The [higher-product bounds](../2026-12-26-230-roots-global/) leave the case of absolute product three to check here. Orient f and g to product +3. Their supports meet in three agreements and f−g is a genuine signed-unit 026 by the [unit theorem](../2026-12-27-allrank-016-angle-three-unit/). By the [one-edge exclusion and earlier cases](../2026-12-28-all-rank-016-angle3-no-one-edge-026/), each shore of f−g has exactly two induced edges. This is the last value of e. We exclude it by the complete local calculation below. No graph symmetry, absent class or finite rank is assumed.

## Joining the two signed 8+8 subgraphs

Use the [three-contact classification](../2026-12-25-all-rank-016-angle3-double-root/) and the [one-edge procedure](../2026-12-28-all-rank-016-angle3-no-one-edge-026/) with e = 2. After reversing both signs if needed, label the common positives 0,1 and the common negative 2. There are d = 1 or 2 edges on these vertices, always including 02. The checker enumerates the 22 marked triple types on the specified 016 incidence graph. Two triples must have equal d and their positive-pair codegrees must sum to at most 2 + [d = 2]. Exchange the two subgraphs and, for d = 2, include both possible identifications of the positives. This gives exactly the following counts.

| d | Gluings | 29-site graphs before outer tests | Remaining graphs |
|---:|---:|---:|---:|
| 1 | 21 | 71,092 | 8,499 |
| 2 | 12 | 3,390,500 | 1,927,699 |
| Total | 33 | 3,461,592 | 1,936,198 |

For each of the 13 private vertices of one subgraph its height on the other is the number of neighbors of either sign there, equal for the two signs and at most two. In the sum of heights count neighbors of the opposite original sign. The shared sites contribute 12−2d and the two private cross counts are the two internal edge counts of f−g. Thus each required sum is 12−2d+4. The [outer checks](../2026-12-25-all-rank-016-angle3-no-edgeless-026/) use the degree and common-neighbor requirements on 70 further vertices and the height identities, including the 1,820 ways to assign the height-two masks on either subgraph. The first three columns after the key in [groups.txt](groups.txt) record the two graph counts and the SHA-256 of the surviving list in generation order.

## A full neighborhood and its extensions

For a current induced graph with adjacency matrix B write

    G(i,i) = 14 − deg(i),
    G(i,j) = 2 − B(i,j) − |N(i) ∩ N(j)|    for i ≠ j.

Each new vertex uses one unit in every entry indexed by two of its contacts, including the diagonal. As in the one-edge calculation choose a root among {0,2} for d = 1 or {0,1} for d = 2. Either root has seven known neighbors. Fill its row by enumerating all seven further masks and every remaining matching in the neighborhood. A two-site mask on a nonedge has two slots. It is allowed to use both. A larger mask cannot occur twice by the codegree bound.

In the completed neighborhood each pair of nonmatched neighbors labels its unique common neighbor other than the root. There are 84 such labels. Removing those already realized leaves exactly 63 groups, one per missing vertex. Enumerate all masks for each, imposing both 016 restrictions, the available height-two assignments and common-neighbor bounds. For every entry of G the number of groups forced to use it and the number able to use it bound the required total on either side. When a bound is attained retain only choices realizing that bound.

For a candidate with mask w, the sum at an old vertex i of the common-neighbor count and the adjacency indicator is

    [i in w] + |N(i) ∩ w|.

The two bit sets seen and twice indicate thresholds one and two for this sum. An attempt to reach three is forbidden. In the initial mask construction the old part z initializes seen with z itself and adds neighborhoods one at a time. A later contact j adds the set N(j) ∪ {j}. For two candidates z,w the common contacts consume two units of every quota on their intersection. Joining the candidates is possible only if they have at most one common contact and the new edge would not increase a count already at two. The analogous threshold updates for the newly installed vertex use the intersection size plus the new adjacency indicator.

## Exact spectral test

On every induced set the matrix K = 27I + J − 9B is positive semidefinite, as the full graph gives 63 times the orthogonal projector onto the negative-four eigenspace. The preliminary test accepts a rejection only with an integer negative quadratic form. The [existing inverse test](../2026-12-28-rank38-pure-red-two-edge-complete/METHOD-single.md) verifies an inverse num/D on a nonsingular principal block of the completed 36-site matrix, with zero padding elsewhere. For a vertex z outside this set let v_z have entries 1−9[z adjacent]. Its scaled residual squared length and a residual cross term for adjacency e′ are

    R_z = 28D − v_zᵀ num v_z,
    C_zw = D(1−9e′) − v_zᵀ num v_w.

The recursive test in [jump.hpp](jump.hpp) keeps the previous residual cross terms. For a selected vertex z with R_z positive, the next denominator is R_z/9. Both diagonal and off-diagonal entries are updated by the scaled Schur complement

    C′_ij = (R_z C_ij − C_iz C_zj) / (9D).

If R_z = 0, every C_iz must vanish and the other entries and scale are unchanged. The two candidate edge values are both tested, with a negative two-by-two determinant excluding the choice. These are necessary tests even when the residual form is singular. In particular no conclusion is drawn from a floating-point estimate of its rank.

The initial denominator is bounded by 2^56. Subsequent scales satisfy 9D ≤ 2^61. Stored cross terms and diagonals are bounded in absolute value by 2^61, so their products and signed differences fit signed 128-bit integers. The inverse construction bounds the original numerator entries by 10^14. A floating estimate of an integer quotient must pass exact multiplication, otherwise integer division and the same check are used. A failed size or divisibility condition restarts this neighborhood with the earlier checked inverse or negative-witness recursion. It does not reject a graph.

## Completeness and replay

A search takes a smallest remaining group, trying every mask there. The limit is ten further vertices, eight in the fallback. The program first tries the root with fewer completions. If a limit is reached it can try the other root or increase its search allowance from 3,000 to 200,000 trials. Only a fully exhausted root closes the graph. Failure to exhaust either produces OPEN and a nonzero exit.

Run `python3 -IB verify.py -j 4` here using Python 3.10+ and a C++17 compiler with signed 128-bit arithmetic. All earlier source inputs are pinned. The optional `--only KEY` is a partial check. The [full run](replay.txt) used the same executables with each surviving list partitioned into batches of at most 1,500 complete graph records. The input and executable digests were checked for every batch, then the concatenated inputs were checked against the full group digests. Each graph is processed independently.

After the key the replay columns give initial graphs, surviving graphs, root neighborhoods visited, further trials counted, fallbacks and incomplete root attempts. Counts for search effort may vary with compiler and architecture. The six totals are recorded on the last line. All 33 groups closed.
