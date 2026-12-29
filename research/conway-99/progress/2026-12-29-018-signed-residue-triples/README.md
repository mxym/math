# Two signed-residue kernels and actual three-line completions of neutral 018s

Zhang, Yongxian

Let `a_i` count **unordered pairs of distinct physical neutral 018 axes** with real absolute scalar product `i`, and let `c_i` count the subset whose finite images coincide projectively. Write `N` for the number of 018 axes. We use the six-dimensional, square-discriminant nondegenerate residue space in rank 38 in the normalization of the [odd 020 anchor](../2026-12-28-odd-020-anchor/README.md). It is isometric to the standard dot product over F7; oriented 018s have norm 4 there. Different real axes may have identical finite images, and are **not** identified.

## Signed two-point prices

The finite sphere of norm four contains 16,856 **vectors**. Label an ordered pair `(x,z)` in the sphere by 7 if `z=x`, 8 if `z=−x`, and by `x·z` in `{0,…,6}` otherwise. For either of the following weights `w`, let `P(x)` be the real vector indexed by the entire finite sphere with entry `w[label(x,z)]`. Its Gram entries `p_j` depend only on the label of `(x,y)`: an isometry of their spans taking an ordered pair to another of the same label extends by Witt's lemma, including when the two-dimensional Gram is singular (in the independent case the map on the span is still an invertible isometry). Equal and opposite vectors have separate labels. `verify.py` evaluates the nine Gram entries directly at representatives, by integer arithmetic; there is no numerical eigenvalue test.

```
t=0: 171,171,-238,-33,-33,-238,171,10000,10000
t=1: 0,-283,0,-200,200,0,283,10000,-10000
```

For `t=0` attach `P(bar(f))` to the physical line `f`; for `t=1` attach `f tensor P(bar(f))`. Both assignments are sign-invariant because the finite weights have the corresponding parity. The squared norm of the sum of these features is nonnegative. Dividing by `p_7`, the diagonal contribution is `18^t N`; for a pair orient acutely with real product `i`, so the two ordered off-diagonal contributions are `2 i^t p_{i mod 7}/p_7` unless the finite pair is actually equal or antipodal. Correct exactly those `c_i`, replacing that coefficient by `2 i^t p_j/p_7` (`j=7` if `i≡4`, `j=8` if `i≡−4`). Possible special real products in the first branch are 3,4,10, as in the [original four-corner census](../2026-12-24-rank38-thirteen-physical-boxes/README.md). This proves the two original-coordinate inequalities. The formula uses `i^0=1` even at zero; the odd kernel vanishes at real orthogonality. No higher spherical-harmonic or 99-station projection is used in the certificates.

Use the [actual 028 split windows](../2026-12-29-028-orthogonal-quotient/README.md) for the two five-marker palettes. Since `N+2Σa_i=N²`, every integer `k` gives the tangent `N²−2kN+k²≥0`, and the published interval `[l,h]` gives `(l+h)N−lh−N²≥0`. Combining the two new kernels, exact secants/tangents and prior original 221 rows gives:

| Physical quantity | W: 230 present, 020 absent | L: 020 present, 230 absent |
|---|---:|---:|
| N | 2024 to 2459 (prior) | 2369 to **2934** |
| a7 | ≥63,360 | ≥20,437 |
| a4−c4 | ≥181,155 | ≥266,786 |
| c4 | ≥177 | ≥1,391 |
| 2(U0+U1) | ≥188,791 | ≥228,228 |
| other | a7−6L22 ≥4,952 | a7−2L22 ≥12,295; U0 ≥1,211 |

`U0,U1` denote actual `(22,22,28)` boxes with native/nonnative 028 respectively; `c4` counts actual axis pairs, not finite colors. Ceilings are weak where the quantity on the left is even. The entire L interval 2935–3010 is excluded, **not** all L or W. Replay `python3 -IB verify.py` in the repository or pass the same five input paths as in the linked split-window package. The verifier computes all finite weights afresh and checks all 221 coefficients for every certificate, without SciPy or an optimizer.

## Separate actual three-line ledger (not used to claim those numerical bounds)

Take three different real 018 axes with nonzero products of absolute values `i,j,k` and negative product of the three signed inner products. Orient the three so that all pairwise products are negative. This orientation is unique up to simultaneous negation. If `i+j+k=18`, then `s=f+g+h` is another neutral field of square `54−2(i+j+k)=18`, necessarily unit (a coordinate at least two in absolute value would give a charge-one translate of square at most `18+23−28=13<21`). Its axis is distinct from the original three: equality would force ±coincidence of two original lines, or equality in the triangle inequality for two equal-length vectors. The three vectors `f+g,f+h,g+h` are nonzero and pairwise orthogonal, since each product is `18−(i+j+k)`. Their squares are `36−2i,36−2j,36−2k`; their half-sums with the appropriate signs give exactly the four physical lines `f,g,h,s`. Conversely take a physical box of that type. Omitting any one of its four corner axes gives one such signed triple; each triple uniquely recovers the box by its three pair sums. Each side of this bijection counts genuine lines, up to sign, and no real multiplicity is inferred from finite residues. In W this gives exactly `4(U0+U1)` negative `(4,7,7)` triples. In L the two additional types are `(2,8,8)` and `(3,7,8)`, counted separately by four times their own `(20,20,32)` and `(20,22,30)` box totals. In particular the new rows force at least **377,584** distinct such `(4,7,7)` triples in W (by evenness of twice the box count), and at least **456,456** in L.

In L a negative `(4,8,8)` triple instead sums to a genuine Fano `s` of square 14. Its vertex `g` incident with both eights has `s·g=2`. An oriented `s` and the *axis* of `g` determine the compatible sign of `g` and the 028 `y=s−g`. The field `y` is nonnative: equality of the finite images of `s` and `g` is impossible by their different norms, 0 and 4. The other two 018 axes form an unordered splitting of this fixed `y`. By the linked 028 quotient theorem there are at most three such splittings. Thus there are at most `3 F N` such triples, hence at most `6N` in L, where the genuine-226-free Fano bound is `F≤2` as in the five-marker census. This is an upper bound, not an assertion that every Fano–018 pair is used.
