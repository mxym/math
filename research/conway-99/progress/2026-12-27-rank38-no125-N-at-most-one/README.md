# All N ≥ 2 cases are excluded on both rank-38 fourth-entry supports without 125

Zhang, Yongxian

Assume rank 38 with no genuine 018, 026 or 125. There are two possible supports under these assumptions; the result applies to both. Let N count the **native** signed-unit 123 fields, E the total number of their positive edges, and U the number of **all** naturally oriented genuine 123 fields. Then **N ≤ 1**. The complete N=2 and N=3 rows are excluded, not just their Fano-free cases. N=0 and N=1 remain open; this is not exclusion of either entire support or the entire rank.

The [previous global E=0 analysis](https://github.com/mxym/math/commit/ddd1b3799e284b2c42b600818b6a2770543cf668) supplies N≤3, E=0, L≤8−2N and, for N>0, D≤390. Here L,D are the physical unoriented Fano and 016 counts. Use the [clean-edge eight-tax theorem](https://github.com/mxym/math/commit/f4effc84709f5fd491428f7763291b58f8d7b0a5)
```
  32D ≤ 11088 + floor(Zpair/8) + floor(5O2/2).
```
Zpair counts distinct unordered physical 016 pairs in the same projective residue bucket, **not** the similarly named phase coordinate for 333. The previously proved [physical contrast bounds](../2026-12-26-rank38-finite-ordinary-seven/) give contrast dimension ≤15 for N=2 and ≤14 for N=3, hence Zpair≤120 or 105 respectively by the sum of binomial bucket sizes.

By the [ordinary 123 invoice](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80), O2≤U+E_ord, where E_ord sums the internal positive edges over all ordinary genuine 123s. Each such field has at most one positive edge. E=0 on the N native fields alone, whence E_ord≤U−N; it is incorrect to set E_ord to zero throughout. It follows that the score
```
  S_n = 2(11088+floor(z_n/8)) + 10U−5N−64D,     z_2=120, z_3=105,
```
must be nonnegative for the respective n=N. No minimum Fano demand, station histogram estimate, sampling or independence of these stocks is being assumed.

Yet the original unshortened 221-coordinate cone gives the two strict bounds below, uniformly in L,D and every other unfixed coordinate:
```
 N    positive rows  signed equalities   upper bound on S_n
 2    41             52                  −421241/11334
 3    36             35                  −19750739/22668
```
The signed rows include E=0 and N=n; the only two new domain inequalities are 8−2N−L and 390−D. We also explicitly reconstruct the already-published physical row w_min=w+112E≥0 from the [physical 022 stock affine prices](../2026-12-27-rank38-physical-022-stock/), because the original inputs() loader does not add it until its own stock() function. All other coefficients are on the original physical rows, with estimator- or endpoint-specific assumptions explicitly excluded in the checker. In fact the N=2 certificate alone already proves the simultaneous result: its positive multiplier 18817585/22668 on the row N−2 can instead retain that quantity as a nonnegative term for N≥2, while the eight-tax score has only a smaller constant for N=3. The second certificate independently checks the stronger N=3 residual. The contradictions are strict rational identities, not numerical solver status.

**Independent replay.** Use the original inputs from the [physical 022 stock](../2026-12-27-rank38-physical-022-stock/). In a complete checkout, load that directory's verify.py as module `p`, then call this directory's `check(*p.inputs(progress_directory))`. No LP solver, reconstructed short phase chart or floating-point computation is used.