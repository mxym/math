# Co-positive actual 337 fields: short exchanges forced by the four- and five-anchor residual circles

Zhang, Yongxian

**Theorem.** Assume native rank 38 and no genuine unit 026, not necessarily absence of 018 or 121. Fix a physical nonadjacent pair P and any m different actual 337 fields whose positive pair is P. For two such fields r is the number of exchanged negatives. Put
$$
 Q_m=\sum_{i<j,\,r_{ij}<19}\lceil (19-r_{ij})/7\rceil .
$$
Then $Q_m\ge m-18, 2Q_m\ge 3m-55, Q_m\ge 2m-38$. In particular the old all-size $2m-39$ bound gains one at every positive pair. This is a statement about **weighted short exchanges**, not a number of axes or a maximum group size.

Sum on all 4,158 possible positive pairs. Each unordered same-positive pair of distinct fields is in precisely one group, and each of the B actual 337s has exactly one positive pair. Thus the total short weight Q satisfies
$$
 Q\ge\max(0,B-74,844,\lceil(3B-228,690)/2\rceil,2B-158,004).
$$
Here r ranges from 7 to 25; weights are one or two, so the number of **distinct actual short pairs** is at least $\lceil Q/2\rceil$. No separate charge is claimed on their underlying difference axes.

| Regime with a proved lower bound on B | Q at least | Distinct actual short pairs at least |
|---|---:|---:|
| Entire no-018/no-true-026 fourth entry, B≥75,649 | 805 | 403 |
| Same entry, also no true 121, B≥89,493 | 20,982 | 10,491 |
| Exactly {016,020,121,125,127,226,337}, B≥96,443 | **34,882** | **17,441** |
| That seven-marker face, native S=C123−99=1, B≥97,054 | 36,104 | 18,052 |

The B bounds are from the [whole fourth entry](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637) and the [seven-marker integer end bounds](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29). No full entry is excluded. Same-positive pairs need not coincide with same-slot, cross-root or mixed anchored receipts and cannot simply be added to those counts.

## Native reduction and the physical coordinate bound

