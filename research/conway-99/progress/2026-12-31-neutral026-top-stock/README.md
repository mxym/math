# What a twelve-split 026 must spend: at least eight (16,30) pairs and nine (20,26) pairs

Zhang, Yongxian

At station rank 38, use all genuine 026 owners, one orientation per line, and take their unordered genuine 018 splits. In the notation of the [unrestricted twelve-split bound](../2026-12-31-neutral026-twelve-final/), write n for a single owner's number of splits and b,y,v for its pair counts with transverse costs (16,30), (22,24), (20,26). Thus
~~~
 b+y+v = binom(n,2),       Σn=a₅,     Σb=B,     Σy=Y,     Σv=2V .
~~~
There is no absent-family hypothesis. At n=12 one has b≥8 and v≥9, so a twelve-split owner requires both ordinary 016 and genuine 020. Globally
~~~
 8B−Y ≥ 38a₅−405T,       B ≥ 5a₅−52T,
 B ≥ 8(a₅−11T),         2V ≥ 9(a₅−11T).
~~~
Here T is the number of genuine unoriented 026 and B,Y,V count boxes, not incidences. In particular missing 020 gives n≤11 even when ordinary 016 is present.

## Odd and even energy prices

Retain the [red-graph and energy conventions](../2026-12-31-neutral026-thirteen-splits/) and [the refinement using y](../2026-12-31-neutral026-twelve-on-small-shores/). We will only need n=10,11,12. With C the squared entry sum of the ownership matrix M, K the number of private sites used twice, and J the height sum with repetitions, the ordered pair estimate gives
~~~
 32(8b−y) ≥ 3C − 507n − 21n(n−1) − 26n + 128K + r_n,
 r_n = 26 for odd n, 4n for even n.
~~~
Indeed the rebate r_n is a lower bound for the sum of the squared column sums of both sign arrays. For odd n all 26 column sums are odd. For even n each squared column sum is at least twice its absolute value, and the two arrays' total sums are n and −n. This uses the pair score 3zw+z+w≤5 on the y pairs, ≤21 on the other nonred pairs, and ≤149−64k on a red pair with k common private sites. We retain the exact height test from the thirteen-split proof: for each J keep only the smallest K passing the three-group second-moment test as the coefficient on K is positive.

From the [private height budget](../2026-12-29-026-compatible-split-height-budget/), n≤2(21−5e−W), where e is the number of edges on each shore and W sums binomial internal degrees over both shores. Thus e≤3. At e=3 the shores are matchings unless n=10 and W=1. In that exception the five available height tickets all have to be spent: each of ten pools uses a site of height at least three, and each site can occur at most twice. Hence there are five distinct height-three sites, each used twice, one per pool. The five pairs are disjoint red edges, giving 8b−y≥9·5−45=0. At e=2 with a path on either shore the height-test upper bound decreases by at least one since W≥1.

## Prices on the two shores

For a cross edge use weight a and off a cross edge weight d. Put
~~~
 c(l,t)=min {l x²−t x : x=−n,−n+2,…,n},
 S=(52−2e)n−2J.
~~~
As the cross-edge sum is S and the total is −n, a lower bound on C is (a−d)S−nd plus the sum of block prices for the quadratic minus the weighted linear form. At two edges with a path use the three-row decomposition in the twelve-split proof, with respective signed weights a, 2d−a, d, 2a−d on the four triple types, and 40 edge and 90 nonedge single cells.

For two matching shores use all e paired rows and all e paired columns. There are e² checkerboards, e(13−2e) two-cell strips in each of two directions, and (13−2e)² single cells. If the checkerboards contain h cross edges, the two strip families each have 10e−h edges and the single cells have 52+2e−20e+h. This follows from cross-degree five at each endpoint of a matched edge. For every possible h relax the assignment of edges within each family independently. For strips with zero, one or two edges the prices are c(2,0), c(2,a−d), c(2,0). A checkerboard with s edges has at most two, and costs at least c(4,s(a−d)) since its alternating edge sum has magnitude at most s. Minimize at the stated totals, using every possible number of double-edge blocks.

The following single choices of (a,d) give these lower bounds on 8b−y after division by 32 and rounding up. P denotes at least one path and M denotes both shores being matchings.
~~~
 n   default   0M    1M    2M    2P    3M
12   (14,−6)   57    57    53    70    51
11   (12,−4)   28    25    19    24    18
10   (10,−6)    1    −8   −18     1   −25
~~~
For n=10 only, the 2M price uses (10,−3), the 3M price (14,−5). The n=10 exceptional W=1 case above does not weaken the last row's minimum.

## Turning the prices into counts

At n=12 the bound 8b−y≥51 forces b≥7. If b=7 then y≤5. Fix one red pair and remove one vertex from every y-pair, never deleting either chosen endpoint. This is possible since the red pair itself is not a y-pair. At least seven vertices remain with a red edge but no magnitude-one pair, contrary to [the red-pair seven-vertex obstruction](../2026-12-31-neutral026-no024-with-red-pair/). That test uses just the selected products in 0,±3 modulo seven and the red components, not absence of 024 elsewhere. Thus b≥8. Also b≤n by the red graph theorem, so v=66−b−y≥117−9b≥9.

At n=11 one has b≥3. For n≤9 simply use 8b−y≥−binom(n,2). The three tabulated minima thus imply 8b−y≥38n−405 throughout. The remaining claimed inequalities follow by summation, including owners with n=0.

Run `python3 -IB verify.py` with the standard library to check the finite height and block bounds and their linear consequences. The verifier uses no optimization package or precomputed prices.
