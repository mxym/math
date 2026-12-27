# Station swaps at an orthogonal Fano: a new additive isolated-123 inventory

Zhang, Yongxian

**Update:** The [one-positive theorem](../2026-12-27-orthogonal-fano-one-positive/README.md) makes the same-shore H_pair term zero. The cross-shore swap count X remains valid, and the new hard restriction should be imposed alongside it.

Let Y be an ordinary genuine charge-one norm-23 field of a hypothetical Conway graph and F an oriented physical Fano with Y·F=0. Suppose i∈Y⁻∩F⁺ and j∈Y⁺∩F⁻ are not adjacent. Then
```
T = Y − F + d_i − d_j
```
is another genuine 123, T·F=0, T(i)=1 and T(j)=−1. This rank-free operation is reversible by switching to −F and exchanging i,j.

**Proof.** The station fields d_x=3e_x−Ae_x satisfy d_x·w=7w(x)+2q for every charge-q field. Y−F has norm 37 and takes −2,+2 at i,j. The nonadjacent station difference has norm 42; its product with Y−F is −28. Thus T has charge one and norm 37+42−56=23. Also T·F=−14+7(1−(−1))=0. A station field cannot have a +1 coordinate, so T is not a station. The [ordinary short-shell classification](../2026-12-22-123-ordinary-edge-stock/README.md) leaves only the possible nonunit d_z+K with K a signed Fano. That would imply K·F=−7F(z), impossible since distinct physical lines have absolute product 1,2 or 4 and the same physical line gives 14 (in particular, there is no orthogonal pair). Hence T is a signed unit.

**Physical pruning without counting any output.** Nonedges between Y⁻∩F⁺ and Y⁺∩F⁻ form a matching, and likewise with F reversed. Indeed any other Y-negative on F⁺ must neighbor j or acquire T-value −2; any other Y-positive on F⁻ must neighbor i or acquire +2. Outside both shores, every Y-positive neighbor of j must neighbor i, and every Y-negative neighbor of i must neighbor j, since T(k)=Y(k)−A_ik+A_jk there. These restrictions apply to all orthogonal physical Y,F regardless of the positive-edge or nativity status.

**Rank-38 additive stock.** Now Y is original-native. Collect each ordered (Y,F,i,j) as above only when j is isolated in the graph induced on Y⁺. Write X for their total over both F orientations and all Y. In particular all six positives are usable for an independent-positive Y; if it has one positive edge the other four are usable. All X outputs are distinct nonnative isolated vertices of the ordinary 123 Fano-translation graph. They are disjoint from every pool in the [native, Hoffman and reflection ledger](https://github.com/mxym/math/commit/ab544046e4583b277363c76e37fa91eade13a372) and the [orthogonal same-shore positives ledger](https://github.com/mxym/math/commit/c308774847e1039fa932f3844de36e67b0cb842c), under those ledgers' respective hypotheses. In the common case (the two rank-38 no-125 fourth-entry supports, with at least two Fanos), write H_pair for the latter count. Then
```
U ≥ N + P + A₂ + 2B + C + C_H + H_pair + X.
```
All of H_pair and X are isolated, so they can be *deleted as vertices of degree zero* prior to pricing the remaining translation graph. No positive lower bound on X independent of the actual geometry is asserted.

**Injection and disjointness.** In the original mod-seven phase, T≡−F since stations and Y are native. No physical Fano is native; the nonzero phase determines the oriented F, because a distinct line pairs nontrivially with F modulo seven, F²=14, and F and −F differ in phase. The only possible paying direction is F: on every other K the product with T is −F·K mod 7, nonzero. But T·F=0. This proves isolation and excludes the native vertices and their paid leaves. For fixed T put V=T+F. It equals Y+d_i−d_j, whose unique +2 site is i: any other site increasing to +2 would have to be a Y-positive neighbor of j, and no such site exists. Thus i is recovered. If the same V came from two different j's with i fixed, the two signed-unit source fields would differ by d_j−d_j′, of absolute value at least three at j. This is impossible. Thus j and Y are recovered as well.

For clarity, check each other possible prior pool:
* Hoffman primary A₂, both B endpoints, and reflected Hoffman receipts C_H have phases ±K/2; none equals −F. A different line K is distinguished by pairing with F, while K=±F would require 2=±1 modulo seven in the nonzero cyclic phase.
* Same-shore positive pairs in the same phase would give V=d_x+d_y−Y₀ with nonadjacent x,y in Y₀⁺, hence V has +2 at *both* x,y. Our V has just one.
* A counted reflected translated leaf C in the same phase has V=d_x+d_y−Y₀ for adjacent x,y, where Y₀(x)=0,Y₀(y)=1 by the physical reflection rule. Then V(x)=2, so x=i. If our swap gave this V, we would have Y+Y₀=d_y+d_j. If y=j the y-coordinate is 6, impossible. Otherwise the y,j coordinates force y,j adjacent and both Y-positive (since each 3−A_yj≤2 with equality), contrary to isolation of j in Y⁺.

The half-phase argument also separates the Hoffman pools from H_pair, and the same-shore ledger separated H_pair from C. The additive inequality is thus a union of actual mutually disjoint objects, not an assumption that unrelated lower bounds can be added. Run `python3 verify.py` for the finite station/local checks.