# The signed 33-point correction is excluded

Author: Zhang, Yongxian

Assume a binary Sidon candidate of size 76, width at most 45, nonzero sum, and ambient polar rank ten. If the radical character has quadratic value one and the true zero-sum side is 34 points of projected rank two, the [prior correction](https://github.com/mxym/math/tree/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction) cannot be the signed 33-point type. The ordinary 32-point type with nonconstant lift phase still remains, so neither projected rank two nor size 76 is ruled out.

The [proof](PROOF.md) reduces the signed case to the unique length-12 distance-six self-dual additive code over GF(4), using [Danielsen–Parker, Table 4](https://arxiv.org/pdf/math/0504522#page=12). The independent check regenerated the shortened code from a cyclic graph, verified all 4,096 codewords' weight distribution, and matched all outputs for 1,080 anchor choices and 275,400 single-root tests. No pair of independent passing roots formed a candidate radical plane. See [reproduction](PROOF.md#6-finite-check) and [independent output](INDEPENDENT-REPLAY.txt).
