# The original signed 337 sector equations alone do not extend the 48-mark balance bound to 49

Zhang, Yongxian.

The [zero-deficit balance result](../2026-12-22-signed-sector-small-rare-48/README.md) covers (G_{333}+G_{335}≤48) in the terminal rank-38 branch. At 49, the original signed sector equations admit nonzero **integer** residual data. The examples below realize no graph; they show only that these equations in isolation cannot extend the balance result.

Take the sole signed source to be 49 marks on a single oriented 333 ray or, in a separate example, on a single oriented 335 ray. The source is (e_0), of norm 5 or 1 respectively. For the first calculation use the form (5I_6) and for the second use (I_6). These nonsingular six-dimensional forms over 𝔽₇ are isometric because their determinants agree up to squares. The change of model does not alter which norm and inner products appear in a sector row.

The supplied odd integer density (f) on the norm-4 residual shell has ℓ₁ mass 9,568 or 5,250 on pairs ±x. On each oriented physical sector (y+H), where (H) is a totally singular 2-space and (y∈ H^⊥) has norm 4, it satisfies the original integer equation
```
sum_{x in y+H} f(x) = 7 F(<y,e_0>) if e_0 is orthogonal to H, and 0 otherwise.
```
The factor 7 is the 49-mark signed source after the common factor 7 in the original row equations. The maps (F) are the same 333 and 335 source maps as in the [signed-sector verification](../2026-12-22-signed-sector-small-rare-48/README.md). The integer density is invariant under signed permutations in the last five coordinates; reflecting the first coordinate negates both sides. Normalize singular projective points modulo these operations. There are 11 point orbits. Taking all 50 totally singular planes through each representative, and removing duplicates, gives 549 planes. Every plane orbit has a representative in this set because every plane contains a singular point. For each such plane all eight oriented norm-4 quotient points are checked over the integers, giving 4,392 exact rows per example.

```sh
python3 verify.py 333
python3 verify.py 335
```

These examples do not account for carrier intersections, actual field compatibility, or all graph inventory constraints. They do not assert that either population 49 can occur in a Conway graph.
