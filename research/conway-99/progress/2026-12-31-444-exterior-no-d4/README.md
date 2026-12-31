# No exterior D4: only A-type systems outside a genuine 444

Zhang, Yongxian

In any putative SRG(99,14,1,2) fix a genuine 444 with support Z and 55-point complement B. No four integral neutral 024 fields supported in B can have Gram matrix twelve times the D4 Cartan matrix, allowing changes of sign and order. Consequently a family of distinct exterior 024 lines with all pairwise absolute products in {0,12} has at most **36** members, or **28** if the exterior dimension is at most seven. There is no rank or palette restriction. These are bounds on such a family, not on every exterior 024 line taken together.

## A four-dimensional model

Suppose there is such a simple-root system. In the ordinary D4 model the roots are ±e_i±e_j for i≠j. For instance the simple roots e₁−e₂, e₂−e₃, e₃−e₄, e₃+e₄ generate them over the integers. Identify the model isometrically with the span of the four given fields divided by √12. Multiplying each model root's image by √12 yields an integral neutral field of cost 24 supported in B. All are signed-unit by the [exterior short-lattice theorem](../2026-12-31-444-exterior-short-lattice/).

Pull the projection of each physical coordinate vector back into the model and multiply by √12; denote this weight by w_x. It is zero on Z. Resolving the identity and using the −4 field equations gives
~~~
 Σ_{x in B} w_x w_xᵀ = 12 I₄,     Σ_{y adjacent to x} w_y = −4w_x.
~~~
All evaluations w_i±w_j at a vertex are 0 or ±1. The coordinates there are all integral or all half-odd-integral, of absolute value at most one. Hence a nonzero weight is a signed standard vector or a tuple of four signed halves. All have norm one, so by the trace exactly 48 vertices have nonzero weight. There are seven zero weights in B.

## The three orthogonal frames

Ignoring signs, the twelve possible weight lines split into three orthonormal bases: the standard basis, the signed halves with an even number of negatives, and those with an odd number. Opposite weights have the same parity. Lines in different bases have absolute product 1/2. These assertions follow by taking the dot products, also checked by the script.

No basis can be entirely absent. Otherwise fix a unit representative v of one of its lines. The function x ↦ 2v·w_x is an integral −4 eigenvector equal to ±1 on the 48 nonzero sites and zero elsewhere. Modulo two its support indicator is killed by the adjacency matrix. The indicator of B is also killed modulo two: the [two cell degrees](../2026-12-31-444-exterior-short-lattice/) into B are 6 and 10. The seven remaining sites of B would therefore have even intersection with every neighborhood. This is impossible. Starting at any one of them, each of its fourteen neighbors would need to touch another of the seven, while the other six can cover at most twelve neighbors by the common-neighbor bound.

For any one basis, let b be its total number of sites. A fixed line of that basis occurs m times, including either sign. Testing the frame equation against its unit representative gives
~~~
                         12 = m + (48−b)/4.
~~~
So all four lines occur equally often, and all twelve lines across the three bases are present.

At a site of weight w, take the product with w in the neighbor equation. Only the six neighbors in B can contribute. The sum is −4, and each term except an exact opposite is at least −1/2. Thus at least two neighbors have weight −w, since −1−5/2>−4. Interchanging signs shows that each line needs at least two sites of each sign. The twelve lines already exhaust all 48 nonzero sites. Every nonzero site must therefore see its two exact opposites, and its other four B neighbors must all contribute −1/2. In particular there is no edge inside B from a nonzero weight to a zero weight.

The seven zero sites in B must now have all six B neighbors within their own set, giving a clique of size seven. An edge has only one common neighbor. This contradiction proves the D4 exclusion.

## Consequence for angles zero and twelve

Divide representatives by √12. As in the [exterior E6 argument](../2026-12-31-444-exterior-no-e6/), their integer span is an even integral lattice and its norm-two vectors form a finite simply laced root system. Each of those vectors still scales back to an actual exterior integral field. By the ADE classification every connected component other than A-type contains a D4 simple-root subdiagram. Hence only A-type components remain. At total rank r they contribute at most r(r+1)/2 unoriented lines, by adding the counts for the components. The [exterior dimension bound](../2026-12-31-444-exterior-eight/) gives r≤8, or r≤7 if Z has at most one triangle. This sharpens the previous 56 and 42 to 36 and 28.

Run `python3 -IB verify.py` for the finite weight, frame and numerical checks. The contradiction itself uses no search over graphs.
