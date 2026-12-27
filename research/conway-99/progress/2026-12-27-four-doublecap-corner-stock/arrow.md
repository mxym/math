# A corner-arrow budget for all four tight double-cap types

Zhang, Yongxian

Use the domain and physical stock notation of [the preceding result](https://github.com/mxym/math/commit/3f9198e0741413d751b3ec62124e687fffa3c57f). On either no-230 rank-38 fourth support containing genuine 125s put $Q=X_0+X_9+X_{16}+X_{18}$. For the *same* $T$ physical arrows on rooted independent noncube cell triples, 
$$Q\le T,\qquad X_0+2X_9+2X_{18}\le T,\qquad X_0+2X_{16}\le T,\qquad T\le16632-12P-2D.$$
Here $P$ is the number of prisms and $D$ counts doubly ticketed corner triples, not the population of 016 fields. In particular the uniform ceiling $Q\le16632$ improves the previous arrow-only $Q\le3T/2$. This is not by itself a contradiction and does not count any loose 125 receiving two retained fees.

**Refined identifications.** Run the old comparison on all 36 roles, not just self-comparisons. If both roles come from orbit #16, site 1 in each is the common root of the one-hole receipt with tips $\{7,8,10,11\}$, hole pair $\{8,11\}$. If all these data agree (tip swaps allowed), [one-hole uniqueness](https://github.com/mxym/math/commit/816f9ad0940bb8ed53d68b9f81ea971881f531ff) forces the two actual 125s identical. For orbit #18 the oriented crossed ticket is $((1,10,8),(2,7,12))$; equality, allowing interchange of the two triples but preserving each internal order, likewise forces identity by [the directed ticket theorem](https://github.com/mxym/math/commit/9274fcbc72291fc91128f77bbf598a265ce2bdcb). These are discards only in the compatibility test for **distinct** sources. Positive signs, negative signs, and the two prescribed designated roles are exactly as in the parent result; no stronger assertion about a whole unmarked 4-set is used.

The remaining coordinatewise maximal distinct-source vectors in order $(0,9,16,18)$, for 0, 1, 2 and 3 arrows, are respectively
$(0,0,0,0)$; $(0,0,1,1)$; $(0,0,2,2)$ or $(0,1,2,0)$; $(3,0,0,0)$ or $(0,1,0,0)$. In particular $n_0+n_9+(n_{16}+n_{18})/2\le t$, $n_0+2n_9+n_{18}\le t$ and $n_0+n_{16}\le t$ at every rooted triple. Each #0/#9 source pays once, and each #16/#18 pays at two different roots. Summing on the same physical arrows proves all claims. Combine these bounds by intersection (minimum), not by treating the three left sides as disjoint consumers. Cold check: `node arrow.cjs`; no libraries required.