For distinct fields set $w_{ij}=(r_{ij}-19)\bmod 7$ in $\{0,\ldots,6\}$, and $w_{ii}=2$. As in the [native Gram reduction](../2026-12-21-rank38-no-nineteen-long-exchanges.md), $w_{ij}=-\langle v_i,v_j\rangle$ modulo 7: the six-dimensional space is nondegenerate of square determinant, each actual residue has norm 5, and repeats are allowed. The [actual radius cap 25](https://github.com/mxym/math/commit/751547e7ea217672432a4fe361229d87ee9a7bf4) gives
$$
 W:=\sum_{i<j}w_{ij}=\sum_{i<j}(r_{ij}-19)+7Q_m .
$$
Bound the first term above by L(m) using the [four physical blocks](../2026-12-21-opposite-square-337-overlap-matching.md), as in the preceding [weighted short-exchange ledger](https://github.com/mxym/math/commit/ce8581588126f0c15b0810eba84b8e28a101988e). Every field is negative on the two common neighbors of P; on the other four exterior blocks (sizes 4,20,20,51) its populations are e,16−e,8−e,9+e. For total t of the first counts this gives
$$
 L(m)=14\binom m2-\min_{0\le t\le4m}
 [T_4(t)+T_{20}(16m-t)+T_{20}(8m-t)+T_{51}(9m+t)],
$$
where $T_k(n)=k\binom q2+tq$ for $n=kq+t, 0\le t<k$. This minimizes the sum of column pair-overlaps with fixed column totals; it does not assume any pair of opposite-diagonal fields exists.

## Maximal orthogonal anchors

Let k be the maximum size of a mutually orthogonal subfamily. Every s-member subfamily has total weight at least $T_k(s)$ by Turán, since positive weights are integers. For k≤3 this suffices. For k=4,5,6 complete the chosen anchors to an orthogonal basis of norm 5. This is possible by nonsingularity, the ambient square determinant, and finite-field diagonalization: the complement is isometric to diag(5,…,5) of the remaining dimension. In the only binary case its determinant is square and it is anisotropic; in coordinates rescaled by 5 its ordinary square sum is nonsplit (−1 is nonsquare).

For every outsider record $a_i=-\langle v,e_i\rangle$ in residues 0,…,6 for all six basis sites. The sum of all six squares is 4 modulo 7, and the weight of two outsiders is the representative of $4\sum a_i a'_i$. The ordinary sum of the first k entries is the weight spent on the chosen anchors. It is nonzero by maximality.

* An exact same-oriented anchor duplicate has a single 2 and all other entries zero. Let $d_1\le\ldots\le d_k$ be duplicate counts, sorted using simultaneous relabeling of the anchors.
* At k=4 a private outsider P has anchor sum one: a single 1 on one anchor and residual $x\in\mathbb F_7^2$ of square norm 3. There are eight such residuals. The four projective directions split into two orthogonal pairs. For private endpoints in the same projective direction the weight is ≥2; in orthogonal directions it is ≥0; between the two pairs of directions it is ≥1. Indeed their product formula is $4(x\cdot y+\delta)$, where δ=1 precisely for identical private anchor labels. If δ=1, product zero is impossible: the two outsiders together with the three other anchors would be a five-clique. The checker tests the full eight-by-eight table. If the four counts are grouped into orthogonal pairs (a,b) and (c,d), the excess above one per pair is at least $\sum_{(i,j)}((i-j)^2-i-j)/2$. Therefore p private endpoints spend at least $\binom p2-\lfloor p/2\rfloor$ among themselves, even with repeated residues.
* At k=4 or 5 a nonduplicate paying exactly two, of type C, has two distinct 1s on anchors and residual of norm 2. The other partition, one 2, has isotropic residual so is exactly a duplicate. At k=4, between a P and a C the product never vanishes. Residual norms are 3 and 2; a residual dot 0 or −1 would make their two-by-two determinant 6 or 5 modulo 7, both nonsquares, impossible in the square-determinant plane. Each such pair pays ≥1.
* At k=5 there is no P (a norm-3 residual in a line with square coefficient is impossible). Each C has residual +3 or −3. Two Cs with different two-anchor supports have weight ≥1: the product before multiplication by 4 is 0 or 1 plus ±2. With identical support, weights are 2 within a sign, 0 across opposite signs. A group of n copies of this support spends at least $2T_2(n)=\binom n2-\lfloor n/2\rfloor$. Summing over supports shows total C–C weight ≥$\binom c2-\lfloor c/2\rfloor$.
* All remaining outsiders H at k=4,5 pay at least three at the anchors. At k=6 there are only duplicates and H; every H pays at least four. If it pays exactly four, its digits must be four 1s; otherwise it pays at least five. Hence its combined cost to anchors and their duplicates is at least $\min(4+\sum_{i=1}^4 d_i,5+5d_1)$.

## Combining without double counting

For each m,k enumerate all sorted duplicate inventories and counts of P,C,H totaling m−k (P allowed only for k=4; C for k=4,5). The lower costs above and the following elementary edges are disjoint: two duplicates of the same anchor pay 2, other duplicate pairs zero; a P pays at least $d_1$ on duplicates; a C pays at least $d_1+d_2$; an H for k=4,5 at least $3d_1$. At k=6, after reserving four for H at the anchors, assign the previous **combined** excess to its H–duplicate edge class. This excess need not be entirely edge weight by itself, but is legitimate together with that four. Whenever an induced-subfamily Turán bound counts H–duplicate edges anew, this assigned excess is discarded there, so there is no duplicate expenditure.

For any subset of these four classes one may replace the **entire** lower cost of its internal pairs by $T_k$ at its total size. Edges outside that induced subset keep their lower bounds. Take the maximum among these alternatives and the direct sum, then the minimum over the sorted inventories and class counts. All calculations are integer; no optimizer, hidden capped multiplicity, or numerical tolerance is involved.

For m=18,…,32 respectively the resulting lower bounds on Q are
```
0 1 3 4 6 8 10 12 14 17 20 22 24 27 31.
```
For m≤17 all three asserted affine bounds are immediate. For m≥32 average the ≥31 weight over every 32-subset. Every unordered pair appears with probability $32\cdot31/[m(m-1)]$, so $Q_m\ge m(m-1)/32\ge 2m-38$; the last inequality has negative quadratic discriminant. The other two lines are weaker there. This completes the unbounded group-size proof.

Replay: `python -I verify.py` (Python 3 standard library). The checker prints all four anchor strata before selecting the weakest one.
