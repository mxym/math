# No balanced saturated nine-edge tree, and strict product inequality on the seven-family 032 face

Zhang, Yongxian

On the rank-38 seven-family face **every tree of physical true 032 images, and every connected subtree of it**, with color-class sizes p,q satisfies

    (p−1)(q−1)≤15.

In particular no saturated nine-source (5,5) tree can occur. This statement complements the separate nine-cycle exclusion. It does not exclude all nine-edge trees or the seven-family face.

For any such subtree, let n=p+q−1 and orient its n true 016 edges in their common residue bin. Their Gram is 14I+2J. The [tree projection identity](https://github.com/mxym/math/commit/01072bff454ca417f0ba19af18a956e1abe4f503) already gives product ≤16, with equality possible only at (2,17),(3,9),(5,5) up to swapping. At equality, for a root z in the p-side, let A_z be the set of edges whose farther endpoint from z lies on the q-side. Then

    z = Σ_{i∈A_z} f_i − [(q+3)/(p+q+6)] Σ_i f_i.

This identity follows by the equality case of projecting onto just the subtree's n real source fields, so no assumption of maximality of the subtree is present. For (2,17) or (3,9), integrality forces the ordinary coordinate sum S=Σf_i to be divisible by 5 or 3, respectively. The [at-most-one-defect result](https://github.com/mxym/math/commit/f72d6fc91b54133873b7d2bd588352c0a70ab405) implies Σ|S(x)|≥16n−2: at the sole possible opposite-sign coincidence there is at most one pair, hence only two oppositely signed sources. On the other hand ΣS(x)²=2n²+14n. For n=18 and d=5 one has 900<5·286; for n=11 and d=3 one has 396<3·174. This contradicts S(x)²≥d|S(x)|. The first tree is also excluded by the older degree-eight bound.

For (5,5), the projection fraction is 1/2. Let u=Σf_i/2. The [signed-unit saturation](https://github.com/mxym/math/commit/f72d6fc91b54133873b7d2bd588352c0a70ab405) and [physical cut](https://github.com/mxym/math/commit/e5981b4f9fd7e07d077552c265151a04de577a98) therefore apply. The 72 signed sites are +/− copies of the 36 two-subsets of the nine edges. There must be ≥44 signed sites with four neighbors among the 27 zeros. For an edge i take z_i to be its endpoint on the p-side. For each of the other edges j put j in T_i exactly when its p-side endpoint is nearer to z_i than its q-side endpoint. Thus T_i consists of the four elements of A_(z_i) other than i. Put L_i equal to the four other indices outside T_i and {i}. The tree equality formula gives z_i=u−Σ_(j∈L_i) f_j. The signed indicator x_i of {i,j}, j∈T_i, is the shared part with f_i, so again the true 032-generation equation is (3I−A)x_i=z_i+3f_i.

The candidate high-site enumeration can now be done with these *tree-dependent* T_i. At a high positive site {a,b}, exactly three positive neighbors have labels disjoint from {a,b}. Each of cores a,b contributes the diagonal negative site and three further negative sites in the opposite four-group, by the literal core matching. Their union has size seven. Try all these choices; test Af_i=−4f_i and Ax_i=3x_i−z_i−3f_i at the site, for each of nine i. Negative signs interchange the two neighborhoods, so a tag supports a high positive site iff it supports a high negative site at this necessary-test stage.

To prove completeness of the tree shapes, start at one vertex and add a leaf in every possible place at each order up to ten. Root-code a tree as the parenthesized lexicographically sorted list of its child codes; the minimum over all roots is a complete unrooted isomorphism invariant, since equal rooted codes recursively match the unordered child trees. Every finite tree of order at least two is obtained by adding a leaf. This gives 106 shapes on ten vertices, exactly **37** with bipartition (5,5). The unique path of diameter nine was already excluded (a nine-edge path in the source Gram must close). In the other 36 shapes, at most **18 of the 36 two-subsets** have even one high-site footprint. Thus there are at most 36 high signed sites, not 44. This rejects every remaining shape without requiring them to extend to an actual graph.

Reproduce without disabling C++ asserts (standard-library Python and C++17):

    c++ -O2 -std=c++17 verify.cpp -o /tmp/conway-tree-nine-check
    python3 -B trees.py | /tmp/conway-tree-nine-check

No graph packages, SAT solvers, float computations, or cached list of trees are used.
