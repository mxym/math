# On a ten-Fano host, each native 123 meets at most seven Fano lines nonorthogonally

Author: Zhang, Yongxian

In the rank-38 Seidel-over-F7 case without a genuine 026, assume there are exactly ten unoriented Fano lines. Every native genuine 123 has at most seven nonzero Fano products. This is a statement on this ten-line host size, not a uniform bound for nine-line hosts or an exclusion of ten unmarked lines.

The previous signed catalogue, full ten/nine-payment exclusions and eight-payment one-spectrum reduction reduce the proof to the stated mother and T in the eight-spectrum verifier ([nine-payment exclusion](https://github.com/mxym/math/commit/8b0254ed0e6b79f18722ad5642c0ca6ff6235d72) and [eight-spectrum reduction](https://github.com/mxym/math/commit/adc92e0b64acf8400ba25b413391970e2f6b984a)). Only this one orbit remains. Write P=1_{Y⁺}, M=Y⁻, e=number of internal positive edges (0 or 1), k=A P for the count of positive neighbors at each actual site. Adding k to the remaining columns closes both e cases.

**The histogram is forced.** At a positive root the Y equation AY=−4Y−2·1 gives six plus its internal positive degree as the number of negative neighbors; at a negative root it gives two plus its internal negative degree as the number of positive neighbors. Equating these two counts of positive-negative edges gives exactly e+1 negative edges. They cannot make a path of length two. Indeed its center would meet four positives and each leaf three; by the common-neighbor limit on each center-leaf edge, each leaf meets both of the two positives outside the center's four. The leaves then already share these two and the center, impossible whether or not adjacent. Thus the negative edges form a matching. At any zero site x with k positive neighbors there are k+2 negative neighbors. From A²=12I−A+2J we have (A²P)(x)=12−k; its k+2 negative neighbors contribute at least 2 each, hence k≤2 there.

There are 6 positive sites, 17 negative and 76 zero. On P, the counts for k=0,1 are 6−2e,2e. On M the counts for k=2,3 are 15−2e,2+2e. For the zeros, degree counting gives sum k=48−4e; counting the common neighbors of the 15 positive pairs gives sum binom(k,2)=9−5e there (the global sum is 30−e, and M accounts for 21+4e). The counts at the zero sites for k=0,1,2 are therefore (37−e,30+6e,9−5e).

**Three physical identities per Fano.** For each oriented F_i let S_i=|F_i|, W_i the indicator of its blind set. Its equitable geometry gives AF_i=−4F_i, AS_i=2·1+2S_i−2W_i, AW_i=3·1−3S_i−3W_i. The following are graph totals, not extra assumptions about individual sites:
```
Σ_x (k(x)+4P(x))F_i(x) = 0,
Σ_x [k(x)S_i(x)+P(x)(−2S_i(x)+2W_i(x))] = 12,
Σ_x [k(x)W_i(x)+3P(x)(S_i(x)+W_i(x))] = 18.
```
They follow by self-adjointness of A and |P|=6. To the earlier signed/unsigned station-moment columns attach every possible k for its actual value of y (thereby allowing a relaxation), enforce the above histogram and all thirty equations, and use the two supplied integer prices. `python verify.py` reconstructs the signed mother, exact rational projections, and every possible column for the exceptional T; both prices have minimum column cost zero, versus required totals −469396 (12123 columns) and −997242 (13080 columns). This rules out the last eight-payment spectrum with no LP solver and no assumption E=0. In particular, on both fourth-entry no125 supports, N=4,D=387,L=10 cannot occur: each of the four native 123s was required to have at least eight payments (or apply the previously published requirement P≥32 versus P≤28).
Independent cold replay regenerated all 12,123 and 13,080 physical site columns for e=0 and e=1. Both exact prices have zero minimum coefficient and negative total (−469396 and −997242). Combined with the earlier necessary table, this closes N4 D387 L10 on both no125 supports. D387 still has other Fano counts.
