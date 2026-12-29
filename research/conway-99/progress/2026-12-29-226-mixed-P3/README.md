# Opposite one-cap/two-cap 226s: an unmarked positive path and two joint global bills

Zhang, Yongxian

Let b be a genuine two-cap 226 with positives P={p,q}; let d have positives H={h,z} on the opposite square diagonal and just one negative cap. Name the negative cap in d by p and the zero cap by q (no twofold ordering; h,z are unordered). In each positive wing b selects four negative tips; write A_q for its four in V_q and X for its ten far negatives in T. The field d selects five tips in each H-wing and none in V_p, four isolated negatives I in V_q, and a far five-set Y in T. All four leaves are negative in both fields and all far negatives are isolated in their parent's full negative shore. Use the [square and reservoir theorem](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a). Write a=|A_q∩I|, r=|X∩Y|, k=a+r.

**Universal unmarked path inverse.** Let d_v=(3I−Adj)e_v, D_H=d_h+d_z, and set
~~~
R=d_p−b+d,              U=D_H+b−d .
~~~
Both are signed unit. The corner coordinates in order p,q,h,z are R=(+1,−1,+1,+1) and U=(0,−1,+1,+1). At the two p-side leaves R is −1, at the two q-side leaves 0; U is negative on all four. In V_p, R=−1−b and U=b; in V_q, R=d−b and U=b−d. In both H-wings R=d and U=−1−d. In W, R=d−b and U=b−d. This covers all 99 sites and proves unit status without absence of any raw correction. Directly (or by the 30 integer population checks):
~~~
charge(R)=1,  ||R||²=45−2k;        charge(U)=2,  ||U||²=44−2k.
~~~
The whole positive shore of R consists of p,h,z, A_q minus I, and X minus Y. Among these, h−p−z is an isolated three-vertex path component. No extra positive sees a corner of this path: the tips see only q and the far sites see no corner. The remaining positives form at most two disjoint edges and isolates, being a subset of b's negative free-tip matching and its isolated far negatives. In particular p is **the only positive vertex of positive degree two** in R. Given R one reads p, its pair of positive neighbors H, then their unique common neighbor besides p recovers q. The difference d−b is fixed. Outside the four known common negative leaves, the common negatives consist of exactly a+r sites in V_q and W. For fixed R and square any two possible b's agree on signs outside these at most k interchangeable common-occupancy choices on zero-difference sites. Their half-distance is at most k≤9: equivalently, their two candidate size-k common sets each lose at most k sites. Both b's have the same full positive pair P; the [rank-free minimum eleven](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6) proves they coincide. Then d coincides as well. This is global injectivity from a mixed unordered pair, whose c2/c1 roles are determined, to an actual **unmarked** charge-one field.

The positive shore of U is H together with I minus A_q and Y minus X: it is independent, since the latter sites are far isolated negatives of d and none sees H. A marked pair H in a proposed U identifies the source square by its common neighbors; p is the zero cap in U and q negative. From U−D_H=b−d the same uniqueness proof applies. Thus at each k, the number of mixed pairs M_k is separately bounded by the real charge-one bank just described, or by binom(11−k,2) times the true independent-positive charge-two bank of norm 44−2k. These bounds are alternatives; their stocks are not assumed disjoint from other source constructions.

**Forbidden cheapest payments.** k=9 would force a=4 and r=5. Then U is genuine 226 with positives H and cap signs opposite to d. Its four isolated wing tips are in V_p instead of V_q. In the H-wings it takes the complements of d's five tips. In W its five negatives are exactly X minus Y, disjoint from Y since Y⊂X. No other common negatives occur except the four leaves (see the full table above). Thus d and U at the same complete positive pair would have half-distance 24−4=20, contradicting the [all-palette exclusion](https://github.com/mxym/math/commit/5401ba9e6eb3bb421cf9ab318a872db898827137). Hence k≤8 at every rank. Moreover k=8 and k=7 require a genuine 228 and 230 respectively from U. Thus **k≤6 whenever both genuine 228 and 230 are absent**, including L+226. In that case R costs at least 33, U at least 32. Neither receipt was obtained just by assuming that a raw field is unit.

