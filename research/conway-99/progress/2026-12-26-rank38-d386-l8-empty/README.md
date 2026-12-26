# Rank 38, fourth/no-125: D=386, L=8 is impossible

Zhang, Yongxian. This is one whole Fano inventory in the N=4, D=386 layer of both fourth/no-125 supports (exact eight colors +230, or nine colors +228+230). It does not exclude D=386 for L=9 or 10, or any entire rank. All symbols and the original 221-coordinate affines are as in the [six-layer replay](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3). In particular C here means **the raw unoriented native 028 count** C028/2, not the genuine-unit subcount.

Let U be the total genuine 123 population. At the four native 123 marks (all with independent positive shore), the published integer [six-layer inequalities](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3) require at least four ordinary Fano payments per dark mark, and at least six if the one possible illuminated mark is present. The basic nonnative genuine 123 outputs inject over all marks by [ordinary Fano injection](https://github.com/mxym/math/commit/dc5d5ffc7ad870fc47740a6914092a47ff81185d). In particular U−4≥16 whether or not an illuminated mark exists. No conjecture about whether a given field has a reflected payment is used. E=0 for these four native marks by the earlier two-shell proof.

All costs below are exact equalities on **every one of the original 221 coordinates**; we have not assembled relaxed optima from different feasible charts. The first price gives g=G121 ≥573601/207 = 2771+4/207. The number g is even (edge-centered partner involution), and is at most 2772 by the global physical budget. Thus g=2772. On the entire remaining face the second and third prices give
```
40809/112 ≤ C028/2 ≤ 196725/539.
```
The lower end is 364+41/112. The upper end is 365−10/539. The quantity between these bounds counts unoriented raw vectors and is an integer. Contradiction. Neither a large original-atom enlargement nor the newer dry-payer theorem is required for this proof.

**Replay.** Pass the original no024 source directory (containing source.zip, base.py, replay.tar.gz), the fourth-strong directory (joint.b64), the H0 directory (verify_prices.py and certificates.json), the nine-parent directory (verify.py), and the six-layer directory (verify.py) in this order:
`python3 -I verify.py NO024 FOURTH_STRONG H0 NINE_PARENT SIX_LAYER`.
The six-layer file is pinned to SHA-256 e463e6aa2e7659b1d69ddb8b501c6b78567b55f0c1f19bfa53d169a3b5db50c3, with its own chain of source hashes. Three sparse original certificates are attached. The checker drops no inequality term and accepts only signed equality rows and nonnegative inequality multipliers from the correct face. No solver or external Python module is needed.