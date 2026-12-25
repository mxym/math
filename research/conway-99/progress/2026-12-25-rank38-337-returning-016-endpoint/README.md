# At most 23 returning inter-root 016 sides at each actual 337 endpoint

Zhang, Yongxian.

On the last rank-38 seven-family palette let D be the distinct physical inter-root pairs of 337s which return on the same exchange-25 support, as in [the twelve-partner theorem](../2026-12-25-rank38-016-return-twelve/). Write B for the number of genuine 337s. Then
```
             2D <= 23B,
  2 sum_U s_U binom(m_U,2) <= 12D <= 138B .
```
The first inequality uses actual 337 endpoints, not hypothetical products between a total 016 shell and a total 337 shell. No short-edge deletion is assumed. This alone leaves slack and does not exclude the seven-palette. We also get: at fixed 337 b and fixed other positive pair Q, at most one such inter-root edge is possible.

## Four physical wings of total eligible size 28

Fix an actual 337 b with true positive nonedge P and its two common hats H, both negative. For each inter-root mate c in D orient g=b-c; it is a genuine 016, positive on the two P sites, negative on both H sites. The [direct anticomplete-return readback](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md) shows that c's two positive roots Q are the two sites on the negative shore of g nonadjacent to both P roots. Both g-shores are independent; each signed station has exactly four opposite neighbors. The induced P-H square is K2,2 (the two hats cannot be adjacent since they have two common neighbors).

At each of its four edges there is one common neighbor, an exterior edge-cap. The four caps are distinct, because the common neighbors of either opposite pair have already been exhausted by the square. No other exterior neighbor of a square vertex sees a second square vertex. After deleting the two square neighbors and the two adjacent edge-caps from each of the four degree-14 neighborhoods, four disjoint private wings of size ten remain. Each g is zero on the caps, since a cap sees both signs. It takes exactly TWO opposite-sign stations in each wing. The two negative g-sites on either P wing cannot be the new roots Q; they are negative in b (c=b-g would otherwise be positive there). The two positive g-sites on either H wing must be zero in b, since they are not roots of b and c has no -2 coordinate.

Each P root has ten b-negative neighbors, already including the two Hs: so the number eligible in its wing is eight minus its number of negative edge-caps. Each H has just four negative neighbors because A b=-6-4b and H sees both positive roots; it therefore has eight zero neighbors. Its eligible wing size is eight minus its number of zero edge-caps. The four caps are all zero or negative in b. Each cap exactly once reduces the combined capacity by one (it belongs to one P-star and one H-star), leaving 28 eligible places. For n different g the sum of their squared coordinate multiplicities on the four wings is at least the balanced square sum at load 8n on 28 seats, and the four square vertices give exactly 4n^2. Each g determines its unique mate c.

## The finite clique obstruction

For distinct oriented g_i,g_j their product is at most eight by the [actual norm-16 theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md). Seven would give a genuine 018, absent. The product-eight pairs inside this one endpoint bucket form a matching: the two possible product-eight partners of g_i, if g_j is one, are g_j and g_i-g_j, the latter genuine 016 but zero on the square and hence not in this bucket.

Call a pair good if its product is six or eight. Five mutually good directions are impossible. In the original rank-38 six-square residue space center b to x=b+1/3; x^2=26 and g_i.x=8 because b and b-g_i have the same norm. Project each g_i orthogonally to x-perp. Its determinant class is nonsquare because the ambient determinant is square and x^2=5 modulo seven is nonsquare. On k mutually good directions the projected Gram matrix is 3I+3J+2M over F7, with M the adjacency matrix of their matching of product-eight edges. At k=5 the matching has e=0,1,2 edges. Apply the determinant lemma to 3I+2M: the determinants of the full five-by-five matrices are respectively 2,2,1 modulo seven. All are nonzero squares, impossible for five independent vectors spanning the nonsquare ambient x-perp.

## Why even twenty-four cannot occur

If 24 directions occurred, count unordered bad pairs (physical inner product at most five), each with deficit 6 minus that product. There are at least 60 bad pairs by Turán's bound for a graph with no five-clique, with equality only when the bad graph is four disjoint six-cliques. Let E be the number of product-eight pairs and L the total deficit. The square of the sum of the 24 true 016s equals 6n^2+10n+4E-2L. Since E<=12, the 28-seat lower bound gives L<=60 exactly. Hence equality throughout: the sixty bad pairs all have product five, and any one of the four six-cliques is an all-product-five family. The projected Gram of this family is 4I+2J, with nonzero determinant modulo seven at k=6. This cannot fit in five dimensions. Larger buckets contain twenty-four, proving the cap twenty-three. Double count the two physical ends to get the D-price.

For the asserted fixed-Q uniqueness, any two serving directions share P and Q and both of their pairs of hats, eight sites with the same signs, by the readback. Away from those sites their signed supports cannot interfere oppositely. The six negative sites other than Q are the union of the opposite-sign neighborhoods of the two roots of P (four apiece, with the two common hats). Similarly the six positive sites other than P are covered by the opposite-sign neighborhoods of Q. The independence of each sign shore excludes any site neighboring both P and Q from these supports. Thus outside P,Q the support lies in the two disjoint set differences N(P) minus N(Q) and N(Q) minus N(P), with fixed respective signs and zero elsewhere. The mutual product is therefore at least eight, hence exactly eight if different. Their difference is an 016, so their two partner 337s with the same Q exchange eight; this forces a true 230 by the [co-positive midpoint](../2026-12-20-conway-337-common-pair-midpoint/), forbidden here. Thus at most one g works for Q.

Run `python3 -B verify.py` for exact determinant and arithmetic checks.
