# Exclusion of the thirteen-heavy ten-Fano Gram configuration

Zhang, Yongxian

At rank 38 without a true 026, ten Fano lines must have exactly **twelve** absolute-four pairs, not thirteen. The [complete ten-line catalogue](https://github.com/mxym/math/commit/e4d5c6681c67476530941cb9ad4f59f7ca11a138) leaves exactly one switched isomorphism class for the only alternative, m=13. Orient its fields to make all mutual products positive, and use the compatible third representative of the [ten coherent fields catalogue](https://github.com/mxym/math/commit/be393202602ec2ec8268704fafc82b8ae22376c3). These are the same switching class: its heavy graph is the unique 13-edge representative up to permutation. No field Y is needed.

For each field F_i write S_i for its 14 supported vertices and W_i for its 15 invisible vertices (the third class consists of 70 singly adjacent vertices). Counts for a light/heavy pair are respectively |Si∩Sj|=2/4, |Wi∩Sj|=2/0, |Si∩Wj|=2/0, |Wi∩Wj|=2/0 by [the physical intersection table](../2026-12-21-fano-endpoint-injections/no026-fano-small.md). A vertex is specified by ten choices of supported, invisible, or singly adjacent. At a supported vertex all the nonzero F_i(x) have the same sign, since each positive-product pair has support intersection equal to its dot product. Define s_i=1_{x∈Si}, z_i=1_{x∈Wi}, and t_i=−4+9s_i+18z_i. Reject configurations in which a heavy pair has one invisible line and the other in its support or invisible class.

Let H_ij = F_i·F_j, so H has diagonal 14. Let Pi=(27I−9A+J)/63 be the negative eigenspace projector. The ten vectors b_i=sqrt(63/2) Pi 1_{Si} have Gram B with diagonal 35 and light/heavy entries −1/−10. Their coordinates at a vertex are t_i/sqrt(126), since A1_S is 4 on S, 2 on the singly-adjacent layer and 0 on W. The b_i are orthogonal to all F_j; both families lie in the image of Pi. Thus at every station
```
s^T H^(-1) s + t^T B^(-1) t / 126 <= Pi_xx = 4/9.
```
Both inverses exist for this class and are computed over the rationals. The overall sign of s has no effect. Testing all 3^10 station choices gives precisely 1,126 allowed columns; no rounding or empirical threshold is used.

Use as global row totals 99, then the ten S sizes 14, ten W sizes 15, followed for each pair by the above four intersection counts in the order SiSj, WiSj, SiWj, WiWj. The supplied integer price is nonnegative on each of the 1,126 column incidence vectors but equals −2 on the required totals. This contradicts a sum over all 99 actual vertices. Run `python verify.py` with the standard library. No numerical solver is used by the certificate. The three balanced twelve-edge classes and the unbalanced twelve-edge class are not excluded here.
Independent standard-library cold replay regenerated every label and both exact rational projections; all 1126 columns were nonnegative under the supplied integer price with total −2. Therefore the 13-heavy equality class is impossible; precisely 12 heavy pairs are necessary if ten real Fano lines exist.
