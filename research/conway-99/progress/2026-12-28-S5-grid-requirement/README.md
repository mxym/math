# Saturated native layer needs at least 61 grids and has at most two genuine 022 axes

Zhang, Yongxian

Scope: only the top native layer S=5 in the rank-38 fourth entry. The [saturation theorem and exact first prices](https://github.com/mxym/math/commit/ee09c4199ceb2d54e48594e8b84f8d4c0bd68994) apply to both remaining supports. They give g≥2770, D=141, E=Θ=0, U≤1, 1712≤V≤1726, 18315≤A≤18334, W≥316 and N≤6. Five of those N true 123s are native and edgeless; any edge-positive ones come in reflection pairs. Hence none of the N true 123s has a positive edge.

Let K=6G+2Dg=Σ_T d(T)², where G is the number of nine-point rook grids, Dg counts grid pairs sharing a triangle, and d(T) is a triangle's grid degree. Write H3 for the number of literal 042 axes having three representations. In this top layer all prism images are grids, extending the literal stock **exactly** to ℓ=3696−K+H3. Write s for the scalar left-hand side of the prior original-221 nonnegative row `allGridPrism`. It allowed only ℓ≥2866. Restoring the full physical ℓ on the right in that same disjoint-inventory argument proves

```
s ≥ ℓ−2866 = 830−K+H3.
```

The positive 221-coordinate price in K.json gives s≤101404580374013731929515408321665530953507863158141985977/10255009818253186974850845389510260218656432099789296525 <10. Since the right side is integral, **K−H3≥821**. In particular K is even, so K≥822. At G≤62 the [universal second grid price](https://github.com/mxym/math/commit/978aa928fa2ef5177d56c8a5effd4d7373e8f7da) gives K≤12G+98 and therefore **61≤G≤63**. At G=63 that paper gives K≤830; the [first grid price](https://github.com/mxym/math/commit/0e8998c671b3b70be7f2ce0d62c54c917987f5ea) gives K≤828 for G≤62. Hence H3≤9 (and ≤7 when G≤62). This does NOT assert that G=61,62,63 is impossible. For any graph edge e let b_e count prisms with e as a rung. A prism gives its unique grid, and any grid containing e contains its unique triangle T_e and gives exactly one such prism at e. Thus **b_e=d(T_e)** on this layer, the same for all three edges of each triangle.

The remaining five exact prices give **F≤3**, **L22≤2**, **1≤G222≤7**, and **316≤W≤320**. F is the number of unoriented Fano lines and L22 the number of unoriented genuine 022 axes; G222 here counts all actual Hoffman cocliques, unlike the zero native inventory C222. As one application, for an ordinary 016 f through a physical edge e and a centered 121 direction z on e, |z·f|=3 gives a genuine 022 with opposite signs on e by the [explicit transfer](https://github.com/mxym/math/commit/fa23d04808c2b8d328ae8c8455d560633db9d71f). Each such 022 has 11 vertices per shore and cross-edge count 44+2e_+≤48 (its individual shore has at most two internal edges, [022 invoice](https://github.com/mxym/math/commit/06790d54fbfb2a2efbc6ac3f8567fd4414ef0e8d)). Consequently at most **96 distinct physical edges** can host such a through-product 3, even if the preimages at an edge are numerous. This last count does not apply to nonthrough 016/121 pairs.

Run `python -IB verify.py`; split checkout invocation and signed-coefficient protocol as in the preceding saturation note. Six independent exact affine identities on all 221 original coordinates are checked. No numeric feasibility or rounding tolerance is used.
