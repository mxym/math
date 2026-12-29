# Tightening the five-marker 230 window with the common three-split cap

Zhang, Yongxian

Consider the rank-38 first entrance, with genuine 018 and without genuine 026. Restrict to its five-marker support **W**, in which genuine 230 is present and genuine 020 is absent. Then

```
2024 ≤ N018 ≤ 2355,
66673 ≤ a7 ≤ 106004,
a7 − 6 L22 ≥ 8264,
U0 + U1 ≥ 97805.
```

The upper endpoint was 2459 in the [028 quotient bound](https://github.com/mxym/math/commit/ccd1904b60b27f4c9e06bb29a025ca4843984b59): all 104 integers from 2356 through 2459 are now excluded in W. Its lower bound 2024 is unchanged. W is not excluded. Here `a7` counts unordered pairs of real 018 axes of absolute product 7, `L22` is the unoriented genuine 022 count, and `U0,U1` count actual `(22,22,28)` boxes with native resp. nonnative 028. The last bound rounds the even integer `2(U0+U1)` up from its rational price; it counts boxes, not 028 axes.

For each physically realized 028, including nonunit fields, let j be its number of genuine 018 decompositions. The quotient result gives real orthogonality of the midpoint families in W. The [unit-028 bound](https://github.com/mxym/math/commit/e7c7294873afeecfe0ef9b4551818bf4becd6bd6) and the [nonunit-028 bound](https://github.com/mxym/math/commit/c48751154f1bc29a4eaa79fd42d55cc658ec4660) give j≤3 on both kinds of 028 in W. This does not apply the independent-022-shore argument for the other portfolio L. In the quotient normalization, native mass `H=C028/2` bounds the number of native 028 axes, `c4` is the total number of decompositions on those axes, and their pair count is U0. Thus `c4≤3H` and `U0≤3H` follow separately by summing j and binom(j,2), without any assumption that distinct axes are independent. These are the only new rows used with nonzero multipliers here. In particular the square-field and 127 triangle rates tested during discovery are not being claimed as a cause of these bounds.

The five exact identities lift through all 221 original coordinates, on the whole native J interval 0…42 and the relaxed full ordinary D interval 0…12 (W itself forces D=0). `python3 -IB verify.py` regenerates the finite ledger and verifies the price packet without an LP solver. The optional five input paths (atlas zip, original base verifier, stock verifier, station archive and flags source) are as in the [preceding joint price](https://github.com/mxym/math/commit/66abf41b34036b9aad3226a66bce7325282d8ee8).
