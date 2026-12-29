# Height 23 is impossible at every native Hoffman anchor of a fivefold 230 sum

Zhang, Yongxian.

On the rank-38 second-entrance four-family support 026,337,125,230, let z be a fivefold marked 230 sum and C any actual original-native 22-coclique. Then **h_C(z) cannot be 23**. Along with the [earlier height classification](https://github.com/mxym/math/commit/6ffbb8fea15e4d6360b595adedca6cffc88e39c6), the only possible heights at any native C are now 2, 9, 16 (only 2 or 16 in the first sign population). This does not assert that those heights occur.

Suppose h_C(z)=23. Adopt the notation of that classification. C misses the common independent positive triple T, contains all seven negative doubles B, and contains exactly nine odd vertices O. Orient δ_1,...,δ_5 so each has coordinate sum 7 on C, and put S=Σδ_i. On the C odd vertices S has value 3 or 5, the latter at a single central word of multiplicity v=0 or 1. There are 4−v selected private sites, each with S=2; all other C sites have S=0. Thus Σ_C S=35 and Σ_C S²=97+12v. Over the graph S is neutral and S²=220.

The common 125 is a=z−D_T, with a=−1 at every t in T and a(x)=z(x)+|N(x)∩T| elsewhere. From h_C(a)=23−12=11, the field a−c with c=−1_C has charge −1 and cost 25+22−22=25. It is unit on this four-family support: in positive charge orientation a positive double at cost 25 would shift to a missing neutral cost 16, a negative value −2 to the universally absent charge-two cost 24 [by the original shell list](https://github.com/mxym/math/commit/746d9f575bf802aa424a29a3ba3816468f1ad963), and a value ≤−3 to cost ≤10; reverse signs for negative charge. A common a-positive on C would give an impermissible +2 for a−c. Thus C contains **eleven negatives and no positives** of a.

A negative of a on C must be in B or O, by the displayed value formula. Each a-negative b∈B sees exactly one member of T, so accounts for a different negative-shore edge of a. That shore has 3+e edges, where the positive matching has e≤2. Thus at most five of the eleven negatives on C belong to B. At least six belong to O, where S≥3. We obtain Σ_C aS≤−18, without assuming that the associated edges form a matching or all of the same type.

Now use [the integral coclique residual Gram](https://github.com/mxym/math/commit/2f2b54d08eb03855400aa7b22f3b2a9b64144971). Since a·S=0 and Σ_C a=−11, it gives
* Q(a,a)=60;
* Q(S,S)=468−252v≤468;
* Q(a,S)=−21Σ_C aS−210≥168.

This is impossible: 168²=28,224 exceeds 60·468=28,080 by 144. No exterior graph search or candidate-generation cutoff is used. Run `python3 -IB verify.py` for the literal arithmetic.
