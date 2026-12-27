# One cheap true marked field for every surplus neutral source beyond two

Zhang, Yongxian

At Seidel rank 38, in the branch excluding 018 and true signed-unit 026, the [neutral-only floor](https://github.com/mxym/math/commit/a3371aff68e9a24cdd0ef1ccd85326dc5f652c6e) gives at least 2,819 surplus source records beyond the first two at occupied physical slots. We now inject that **whole surplus**, with no restriction to low input sizes or high charge-four norms, into a disjoint union of actual cheap rooted fields:
```
2819 ≤ Σ_(n=44,46,…,58) H4(n) + Σ_(r=14,16,…,58) H0(r).
```
H4 counts pairs (V,p) where V has charge +4, V(p)=−1, and its link has four independent negative-one sites, all others zero. H0 counts pairs (h,p) with neutral h(p)=+1 and four independent negative-one sites in its link, all others zero; h can be **nonunit** away from the root. The resulting bound applies to actual physical populations, not each extension separately. Optimize founder choices if desired, but choose once per slot for this inequality.

## Four channels, with no collision even between the three neutral channels

Choose any two distinct sources x,y at a given slot (p,Q), fixed for the whole slot; for every other source z form these actual fields:
```
V = x+y+z+D_Q,     h_x = −x+y+z,   h_y = x−y+z,   h_z = x+y−z.
```
Here D_Q=(3I−A)1_Q. The decoded Q for (V,p) is the four mates of the four negative link sites; for (h,p) it is the four negative neighbors themselves. In each signed channel and in the V-channel distinct z give different outputs. If the two translation channels met, z−z' would be ±2(x−y): this has squared norm at least 56, whereas two distinct physical inputs have squared distance at most 46, by the [pair-sum square ≥50](https://github.com/mxym/math/commit/896dec9c2d4678501ccedda564ccb2cc8e802cb5). With z=z' equality is equally impossible. If the reflection met either translation, z+z'=2x or 2y. Equal z,z' would be the forbidden founder. Distinct ones would have squared separation four times a nonzero input distance, again ≥56. This also proves the four outputs of any one surplus record are distinct in their respective banks. Between different slots at the same p the revealed Q differs, and distinct roots are counted as such. Thus no rooted field can be reused, even if different slots use different founder choices.

With I=x²+y²+z², n=V² and r_j=h_j², the sum identity is
```
n+r_x+r_y+r_z=4I−52,       r_j≡n (mod 4).
```
Indeed the four square norms without D_Q sum to 4I by sign cancellation, and D_Q changes the all-plus square by −52. Also h_j=F−2j if F=x+y+z, so each square agrees modulo four with F². Since I≤72 and all squares are even, at least one of the four actual outputs has squared norm ≤58. More precisely the upper cutoff at I=56,58,…,72 is I−14. Sum the single cheapest output per input. The previous [exact inverse analysis](https://github.com/mxym/math/commit/ed3649ec7083676d4ba22b8adab27f5ca3fce1ac) bounds complete triple populations; the new injection instead selects exactly one surplus ticket per extra source, with unconditional multiplicity one in the combined marked bank.

A weighted form is also valid: give nonnegative weights λ_n to charge-four bins and μ_r to neutral bins. If every eligible cost tuple satisfies λ_n+μ_rx+μ_ry+μ_rz≥1, then 2819≤Σ λ_n H4(n)+Σ μ_r H0(r). Distinct physical fields are still required, so no inverse multiplicity is inserted. At I=72, if none of the four squares is <58, the only possibilities are (n;{r})=(58;58,58,62) or (62;58,58,58). These each have three cost-58 receipts. In particular the coefficient of both 58-bins in the displayed bound can be replaced simultaneously by 1/3: any ticket not hitting a ≤56 bin has three different cost-58 fields.

## Which part can already be priced with the published station atlas?

The finite station atlas contains the original four root-signature rows for neutral even costs 14…42 and charge-four 44…60; all four rows are absent from the published neutral windows 44…60. **Absent rows are not zero.** For the neutral window use the ordered (+1,−1) edge, centered induced (−1,+1,−1) wedge, (+1,−1,0) triangle and (+1,0,0) triangle. There are respectively four, six, four, three occurrences per eligible root. Each mark has a distinguished positive root. The physical inventories before dividing by those four factors are 1386,8316,1386,693 times the respective single-position station frequencies, calibrated with 344W or with 344W−343C for isotropic native overlap. Keep both oriented neutral fields through this convention, not two copies of the same oriented graph-root count. For negative charge-four root use the previously published four rows and their separate multiplicities.

The missing range can be isolated rather than inferred not to exist. Every ticket with I≤60 hits an indexed bin. At I=62 the only reserved tuple is (64;44,44,44). Indeed if n>60 and all three r>42, the smallest total at the two common mod-four residues is 64+3·44=196 or 62+3·46=200. The available total at I=62 is 196. For higher I, the elementary allowable distance tables give at most 6,18,39,72,120 unpriced norm profiles at I=64,66,68,70,72 respectively, disregarding physical realizability; these are cost **tuples**, not numbers of realizable fields or candidate graphs. We do **not** derive an absolute numerical upper below 2,819 by setting unpriced rows to zero.

Reproduce using `node verify.cjs` (integer size/distance profiles) and `python3 -IB marks.py station-atlas.tar.gz` (direct canonical original rows including missing cases; atlas under ../2026-12-21-rank38-five-support-54/).