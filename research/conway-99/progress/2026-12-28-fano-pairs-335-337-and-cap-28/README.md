# A product-two Fano pair gives four distinct 337s, and rank 38 without 337 has at most 28 Fanos

Zhang, Yongxian

Let F count all unoriented Fano lines in a putative SRG(99,14,1,2). Let m₂ count unordered distinct pairs of absolute ordinary product two. Let m₄′ count such pairs at absolute product four for which a support meets the other line's 15-site blind set. At every rank,

    G337 ≥ 4 m₂,             G335 ≥ 4 m₄′.

These are counts of genuine positive-charge fields over the entire graph. At rank 38, **every subfamily avoiding absolute product two has size at most 28**. In particular F ≤ 28 if G337 = 0. In general

    G337 ≥ 4 max(0, F − 28, 2F − 84).

No restriction on 018, 026, or group action enters. This leaves open the case of many genuine 337s.

## Two injections on actual cocliques

Use the [physical Fano table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), [signed blind counts](../2026-12-20-norm14-support-and-zero-set.md), [exclusion of perpendicular lines](../2026-12-24-no-orthogonal-fano/) and [product-two common edge](../2026-12-24-fano-k2-common-edge.md). The only absolute products of distinct Fanos are 1, 2, 4. In positive orientation all common signs agree. At two the two common sites form an edge, and at four the four common sites form a square with equal signs on its diagonals. Consequently **two nonadjacent sites on opposite shores determine the unoriented Fano uniquely**.

For any oriented Fano f and any Hoffman 22-coclique C meeting its positive shore just at i and its negative shore in r = 2 or 3 sites, put

    dᵢ = (3I − A)eᵢ,             b = dᵢ − f − 1_C.

Here A is the graph adjacency matrix. The sum of b is −33 and Ab = −4b − 6·1, since A1_C = 4·1 − 4·1_C and Adᵢ = −4dᵢ − 2·1. Its squared norm is

    23 + 14 + 22 − 2·7 − 2·3 + 2(1−r) = 41 − 2r.

At i the value is +1. Elsewhere the three possible negative contributions are mutually exclusive by the independence of C and of the positive Fano shore and the specified intersection. Thus b is signed-unit. Its other positives are exactly the 3−r negative Fano sites outside C nonadjacent to i, because i has four neighbors on the negative shore and none in C.

* At r = 2 the positive pair of b recovers the line f by the nonedge uniqueness above. The identity b·f = 7−14−(1−r) = −6 recovers its sign. This identifies i, then C by subtraction.
* At r = 3 the sole positive identifies i. Exactly the four negative Fano neighbors of i are zeros of b in its neighborhood. These four sites together with i determine the line, since two lines have at most four common sites. The sign and C again follow.

In particular even on these larger domains no marked-root factor is lost. Now take a pair counted in m₂ or m₄′. Order the lines f,g, choose either sign of f and orient g to positive product. The blind set of g contains one positive and one negative of f. Adjoin g's negative shore to that blind set to get C. The common negative count is one or two respectively, yielding r = 2 or 3. One recovers g uniquely from C. Indeed two different underlying lines have blind sets meeting in at most five sites and each intersects the other's support in at most three blind sites. Even allowing seven common shore sites gives an intersection at most 5+3+3+7 < 22. The two endpoints of a single line are distinct. The two orders and two signs therefore give four separate outputs per unordered pair, also disjoint between pairs.

## Rank 38 and a family avoiding product two

Suppose there are 29 such lines. Their 406 incidences with 99 sites give five lines through one site. Orient these positively there. Their ten ordinary products are 1 or 4. The remaining 24 lines have products in {1,−1,4,−4} with one another and with all five anchors. These four integers have **distinct** residues modulo seven.

Use the [six-dimensional quadratic space and ordinary-product normalization](../2026-12-24-fano-affine-cliques/). The finite vectors are isotropic and the ambient form has square determinant. Enumerate the 1/4 assignments on the ten anchor pairs up to permutation, giving 34 cases. Take a largest nonsingular principal block K of the finite anchor Gram. Its size m is at least three by the three-by-three determinant 2abc. Work in coordinates (a,z) where a lists the products against this basis and z is in its orthogonal complement. The pairing is

    aᵀ K⁻¹ b + zᵀ D w.

The diagonal matrix D has 6−m entries, all 1 except for the last which is 1 or 3 according as det K is square or nonsquare. This is the finite-field classification of nondegenerate symmetric forms in odd characteristic.

For any omitted anchors the residual Gram is zero, checked entry by entry. In dimension at most three a totally isotropic subspace has dimension at most one. Include all-zero residuals. Otherwise take the first nonzero residual to one fixed nonzero isotropic vector by Witt's lemma and enumerate every scalar multiple for all later residuals. This gives 45 cases including the degenerate anchors.

Enumerate every isotropic candidate (a,z) meeting all five product conditions. Orient the new line to product 1 or 4 against the first basis anchor. Two new lines cannot have identical labels since that would give product zero modulo seven. Join candidates exactly when the finite product belongs to {1,3,4,6}. Any 29-line example supplies a clique of size 24.

## Exact replay

Run `python3 -IB verify.py` with Python 3.10+ and a C++17 compiler (default `c++`, override via CXX). The Python program reconstructs all inputs. At a search node needing k more points the C++ program greedily peels k−1 independent sets. Every feasible k-clique meets the remainder. Branch on its first chosen vertex there, retaining all adjacent candidates except previously processed remainder vertices. This preserves all possibilities, including candidates in the peeled sets. The bitset capacity is checked before use.

At each of **28,550** full cliques the Python program lifts all 276 mutual products of those 24 candidates to the unique allowed ordinary integers. It tests the resulting Gram with diagonal 14 for positive semidefiniteness by exact fraction-free elimination. A negative pivot or a zero pivot with nonzero remaining row contradicts positive semidefiniteness. Every division is checked. All 28,550 fail even without appending the five anchors. A second check on the same clique lists found a negative integer quadratic-form witness on every one of them.

The columns in [replay.txt](replay.txt) are the two zero-based indices (anchor matrix and residual case), candidate count, search nodes and 24-cliques. The final line gives the 34 anchor types, 45 cases, 79,516,433 nodes, 28,550 cliques and zero positive semidefinite outcomes.

Finally the graph of product-two pairs on F lines has independence number at most 28. By Turán's theorem on its complement the number of these pairs is at least the sum of binomial(size,2) over 28 balanced parts. Each part of size s contributes at least 0, s−1 and 2s−3. The three displayed lower bounds for G337 follow from the first injection.
