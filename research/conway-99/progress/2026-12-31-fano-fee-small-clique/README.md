# The small-light-clique case of the 27-Fano endpoint requires at least 33 genuine 026s

Zhang, Yongxian

At station rank 38 with **27 genuine Fano axes**, if the largest subset with every absolute product two has size at most five, then **T≥33**. T counts genuine unoriented 026 axes. This statement has no condition on 018 or other markers. In the no-018 second entrance, at T=31 or 32 the previous whole-population result forces F=27, so this rules out its entire small-clique alternative. The six- and seven-anchor alternatives are not implicitly part of this proof.

Use unordered type counts a,b,c,d for products one,two,four with disjoint blind sets,four with five common blinds. Write L=a+c+d. Turán on the light graph gives L≥60: the balanced complete five-partite graph has independent parts of sizes 6,6,5,5,5 with 60 internal pairs. At equality this is the unique extremizer up to relabeling. Write ν for negative one-heavy triples (two light spokes and one heavy edge, sign product negative); the [all-rank actual-026 bank](https://github.com/mxym/math/commit/e8b4ecb8adeee147a1d79ef554dafa6698016ff0) gives a+2d+ν≤T.

Let G be 63 times the Gram of the negatively projected 14-point support indicators. Diagonal 70 and off-diagonals 7,−2,−20,16 on a,b,c,d follow from the [physical support theorem](../2026-12-20-norm14-universal-at-most-207/README.md). The all-one quadratic is
~~~
R=1ᵀG1=486+54a+72d−36L ≥0.
~~~
The earlier quantitative price bounds T≥31 under the present assumptions; it also follows directly from L≥60 and nonnegativity of R. At T≤32 the only (T,L,a,c,d,R) cells are (31,60,31,29,0,0), (32,60,30,29,1,18), (32,60,31,29,0,0), (32,60,32,28,0,54), (32,61,32,29,0,18). The verifier simply loops the integer counts.

**R=18 is impossible in the original lattice.** Write s for the sum of the 27 unsigned support indicators and P for the real −4 projector. The integral vector w=7Ps=(3I−A)s+(14·27/9)1 has zero coordinate sum. It is original-native, since it is the sum of the centered station vectors (3I−A)e_x+(1/9)1 with multiplicities s_x. Its norm is (49/63)R. If R=18 this gives an original-native signed-unit Fano: a double in neutral norm 14 would shift to charge one of norm below 21. The original rank-38 atlas has C014=0 ([source](https://github.com/mxym/math/commit/d5929aa5); [explanation](../2026-12-29-hoffman-fano-pair/README.md)). Thus the only L=61 case is impossible.

**L=60: five light parts and actual unpaid heavy edges.** Call a product-four edge uncharged if it is not the heavy edge of any negative one-heavy triangle. There are at least c+d−ν such edges, at least 28 in each remaining cell. They are internal to the five parts. In fact they form a matching, giving at most 13. Here is the finite-dimensional reason, applicable even if the other triangles are paid.

Fix one part P₀. Each of the four other parts has at least three vertices; take three in each. Their ordinary signed finite residues f_i belong to the rank-38 six-dimensional nondegenerate residue space over the field of seven elements and are isotropic. On those twelve vertices form the elementwise squared Gram, then subtract the constant matrix 4·11ᵀ. Between parts the entries vanish (light products ±2). Each 3×3 diagonal block has diagonal −4=3 mod 7, and off-diagonal 4 or 5, since the inside products are ±1 or ±4. Its four possible determinants 27+2xyz−3(x²+y²+z²) are 4,2,1,3 mod 7, all nonzero. Therefore the matrix has rank twelve. If the outside residues spanned only four dimensions, its squared Gram would have rank at most dim Sym²(4)=10 (the field is odd), hence after the one constant correction rank at most eleven. So the outside residues span at least five; their perpendicular space in the full nondegenerate six-space has dimension at most one, without any nondegeneracy hypothesis on the outside span.

If two uncharged edges share a vertex f in P₀, orient the partners u,v so f·u=f·v=+4 in the real fields. For every vertex x outside P₀ its products with f,u,v are ±2. The triangles with each of these heavy edges are not negative, so x·u=x·f=x·v. Thus u−f and v−f lie in the at-most-one-dimensional outside perpendicular space modulo seven. Both pair to 4 with f, forcing equal residues of u and v. But then u·v≡0 as u is isotropic, contrary to the nonzero possible residues of two distinct Fano axes. This proves the matching claim, contradicting the count.

**Short check for just T=31.** Here R=0, so the PSD Gram has G1=0. At each vertex 18+9a_i−18c_i=0, since d=0. Its nonlight degree equals 3c_i−2, impossible at any of the twelve vertices in a six-part (degree five). The stronger proof above also works there.

Run `python3 -IB verify.py`; the five integer cases and all four finite determinants are checked without a solver.
