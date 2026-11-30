# The fixed-error depth profile separates precision from width

This is an additive **physical bias** computation, not an approximation to an unscaled cubic bias. The input is a specified real CCZ/H circuit, the state is initially zero, and the output is the expectation of the designated Pauli Z. Acceptance probability error is half bias error. The tested repeated-matching family is only a benchmark, not a compiler for arbitrary BQP. No speed crossover is observed on this depth grid.

This extends [the six-layer vectorized comparison](FactorVectorizedSixLayerScaling.md) and [support-normalized buckets](FactorSupportNormalizedBuckets.md). The cubic representation follows the kind of path-sum correspondence in [Montanaro, 2017](https://arxiv.org/abs/1607.08473). The comparison with an exact greedy tensor solve is limited to its written contraction order/cap; it is not a lower bound against exact tensor contraction or against the logarithmic-width regime of [Markov–Shi](https://arxiv.org/abs/quant-ph/0511069).

## 1. Exact multiprecision signed-grid fallback

Retain each constraint as its own support factor. In the inherited binary bucket forest, at bucket j write R for the remaining variables, v for the eliminated variable, J for its children, and

    U_j(r) = sum_v prod_(i in J) U_i(r,v).

For signed factors use U=1; for unsigned indicators use their own nonnegative values. Inductively maintain an integer N_i with |N_i| <= 2^b U_i giving signed value N_i / 2^b. In bucket j with at least one child compute the integer A_j(r)=sum_v prod N_i(r,v), and on U_j>0 let

    N_j(r) = U_j(r) nearest( A_j(r) / ( 2^(b (|J|-1)) U_j(r) ) ).

If U_j=0 return zero; a childless bucket has N_j=2^b U_j. This is exact integer arithmetic, not an unstable floating conversion. The unrounded quotient lies in [-2^b,2^b] by the same unsigned recurrence. The local defect in signed value is at most 2^(-b-1) U_j regardless of the signs, including a tie. An int64 unsigned array is used only when the product bound 2 prod max(1,max U_i) is strictly below 2^63 and all its factors are int64; the other arithmetic uses Python integers.

At the roots let M be the exact unsigned count times the absolute physical normalization 2^(e-m), where m is the number of active bits in this factor system and e is its path multiplier exponent. The forest consumes each message once. In the hybrid telescope replacing one rounded message at a time, all other exact or rounded signed messages are pointwise bounded by their unsigned versions. Therefore the final physical bias error is at most **M L 2^(-b-1)**, where L is the number of elimination steps. Set b to the least nonnegative integer meeting the required error, with the zero support branch exact. The signed product is factored over scalar roots as usual.

No exponential-in-b storage is used: for binary indicator support and a factor forest of size F, support messages have O(m+1) bits, the rounded representatives O(m+b+1), and temporary products O(F(m+b+1)). In particular b=O(1+|e|+m+log(L/epsilon)) suffices for epsilon>0 when L>0. At fixed bucket width, replacing binary64 by these integer arrays costs a polynomial bit factor in the input and log(1/epsilon); it does not remove exponential dependence on width. Small width already permits exact contraction of these integer-valued networks. The fallback isolates which benchmark rejections came from finite numerical precision, rather than asserting a new general complexity upper bound.

## 2. Reproducible measurements

Use seed 2026113000+n, its three matchings repeated cyclically, interleaved all-wire Hadamards, and zero-index output floor(n/2). Width refers to the largest active separator after elimination; nonzero numbers are **stored nonzero signed bucket cells**, not algebraically independent terms or the number of paths. Total slots sum all bucket output table sizes. The planning time includes the path normalization and 24 candidate order attempts. Binary64 cells use the inherited strict arithmetic certificate. "MP" uses the integer rule above after the binary64 certificate refuses its budget, and reports grid b and floor(log2 M). A cap means width >23 or total >30,000,000; it returns no estimate. Certified errors in the table are rounded for display, with exact computation in the checker. Single-thread NumPy and CPython; timings are illustrative elapsed seconds, not assertions.

| n | D | Nonzero | Width | Slots | b / log mass | Cert. | Plan+solve s | Hard state s |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 9 | 6 | 6,080 | 10 | 11,663 | 15 / 6 | 0.04395 | 0.209 | 0.0015 |
| 9 | 8 | 14,664 | 10 | 24,239 | 22 / 11 | 0.03369 | 0.483 | 0.0007 |
| 9 | 10 | 26,588 | 10 | 36,623 | 28 / 18 | 0.04541 | 0.862 | 0.0006 |
| 9 | 12 | 39,514 | 10 | 48,655 | 35 / 24 | 0.02863 | 1.309 | 0.0007 |
| 9 | 16 | 62,475 | 10 | 73,903 | 47 / 35 MP | 0.04028 | 2.697 | 0.0016 |
| 12 | 6 | 46,965 | 15 | 215,103 | 16 / 5 | 0.02539 | 0.370 | 0.0008 |
| 12 | 8 | 293,330 | 15 | 470,847 | 24 / 13 | 0.04150 | 1.041 | 0.0019 |
| 12 | 10 | 307,822 | 14 | 390,207 | 34 / 23 | 0.02909 | 1.866 | 0.0018 |
| 12 | 12 | 485,461 | 16 | 758,959 | 42 / 31 MP | 0.03638 | 3.524 | 0.0023 |
| 12 | 16 | 710,191 | 14 | 840,159 | 58 / 46 MP | 0.02612 | 6.754 | 0.0026 |
| 15 | 6 | 80,209 | 16 | 378,631 | 17 / 6 | 0.02652 | 0.548 | 0.0038 |
| 15 | 8 | 2,219,582 | 19 | 4,725,151 | 27 / 16 | 0.04932 | 2.124 | 0.0057 |
| 15 | 10 | 3,815,569 | 19 | 5,874,991 | 39 / 28 | 0.03716 | 3.785 | 0.0086 |
| 15 | 12 | 6,355,149 | 20 | 11,113,215 | 47 / 35 MP | 0.04370 | 13.996 | 0.0194 |
| 15 | 16 | 7,174,926 | 18 | 9,768,015 | 70 / 57 MP | 0.03235 | 25.891 | 0.0285 |
| 18 | 6 | 63,192 | 15 | 259,311 | 16 / 6 | 0.03842 | 0.927 | 0.0331 |
| 18 | 8 | 14,379,272 | 21 | 28,980,255 | 33 / 22 | 0.03005 | 4.515 | 0.0669 |
| 18 | 10 | – | 25 | 195,518,271 | cap | – | 6.132 | 0.0779 |
| 18 | 12 | – | 24 | 132,305,935 | cap | – | 10.466 | 0.1173 |
| 18 | 16 | – | 25 | 277,377,247 | cap | – | 24.594 | 0.1441 |

Seventeen cells certify bias error <=1/20; three 18-wire cells hit the resource cap. Five of the seventeen cannot use the existing binary64 certificate but pass using exact integer rounding. At n=9 width stays at 10 from D=6 to D=16, while the least sufficient grid bits in the final MP case reach 47. At n=15 the maximum width is lower at D=16 than at D=12 but the conservative mass grows and the certified precision rises 47 to 70. This is not a monotone depth threshold. In the main timed run, the bounded floating reference with proven roundoff had observed difference upper <0.001052 at every certified point; it was not used to choose or certify the rounded estimate.

The optional exact raw tensor comparator, after hard Pauli pruning, additionally checks the 9/16, 12/16 and 15/12 rows using widths 11/14/19, slots 82,827/883,155/8,874,411 and 10/12/11 primes in exact centered CRT. Its additional elapsed seconds on that run were about 0.296/0.893/3.864. The 18/10 raw greedy order was also rejected by its own cap (width 25, 184,427,291 slots); no conclusion for other orders. Both baseline and rounded computation ran in one replay process. The earlier six-layer crossing at other widths should not be projected onto this table.

## 3. Interpretation and replay

The high-mass issue survives even where width is modest. In the 18-wire deep cells, structure selection itself is the principal time before rejection; at 15/12 the multiprecision tensor sweep dominates on the reported run. The next control is to compare an output-oriented scheme which pays strictly physical error at isolated forward cuts against this global mass normalization, including the price of the backwards observable.

Run from the research directory under ordinary Python (not -O):

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_signed_depth_profile.py --tensor

The checker first compares 90 small integer factor networks directly, with 14 genuinely rounded outputs, then replays all 20 circuits. --quick runs the five nine-wire points. It uses the earlier checkers in this directory. The CSV keeps nonzero/slot counts, exact output estimate strings, selection+solve split, certified errors and reference timings separately. These are restricted benchmark certificates, not a result for all circuits.