For each of the r common far negatives, all fourteen neighbors must be common zero; two per wing and six in W. In the four wings their available capacities are 6,2+a,5,5 respectively, and in W there are 36+r common zeros. If F(n,x) is the balanced minimum of Σ binom(x_i,2) for n nonnegative integers of sum x, then
~~~
F(6,2r)+F(2+a,2r)+2F(5,2r)+F(36+r,6r) ≤ 2 binom(r,2).
~~~
Each unordered pair of common isolated negatives pays exactly two common neighbors, and the five receiving regions are disjoint. For k≤6 this implies r≤4, with equality only at a=2, where all twelve common-neighbor slots of the four negatives are spent in the wings.

**Original-221 global price and actual four-field demand, L+226.** Put G=G226, N=number of unoriented genuine 018 axes, n_i the 226 populations by number of negative caps. The single exact whole-domain price
~~~
9723 G + 55344 N ≥ 104910812
~~~
contains no restriction on N and checks 221 original coordinates simultaneously, D=0..12 and J=0..42. For discovery, the endpoint N≤500 gave lower G=11034116/1389 with multiplier 18448/3241 on 500−N. In the published certificate that row is **removed entirely**, its constant absorbed in the bound, and the verifier instead checks the objective G+(18448/3241)N directly without any N upper bound. Its 108 remaining terms satisfy the required signs. The shell support and source ledger are [as in the previous full original-221 price](https://github.com/mxym/math/commit/70f4ec256957183306ced2f16ea7f0c4f167d34b). At N≤500, G≥7944 and n₁≥3786; at N≤550, G≥7660 and n₁≥3502, by the [unconditional no-026 single c2 per positive pair](https://github.com/mxym/math/commit/91f28b859caa87ad0731d37578020d8c64533855) and isolation of all n₀/2 active slots on this palette.

Put B=2079−n₀/2. For each nonactive square let a₁,a₂ be the c1 counts on its two diagonals and b₁,b₂∈{0,1} the c2 counts. Define three actual whole-graph pair counts:
* S=Σ [binom(a₁,2)+binom(a₂,2)], the same-complete-positive c1/c1 pairs including both cap orientations;
* D₂=Σ b₁b₂, the opposite-diagonal c2/c2 pairs with the [two distinct marked independent-positive receipts](https://github.com/mxym/math/commit/f752773c53adbfc1e493ec8cd2316bc4497123d0);
* M=Σ (a₁b₂+a₂b₁), the mixed opposite pairs, each paying a **different R** as proved above.

Writing Δ=G−6237+n₀/2, one has simultaneously S+D₂≥Δ and 2S+M≥2Δ. Indeed remove at most S c1s so at most one c1 remains on each positive diagonal. A square then has at most four fields; to exceed three it must have one c1 and one c2 on **each** diagonal. There must be at least max(0,Δ−S) such distinct fully occupied squares, not just possibly overlapping quartets. Each uses one opposite-c2 pair and two opposite mixed pairs; different squares share no mother. This charges all four-c1, three-c1/one-c2, two-c1/two-c2 configurations correctly: if not of the balanced shape, c1 multiplicity on a single diagonal pays for the deletion. Neither calculation deletes s11 beforehand.

At N≤500/550 the two right-hand thresholds Δ are at least 1707+n₀/2 and 1423+n₀/2 respectively. The surviving mixed bank on L+226 is at k=0..6. Even its very coarse raw original-coordinate upper bound is explicit: each R has exactly one induced positive P3, so sum over costs 33,35,...,45 the full raw (+,+,+) induced-path counts. These seven rows in the original atlas are 8316 times 344 a_i for W indices 2648,2656,2675,2691,2703,2715,2727, with the one subtraction −343 a2676 in the cost-37 row. Raw inventory is only an upper bound; it cannot be set to zero on this palette. No general contradiction or closure of L+226 is claimed.

Reproduce via `python3 -IB geometry.py`, `python3 -IB price221.py` in a repository checkout (or pass the same five immutable input paths used in the linked price). The latter also regenerates the seven (+,+,+) path-atom indices.
