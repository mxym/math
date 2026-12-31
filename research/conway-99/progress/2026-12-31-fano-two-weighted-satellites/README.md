# A weighted lower bound for the true 026 inventory from all Fano pair contacts

Zhang, Yongxian

At station rank 38, select any n actual unoriented Fano axes, let m_j count their unordered pairs of absolute product j, and write T for the number of genuine unoriented 026 axes in the graph. Then T ≥ m₁+2m₄ ≥ the following row. No absence, native-label, or automorphism condition is imposed. The table applies to any selection of at most 46 axes; no bound on the total population is used as input.

~~~
n     0..8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
lower    0  2  3  5  6  8 10 12 14 16 18 21 24 27 30 33 36
n      25 26 27 28 29 30 31 32 33 34 35 36  37  38  39  40  41  42  43  44  45  46
lower  41 46 51 56 61 65 71 77 84 91 98 104 112 120 129 138 147 155 165 175 186 197
~~~

In particular m₁+2m₄ is at least the missing-edge count of balanced six-partite Turán at every n≥11, and at least that of balanced five-partite Turán for n≥43. This is a *weighted* assertion, not a claim that every missing two-contact pair pays twice. The [physical owner injection](../2026-12-31-fano-016-026-bank/) together with [no cheap four-edge](../2026-12-31-fano-four-no-cheap-edge/) is precisely T ≥ m₁+2m₄. The table alone does not eliminate a main branch.

## The anchors and their exterior candidates

Give contacts of absolute products 1,2,4 costs 1,0,2 respectively; these are the only possibilities on distinct physical axes. The maximum clique of zero-cost contacts has size at most eight by the [absolute-two theorem](../2026-12-31-fano-two-clique-cap-eight/). In the six-dimensional F7 residual space orient an anchored pair with pairing 2; use coordinates (a,b,x,y,z,w) with quadratic form 4ab+x²+y²+z²+3w². Every subsequent anchor can be uniquely signed so its pairing with the first is 2; it has b=1 and a=±1. With each third sign fixed one representative suffices by Witt transitivity on the four-dimensional perpendicular vectors of prescribed nonzero norm. The C++ generator then extends by every compatible increasing subset, not just maximal ones.

Quotient the signed anchor Grams by permutation and simultaneous row/column sign changes. **Also retain the actual dimension of the finite span.** For example the same five-anchor Gram of rank four occurs both with span four and with span five. For each retained type the program verifies either that the span is nondegenerate or that all listed vectors are linearly independent. In the former case the actual relation kernel equals the kernel of the labeled Gram; in the latter it is zero. Therefore the labeled isometry between two equivalent tuples is well defined; Witt extension applies also if the independent vectors span a degenerate subspace. There are 3,8,11,4,2 embedding types for sizes 4,5,6,7,8 respectively.

Fix an anchor clique of size s which is maximum in the chosen family. Enumerate all isotropic x whose second coordinate is in {1,2,3} (exactly one sign of any potential nonorthogonal exterior axis). Keep those nonorthogonal to all s anchors. Distinct physical satellites cannot have the same or proportional residue, as their nonzero required mutual pairing would then vanish by isotropy. The residues ±1,±2,±3 force magnitudes 1,2,4 respectively. Ignore vectors of zero total cost to the anchors: any such further physical member would enlarge the maximum clique. Let c be the least positive cost and e the next. When s≤7, c=1: the cheapest satellites each miss a single two-contact at one specified anchor, to which they have absolute product one. At s=8 there are no cost-zero satellites; c=2, e=3, and the sixteen cheapest vectors have two product-one contacts each.

## Joint restrictions on the cheapest satellites

Two candidates are incompatible if orthogonal. If their pair has magnitude four, they cannot both have magnitude four with any one anchor, by the [physical no-four-triangle theorem](../2026-12-31-fano-four-contact-triangle-free/). If their pair has magnitude two, they cannot have at least s−1 common two-contacts with anchors, since that gives an (s+1)-clique. Apply these tests only within the cheapest class. Enumerate the maximum clique b of just the still possible two-edges; hence t actual cheapest satellites contribute at least τ(t,b) internally, where τ is the sum of binomial(part-size,2) over equalized parts. When there are ≤65 candidates the checker also computes the full compatible clique number as an upper bound on t. For more candidates it keeps the unrestricted count at this stage. The clique routine greedily partitions each candidate set into independent colors; the number of colors in a prefix is a rigorous clique upper bound, not a heuristic exclusion.

For s<8 further split the cheapest satellites by their single missed anchor. A pair in one class cannot have magnitude two because it would extend the other s−1 anchors. Enumerate every increasing compatible subset in each class with pair magnitudes 1 or 4 and no triangle entirely four. Record its minimum internal cost by size. Summing by integer convolution gives another lower bound on the internal cost and upper bound on t: different classes are disjoint and their cross-costs were simply dropped. Take the **maximum**, not the sum, with the preceding Turán bound; denote the result by W(t). With eight anchors the class convolution is not used. As useful checks, the eight-anchor cheapest 16 allow at most eight simultaneously. In two of the seven-anchor types the ten cost-one satellites have no two-contact pair whatsoever, and no exterior vector has cost two.

## Peeling without double use

Let D_s(n) be the verified lower bound when the maximum two-clique is at most s. Start at D₃(n)=τ(n,3). For s=4,…,8 and n in increasing order, either the maximum is smaller, or remove one size-s maximum clique of one of the actual finite types, leaving k=n−s vertices. If t of the remainder are cheapest, its cross-cost to the removed clique is at least ct+e(k−t). The remainder itself pays at least max(D_s(k),W(t)). Take the minimum over allowed t, types, and the smaller-clique case D_(s−1)(n). The charges are on distinct sides of the cut, and the two bounds internal to the remainder were never added. This proves the row, and prints the intermediate layers for use wherever the maximum two-clique is known to be smaller.

Run `python3 -IB verify.py` in this directory (standard-library Python and C++17). This regenerates the finite tuples, all satellite thresholds, the graph and fibre checks, and the entire table without optimization software or a timeout.
