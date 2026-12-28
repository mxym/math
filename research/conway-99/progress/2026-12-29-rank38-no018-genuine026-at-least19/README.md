# At least nineteen genuine 026 axes in the no-018, with-026 rank-38 entry

Zhang, Yongxian

Let T count genuine unoriented 026 axes and F count unoriented Fano axes. **Every rank-38 candidate having no genuine 018 and at least one genuine 026 must in fact have T≥19. Moreover, T=19 or 20 forces F=28 or 29.** This removes the small positive-026 part of the second entry, not the entire entry. No analogous lower bound is asserted for candidates with genuine 018.

## One global inventory certificate

On this whole entry, without splitting on F, the exact original 221 coefficients give

    1801 T + 13104 F ≥ 399873.

The checker uses the same published physical and native rows as the [two-sided inventory](https://github.com/mxym/math/commit/0ba78413d32d01161e07a5f98e3687772d9e9c1c); in particular T=L26−4G121 is not the raw count. No separate multiplier imposing an upper or lower value of F occurs. If F≤27 this inequality gives T≥26, if F=28 it gives T≥19.

## Exceptional Fano pairs must pay real 026s

Use unordered pairs and the types a,b,c,d in the [physical Fano table](../2026-12-28-rank38-fano55-and-no018-337/). Call a pair clean when it is b (absolute product two, blind intersection two) or c (absolute product four, blind intersection zero). The two exceptional pair types are a (absolute product one) and d (absolute product four, blind intersection two).

In any chosen set of the graph's Fano lines, **a+2d≤T**: each a pays one distinct unoriented 026 with three edges per shore, each d pays two distinct unoriented 026s with independent shores, and the endpoint injections are one-to-one into each target family. This is the ordered estimate z113+2z442≤N026 divided by two, from the [actual endpoint and Fano-shell proof](../2026-12-21-fano-endpoint-injections/no026-fano-small.md). Thus the number of edges of the conflict graph (a or d) is ≤T, whether or not the selected subfamily is all the Fanos.

A clean clique has at most fourteen members, and if it has fourteen its signed Gram is one of the two explicit words in [the fourteen-line equality catalogue](../2026-12-26-rank38-fourteen-fano-equality/). To transfer that earlier calculation, note where its stated absence of 026 was used: solely to place each selected pair in the two clean physical types (after the unconditional orthogonal-pair exclusion). The signed ordinary Gram has diagonal 14 and pair products ±2 or ±4. The unsigned real support projection Gram scaled by 35 has diagonal 35 and entries −1,−10 on b,c. Both are PSD. In the rank-38 native six-space the signed products reduce modulo seven. The [upper-bound proof](https://github.com/mxym/math/commit/04ec3bc94cb23aaf316c0e86c58b8cae981f118c) and the equality-catalogue checker enforce only these facts on the selected family; neither needs the nonappearance of a 026 elsewhere in the graph. Do **not** transfer the subsequent unconditional-in-a-no-026-graph ten-line bound to a clean subfamily: its separate ban on negative one-heavy triples would not transfer.

## A fifteenth Fano has at least two conflicts with a clean fourteen

Both catalogue words give a nonsingular leading six-by-six block G6 modulo 7 in their **ordinary** signed Gram (word entries a,b,c,d encode +2,−2,+4,−4). Therefore the first six lines span the whole native six-space. Enumerate the 7^6 coefficient vectors there, quotient only by the actual sign, and retain isotropic vectors c whose products with all fourteen are nonzero. These products give the unique possible real signed products in {±1,±2,±4}. There is no unidentified repeated projective image: an image proportional to an anchor would have product zero with that anchor, and all distinct Fanos are nonorthogonal. This step is a necessary test for distinct physical axes, not an assumption that all native vectors lift.

If at most one conflict occurred, at most one of these products would have magnitude one; the two templates allow respectively 7+20 and 10+24 finite vectors with zero/one such products. On magnitude-four pairs allow **both** possible physical types c,d, subject only to the one-conflict budget. Each putative new line must extend both the actual signed Gram and the real unsigned Gram. For the latter double the normalization to diagonal 70: the off-diagonals for a,b,c,d are respectively 7,−2,−20,16 from the support-projection formula (9t+18u−56)/2 at diagonal 35. Exact rational Schur testing leaves no extensions. If a Gram is singular, the routine checks every omitted row on a nonsingular principal subblock as well as the new diagonal inequality. The old Grams are necessary PSD matrices, so a maximal independent principal subblock spans them. Thus every outside line contributes at least **two different conflict pairs** against the fixed fourteen. A shared axis or triangle is not being counted multiple times as a receipt: we count pairs, then use the preceding genuine-target injection.

## The finite disjunction

If no clean fourteen exists, the conflict graph has independence number at most thirteen. Turán's theorem on its complement gives at least τ(F,13) edges, where τ(n,k)=k·binom(q,2)+r·q for n=kq+r, 0≤r<k. For F≥29 this is at least τ(29,13)=19. If a clean fourteen exists, the bipartite cut from those fourteen to all remaining Fanos has at least 2(F−14) conflict edges. For F≥29 this is at least 30. In either case T≥19. Combining these increasing bounds with the affine inventory inequality shows that at T=19 or 20 only F=28 or 29 remain; in particular F≥30 requires T≥21. Neither surviving value of F is asserted achievable.

## Independent replay

In a checkout run `python3 -IBu clean.py` (literal 14-template extension) and `python3 -IBu verify.py` (the exact rational inventory and final finite disjunction). Only the standard library is needed. As in the preceding inventory packet, the latter accepts the optional explicit source arguments `atlas.zip base.py stock.py`. Every signed and nonnegative term of the inventory price is in the human-readable `price.json`.
