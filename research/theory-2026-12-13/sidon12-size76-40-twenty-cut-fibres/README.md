# The twenty-point cuts in the remaining zero-mean profile

Use the [signed-coset hypotheses](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) in binary dimension twelve: size 76, affine hyperplane width at most 45, nonzero sum g, polar rank ten with q(a)=0 at the nonzero radical vector, split 36+40, projected 40-side rank two, signed mean λ=0. Consider the profile **(12,12,8,8)**. It is the only one not excluded by the [previous profile reductions](https://github.com/mxym/math/blob/0dfa42603daad54ecc6565931b0fb83e7100ebe6/research/theory-2026-12-13/sidon12-size76-40-no-16-8-8-8-profile/README.md). This note gives necessary conditions only.

The four cells occur at the vertices of a binary square in X=ker(a)/⟨g⟩ with common eight-space E as direction space. Use adjacency along the two [anti-radical cuts](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md). When the two twelve-cells are adjacent, two opposite edges are twenty-cuts; when diagonal, all four edges are twenty-cuts. Thus every cell belongs to at least one such cut. In the former case no twenty-cut bound is assumed on the two diagonals.

**Claim.** Both eight-cells have affine dimension six and no internal planes. Both twelve-cells span E affinely and have at most two internal planes. In each twenty-cut the number D of planes is 0, 1 or 2, and the rank and fiber restrictions below apply.

## 1. Moments and ranks

Write a twenty-cut as T=P∪I in its nine-space, using an extra cell bit for the two positions of sizes twelve and eight. Each cell has point sum zero. The nonprincipal magnitudes of its Walsh sum F are at most eight by the cut bound, and they are multiples of four. For γ=(−1)^(F/4) the exponent is quadratic: the weight b of an evaluation is even by zero sum, and F/4 is 5+binom(b,2) modulo two. The exponent is independent of the extra frequency bit, since the two individual cell sums are divisible by four. Let J be the normalized inverse transform of γ, supported inside E. Use r for the polar rank on E*, also the rank on the nine-space.

The exact identities are

    F⁴ = 64F² − 384(1−γ) + 512·264 δ₀,
    F³ = (40+24γ)F + 512·15 δ₀.

Indeed γ at zero is negative; (20⁴−64·20²+768)/512=264 and (20³−16·20)/512=15. Averaging the fourth power gives

    3·20²−40+24D = 64·20−384+384J(0)+264,    hence D=16J(0).

Let d(x) be the number of T-planes through a point x of cell U=P or I. Inverting the cubic there gives 40+15+24∑_{y∈U}J(x+y), with just this cell contributing to the convolution. The ordered triples with repetitions contribute 1+3·19=58, and all other triples give six per plane through x. Thus

    24 ∑_{y∈U} J(x+y) = 3+6d(x).                                    (1)

The inverse has magnitudes 2^(−r/2) on its support by the quadratic sign formula. Ranks at most four make the left side divisible by six, impossible. For rank eight the support is all of E and J(0)=1/16 by D≥0, giving D=1. For rank six the support is one coset h+H of a six-space H. This follows also by summing over the two-dimensional radical: the frequencies on the radical prescribe two affine equations, and the Gauss magnitude and Parseval give exactly 64 supported positions. If the support misses zero then D=0, and otherwise J(0)=1/8 and D=2.

## 2. Odd fibers and the eight-cell

Suppose r=6. Work in E/H and write t for the class of h. At a point in a fiber b of U, equation (1) says the sum of signs 8J over the fiber b+t of the same cell is 1+2d(x). Thus that other fiber is occupied with odd size. Applying this implication twice shows that **every occupied fiber has odd size**, including when t≠0. Since each cell has even size and sum zero, two distinct odd fibers alone are impossible: the two occupied labels would have nonzero sum in E/H. Thus each cell has four odd fibers.

In particular the eight-cell sizes are (5,1,1,1) or (3,3,1,1). When D=2, the support is linear, so t=0. In a singleton fiber the only term of (1) is J(0)=1/8, forcing d(x)=0.

As in the [eight-cell dimension argument](https://github.com/mxym/math/blob/2bf1faef936f51d108b30e3daa5029a0401ba292/research/theory-2026-12-13/sidon12-size76-40-twelve-adjacent-eight-pairs/README.md), the only possible eight-cells have dimension six with no planes, or dimension five with two complementary planes. This uses only the individual sum and direction capacity: the augmented dependency code in dimension s has dimension 7−s, contains the all-ones word and otherwise has only weight-four nonzero words. Its 2^(7−s)−2 plane indicators number at most four, since each plane uses three directions twice and there are 28 pairs. Two complementary planes would force D≥2 and every point of the eight-cell on a plane, contradicting the singleton just proved. The eight-cell is therefore plane-free.

The twelve-cell must span E affinely since at every nonprincipal frequency on E both extensions to T have magnitude at most eight, so its own magnitude is at most eight, strictly below twelve. It has no more planes than D. This proves the claim for all cells by the square incidence at the start.

For later use, the three possible twelve-cell local models have augmented dependency dimension three. Besides the all-ones row, write two independent rows and group the positions by the other two column bits. For zero planes the three nonconstant complementary weight pairs are six/six, giving groups 3,3,3,3. For one plane use its indicator and a weight-six row; they meet twice, giving 4,4,2,2. For two planes their indicators cannot share two points (that would give three representatives of the same direction) and cannot be disjoint (their complement would be a third plane), so they meet in one point, giving 5,3,3,1. Permutations of the four group labels are all affine on the two bits. Thus these lists determine the cells separately up to affine equivalence by the augmented row-space argument, not their relative positions or W.

## 3. Short controls

Run `python3 -BS controls.py` and compare with controls.log. The proof above is independent of this finite test. Three literal examples use the same twelve-cell. In the positive control the twenty points have the required local spectral bound and direction capacity, rank six and D=2. The eight- and twelve-cell occupancies modulo H are respectively (1,1,3,3) and (1,3,3,5), and the script checks (1) at each point. A second positive control has D=0 with offset 4, so the inverse support misses zero. Its fiber sizes are (1,1,3,3) and (3,3,3,3); the script checks the odd occupancy on the translated opposite fiber as well as the actual signed row at each point. Neither control is an extension to forty points. In the negative control the eight-cell has two planes. The combined set still has rank six, direction capacity two and D=2 but the cut spectrum at frequencies 192 and 448 is 12 and 4; the nonprincipal bound fails. Hence the moment identity derived using that bound is not extended to the negative control.
