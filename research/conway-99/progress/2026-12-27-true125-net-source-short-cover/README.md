# Actual 125 cap debits and a short-pair-cover demand of 10,220

Zhang, Yongxian

For a genuine 125 field Y let B be its number of different clean signed-square keys: both common neighbors of its positive diagonal are negative and at least one is an isolated negative. At each such key count its negative entries at the four edge caps; rho(Y) is the sum, with multiplicity, over its B keys. Thus ∑_Y rho(Y)=∑_Q rho_Q. This does not count distinct cap stations modulo reuse. Write a for the number of positive edges and h for the number of negative three-vertex paths.

**Pointwise net price.** With h>0 the following are rigorous lower bounds:
```
   (a,h)          (0,1)  (1,1)  (2,1)  (1,2)  (2,2)
   2B−rho(Y)        6      5      5      8      6
```
With h=0, 2B−rho(Y)≥4, with precisely the following *possible* shortfalls. Let T1,T2 count two-key (tight) fields paying precisely one or two negative cap entries, respectively. Their nets are 3 and 2. Let T3 count fields with exactly three keys, each with a negative cap. Their net is 3. All three exceptional populations have a=h=0. Only the case distinctions are exact: this theorem does not assert any of these fields exist.

**Whole-graph consequence, two rank-38 fourth supports without 230.** Let tau_Q be the minimum vertex cover in the short-pair graph (squared distance ≤38) on the sources counted at Q. Let prism count unordered pairs of disjoint triangles joined by a matching of all three vertices. Let M_ah count genuine 125s of type (a,h), and let A be the total number of genuine 125s. Then
```
 2 sum_Q tau_Q + T1 + 2T2 + T3
 >= 4A − 49,896 + 2M01 + M11 + M21 + 4M12 + 2M22 + 6 prism
 >= 10,220 + 2M01 + M11 + M21 + 4M12 + 2M22 + 6 prism.
```
Indeed the [eight-station stock](https://github.com/mxym/math/commit/f46c5d4d994c89fb427fb75778073b048e65a0a6) implies at every rank-38 key, for the maximum mutually far subfamily alpha_Q,
```
      2 alpha_Q ≤ 12 + rho_Q − e_Q .
```
Test sizes 0…8 against the three rows of the proven table; a far nine is impossible. Here e_Q is the actual number of opposite-cap edges. Use n_Q=tau_Q+alpha_Q, ∑e_Q=6 prism, 4,158 keys, ∑n_Q=∑B and A≥15,029. The pointwise net calculation subtracts actual cap entries before taking differences, so the path bonuses here do not double-count the unreduced clean-key supply increment. The distinct-cap kappa_Q/4 in the earlier weighted ledger is **not** replaced. Neither this new demand nor the fifteen three-key templates gives an upper bound or a whole-support exclusion.

**Why the net is local and exactly computable.** Use the [physical negative-component classification](../2026-12-27-125-exact-nonunit-triple/) and [positive-neighbor block identity](https://github.com/mxym/math/commit/f2acf9ff8d61ca7d3a765fd7bec87823b518d7e0). Each nonisolated negative vertex v has a block T_v of its positive neighbors, a triple or four-set according to its negative degree. For a positive pair ij write d_ij for its number of dirty blocks and O for the graph d_ij=1. Multiple dirty witnesses cannot give a clean B key. If d_ij=1 with sole witness v, its potential number w_ij of negative caps is exactly the number of negative neighbors v' of v such that T_v∩T_v' contains i or j. This intersection has size ≤1. If ij really belongs to B, its other negative witness is isolated and contributes no negative cap. When d_ij=0 a B key has two isolated witnesses and zero caps. Thus rho is the sum of the w_ij over the selected B edges, not a sum over all potentially eligible pairs. A path may pay twice on a single key; the h>0 computation permits this.

The program path.cjs independently repeats the exhaustive [rooted path core classification](https://github.com/mxym/math/commit/eb02f02a00dad3230c75f3ff4083ec4c7eb6057d), and now keeps **every** legal matching of the remaining negative triples. At an arbitrary actual core let Z be the positive nonedges with no negative witness. The vertex identity forces
```
 |B|=a+h+|O|/2+|Z|,
 deg_B(i)=d_positive(i)+(q_i+deg_O(i))/2+deg_Z(i),
```
where q_i is the number of negative centers whose four-set contains i. Enumerate all disjoint positive matchings of size a. A positive edge has unique negative cap, so d_ij≤1 there; on its endpoints the missing witness, if any, must be a clean pair. Z is a subset of the d_ij=0 nonedges. For each Z enumerate every simple B graph with exactly the forced degrees, disjoint from Z and the positive matching and with d_ij≤1. This determines the complete 25-point support. A d_ij=0 nonedge outside Z receives one clean witness plus one more if it belongs to B; a d_ij=1 member of B receives one. Remaining d_ij≥1 nonedges receive none. The verifier checks all within-support common-neighbor upper bounds against 2−adjacency.

The search omits only costs already too high to threaten the claimed lower bounds. For a trial b=|B|, its best possible caps are at most the sum of the b largest available weights, after deleting the positive edges. Each weight is ≤2 so 2b minus that sum is nondecreasing. Also every chosen B edge contributes a nonnegative 2−w. The replay cuts at net 7,7,6,9,8 in the five rows respectively. Number of labelled 25-site allocations before/after common-neighbor pruning at these cuts:
```
 1319/1319, 19860/16472, 688/364, 664/552, 72/32.
```
These are necessary finite local models, never confirmed global fields.

**The no-path exceptions.** Here every key has at most one negative cap: at most one gate is dirty and it has negative degree one. Thus B≥4 is automatic for the net bound, in the sense that 2B−rho≥B≥4. At B=2 the previous [two-key classification](https://github.com/mxym/math/commit/f2acf9ff8d61ca7d3a765fd7bec87823b518d7e0) makes both keys double-clean if a>0. If B=3, failure requires all three paid, hence B⊂O. In particular |O|≥3. O is an even-degree graph of even cardinality and B=a+|O|/2+|Z|. Thus a=2 is impossible. With a=1, |O|=4 and Z is empty. O is a four-cycle; B is its three-edge path, whose two internal vertices must be the endpoints of the positive matching edge by the degree identity. But that edge belongs to B, an impossibility. Similarly if a=0 and |O|=4, the two internal vertices would be the endpoints of its one Z-edge, also impossible. Only a=0, |O|=6, Z empty survives.

For this last case ordinary.cjs considers every six different triples on seven positives, discarding repeated positive-pair occupancy above two. The six-odd-pair requirement gives 79,240 labelled sets, 31 S7 orbits. For each test all fifteen perfect matchings of the six triples, their adjacent intersections, and all three-edge B⊂O with 2deg_B=deg_O. Restore the twelve isolated negatives (one per d_ij=0 pair and one per B key) and test each actual within-support common-neighbor budget. Exactly 20 labelled-over-the-fixed-orbit templates give three genuine cap flags. After positive permutations there are fifteen support types. In all fifteen every one of the three negative matching edges has a positive common neighbor; in eleven types all three supply a paid key and in four types two edges do so. These are real structural signatures required of an exceptional field, not fifteen proven fields.

**Injective 341 alternative for the exceptional bank.** For any source with independent positive shore and h=0, a positively capped negative matching edge uv gives a genuine 341 Z=Y+d_u+d_v by the [edge-invoice theorem](https://github.com/mxym/math/commit/6655c7bbadeb223f143032760a7f9695e30b8713). Its only positive edge is uv: the two other positives are precisely the original positives blind to both endpoints and are independent. Thus Z uniquely recovers its two endpoints and Y. For a T1 use its paying edge, for a T2 use both paying edges (different because its two B keys form a matching in the [two-key low-a template list](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785)), and for a T3 use all three positively capped negative edges. This injects at least T1+2T2+3T3 distinct elements into the *genuine, one-positive-edge* 341 inventory; the receipts are not a new additive bank alongside those same exceptional sources. There is not yet a sufficiently small upper bound for this restricted inventory.

Reproduce independently with `node path.cjs` and `node ordinary.cjs` (no packages or solver).