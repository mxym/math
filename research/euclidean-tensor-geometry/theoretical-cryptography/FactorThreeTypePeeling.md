# Three-type elimination for uniform static Clifford records

This is a positive conditional-state simulation, not just a uniformity test. In the [local-axis chart](FactorThresholdStarRecord.md), write the unsigned isotropic group as
\[
                         G=\{(a,Ha):E a=0\},\qquad H=H^T,\quad\operatorname{rank}E=k .
\]
Types are the distinct pairs \((E[:,i],H_{ii})\), assigning a type to each of the \(m\) sites. In particular the syndrome columns can be linearly dependent or zero. Suppose there are at most **three types**. No star layout, strict nesting, or prescribed ordering is assumed.

**Result.** Exact uniformity forces a complete greedy elimination: repeatedly choose a site whose off-diagonal adjacency in \(H\) is constant separately into each of the remaining types, and delete it. Any choices of such sites finish. This gives a deterministic polynomial-time method to test exact uniformity and to compute the full normalized conditional state for every specified record of a uniform instance. In contrast the same elimination need not even start with four types, including under independent nonzero type syndromes.

An immediate extension permits any number \(t\) of types when the graph on the types connecting pairs with nonconstant cross block has components of size at most three. The state calculation takes \(2^{k+t}\operatorname{poly}(m)\) bit time in a fixed algebraic alphabet. In particular this extension permits \(t=O(\log m)\).

## 1. The short obstruction to a greedy step

We call a nonempty selected set \(S\) **bad** when its incidence vector \(a\) has \(Ea=0\) and \(Ha\) vanishes on \(S\). Exact uniformity is precisely the absence of a bad set by the axis-product calculation in the [preceding two notes](FactorGuardedAxisRecognition.md). Bad sets are hereditary in the appropriate direction: a bad set in a restricted principal matrix and its restricted columns is a bad set in the original matrix, extending its incidence vector by zeros.

Every choice of even cardinality in each type has \(Ea=0\), regardless of dependencies among the type columns. In a uniform instance any two distinct sites of the same type, with common diagonal \(d\), must have off-diagonal entry \(1+d\); otherwise that pair would be bad. Thus on every even selected subset of that type the contribution to each selected row from its own type is one. If a cross block between two types contains either checkerboard two-by-two pattern, selecting those two vertices of each type gives cross contribution one to all four, a bad set. It follows that every cross block is a chain matrix: its row neighborhoods are totally ordered by inclusion, and likewise its columns. Indeed incomparable row masks exhibit a checkerboard using a distinguishing column in each direction.

Call a vertex **eligible** if its edges to each of the other remaining types are all present or all absent, including empty classes; its own block is already constant off diagonal. If all sites of one class are absent or only one site remains, at most two other classes can obstruct one another. In a chain block there is always an eligible row or column relative to just that block: either a row is empty, or the intersection of the nonempty nested rows is nonempty and gives a full column. So a three-type graph with no eligible vertex must have at least two vertices in each type.

Now suppose a three-type graph with chain cross blocks has no eligible vertex. For each ordered pair of different types \((P,Q)\), retain in \(Q\) one vertex with minimum neighborhood into \(P\) and one with maximum neighborhood into \(P\). Ties may be resolved arbitrarily. This retains at most four vertices per type. Every original vertex that is mixed into some type \(Q\) is adjacent to one and not the other of the retained extrema for that block, since the column masks into its own type are nested. Consequently every retained vertex is still ineligible in the induced restricted graph. This gives a representative obstruction with between two and four vertices per type. In particular it does **not** assume that choosing adjacent ranks or by diagonal alone would preserve the obstruction.

## 2. The finite three-type certificate

For completeness, the attached certificate exhausts the remaining ten size triples \(2\le a\le b\le c\le4\). Sort the \(A\)-rows of the \(AB\) block by size and use a column ordering on \(B\) that makes each such row a prefix. Use an independent ordering of \(C\) to make the rows of the \(AC\) block prefixes; these row lengths are allowed in **all orders**, since the \(A\) labels were fixed by \(AB\). Finally enumerate all labelled \(BC\) blocks with pairwise nested rows. These normalizations jointly cover every instance by symmetry of the undirected blocks. The type diagonal values can be ignored in this enumeration, since only even-size type selections are tested and their own-block contributions are always one.

For row and column selections \(x,y,z\) in the three types, let \(A_B,A_C,B_C\) be the respective zero-one cross blocks, and use products over \(\mathbb F_2\). The checker searches all even-weight choices with at least one nonempty, requiring
\[
\begin{aligned}
 [(A_B y+A_C z)]\big|_{\operatorname{supp}(x)}&=\boldsymbol1,\\
 [(A_B^T x+B_C z)]\big|_{\operatorname{supp}(y)}&=\boldsymbol1,\\
 [(A_C^T x+B_C^T y)]\big|_{\operatorname{supp}(z)}&=\boldsymbol1 .
\end{aligned}
\]
Such a choice is exactly a bad set with even cardinality in each type. Presentations with any eligible vertex are skipped. The columns below count presentation multiplicities, not isomorphism classes. The last column is needed: not all no-eligibility presentations are caught by exactly two vertices from every type.

| Sizes | No eligible vertex | Bad choice of size \(2+2+2\) | Found only in the full even scan |
|---|---:|---:|---:|
| 2,2,2 | 14 | 14 | 0 |
| 2,2,3 | 124 | 124 | 0 |
| 2,2,4 | 630 | 614 | 16 |
| 2,3,3 | 1,688 | 1,688 | 0 |
| 2,3,4 | 14,194 | 14,050 | 144 |
| 2,4,4 | 167,030 | 165,998 | 1,032 |
| 3,3,3 | 23,008 | 23,008 | 0 |
| 3,3,4 | 258,008 | 257,128 | 880 |
| 3,4,4 | 3,591,650 | 3,586,322 | 5,328 |
| 4,4,4 | 45,202,246 | 45,181,554 | 20,692 |

There are no uncovered presentations. Run \(\texttt{node verify_factor_three_type_peeling.js}\); appending \(\texttt{--bitsets}\) additionally checks the same quantified statement by subtracting whole masks of compatible \(BC\) blocks for each candidate \(x,y,z\), rather than searching witnesses separately for each \(BC\) block. All checks use exact small unsigned integer masks.

Uniformity therefore rules out every no-eligibility obstruction, by the preceding reduction. Taking an induced subgraph preserves uniformity and the block settings, so **every** permissible greedy step continues to the end. The same applies independently to each size-at-most-three mixed component, and every vertex is constant to all classes outside its own mixed component.

## 3. Full recognition and state transfer

If the chart \((H,E)\) has at most three types, the algorithm first checks the necessary within-type and chain conditions. Failure produces a bad pair or bad four-set. If greedy deletion stalls, the preceding extrema argument and finite check give a bad set in at most twelve vertices, which the algorithm can find directly by enumeration. Otherwise an elimination order is now available. In the independent-nonzero-syndrome case this alone, with the within-type rule, implies uniformity: in any nonempty even-by-type selection, the earliest selected vertex has a within-type contribution of one, and all other selected classes are entirely to its future and give zero.

For dependent or zero type columns, one extra finite-state check handles all allowed type parities, not just the even selections. Let \(L\) have one column equal to the syndrome vector of each of the \(t\) types, and loop over total type parities \(\tau\in\mathbb F_2^t\) satisfying \(L\tau=0\). Sweep the greedy order while keeping the parity vector \(p\) of the already selected vertices by type, the crossing parity \(u\) into each unprocessed type, and a nonempty-selection bit. At a vertex of type \(j\) chosen for the set, let \(r\) be its adjacency row to future types. Its entire parity requirement is
\[
                         H_{ii}+u_j+r\cdot(\tau+p+e_j)=0 .
\]
An unchosen vertex adds no requirement. The future type parities are precisely the guessed totals minus the updated prefix. The crossing update is the row \(r\) on a chosen vertex. Finish only with \(p=\tau\) and nonempty support. This finds exactly the bad sets, in \(2^{3t}\operatorname{poly}(m)\) bit time, and can keep a witness backpointer if needed.

On a uniform instance, use the exact normalized coset amplitude formula from [the threshold-star note](FactorThresholdStarRecord.md), equation (3). At each position, the edge from every processed site into any particular future type is constant, so the same crossing parities \(u\) suffice for all quadratic signs. Store only \(k\) output syndrome bits and \(t\) crossing parities for this weighted transfer. Include the given measurement character, individual algebraic input weights, and individual diagonal phases. No probability conditioning factor is lost: the normalization of the recorded code basis is the square root of the known record probability \(2^{-(m-k)}\). This simulates every specified uniform record with \(2^{k+t}\operatorname{poly}(m)\) time in fixed-alphabet exact arithmetic or desired inverse-polynomial trace/observable precision, as described in that note.

## 4. Why four types are not automatic

Use four independent syndrome types on three sites each, with every diagonal one. In order by type and in row-mask notation (column 0 is the low bit), take
\[
 H=(377,290,364,3661,593,3815,3709,3232,1287,632,1512,2280).
\]
The four type masks are \(7,56,448,3584\). This is a symmetric matrix with within-type off-diagonals zero. There is no eligible vertex, and no pair of same-type vertices is a twin on the other vertices. A direct scan of the even-by-type sets verifies uniformity. Thus neither the same greedy elimination nor a preliminary same-type-twin merger proves its unrestricted four-type version. This is not a claim that a four-type state is hard to simulate.

The conditional-vector computation via a narrow ordering is a known kind of stabilizer tensor contraction, see [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) and [Van den Nest et al.](https://arxiv.org/abs/quant-ph/0608060). What is shown here is a width-producing *consequence of exact uniformity* from the three-type chart itself, with the stated finite obstruction proof. No arbitrary-circuit compiler, classification of four-or-more-type mixed components, or solution of \(P=BQP\) follows.
