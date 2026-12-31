# One extra 024 per double 121 edge: an all-rank separation and the rank-38 frontier

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let L24 count genuine unoriented 024 lines, b4 the unordered pairs of ordinary 016 lines at absolute product four, M3 the Fano/ordinary pairs at absolute product three, F the number of Fano lines, h the number of their unordered pairs at absolute product four, and H the number of physical edges carrying two distinct centered genuine 121 directions. With **no rank or palette assumption**,
~~~
 L24 ≥ b4 + binom(F,2) − h + M3 + H.
~~~
The extra H counts at least one private companion per double edge. At station rank 38 over F7, writing T,N for genuine unoriented 026 and 018 axes, respectively, this gives
~~~
 T + 12N ≥ 333,        T + 11N ≥ 328.
~~~
In particular without 018 there are at least **333** genuine 026, and without 026 there are at least **41** genuine 018. These are necessary conditions, not a resolution of either entrance.

## The precise set of old receipts

Start from the [four-source theorem](../2026-12-31-global-024-four-banks/). Count only the following four mutually disjoint sets, one line per source:

1. Ordinary differences at product four.
2. For each absolute-product-one Fano pair, the difference of the unique two endpoints meeting in ten. Do **not** enlarge this set to arbitrary Hoffman differences.
3. Fano differences at product two.
4. Fano/ordinary differences at product three.

The second and third sets together give binom(F,2)−h, since distinct Fano lines have absolute product 1,2,4. At a double edge the two centered directions z,w give independent-shore 024 companions z+w and z−w. [Companions are unique across double edges](../2026-12-21-orth121-independent024-price-one/) and [never belong to set 1](../2026-12-26-independent024-disjoint-sidon/).

Set 4 has [one edge on each shore](../2026-12-27-fano016-angle-three-private-repeats/). Set 3 has two. Indeed in the acute alignment the two Fanos share an adjacent positive and negative root, and on each shore one further root is blind to the other Fano, by the [physical pair table](../2026-12-30-fano-anypair-native/) and [common-edge theorem](../2026-12-24-fano-k2-common-edge.md). Of the six private positive roots of the first field, five therefore see a negative root of the second. Three see its shared negative root by the four-regularity of the first. This leaves two edges to private negative roots of the second, which are positive in the difference. The other shore is identical by sign reversal. Thus only set 2 needs a collision test.

## A parity test at the two dark hexagons

Use the [two-wing geometry](https://github.com/mxym/math/commit/f9c2ad505a1a55f4bc6f0c219b24c0a3f1339ddf) at a double edge pq with cap r. On the twelve exclusive neighbors of each endpoint, each companion has three positives, three negatives and six zeros. Their nonzero wing sites partition each wing; the mate edges inside that wing reverse both centered signs, so the partition is by whole mate pairs. The other nonzero sites of each companion are two disjoint anticomplete alternating hexagons. Each wing site sees exactly one point of each hexagon. The cap r is blind to each companion, and is the only blind neighbor of either endpoint: a zero wing site still sees the two hexagons, and the opposite endpoint sees the wing.

Suppose one companion has the form f=1_C−1_D from set 2. Here C=X∪W is an endpoint of one Fano with positive and negative shores X,Y and blind set W. The other endpoint is C′=Y∪W. By the product-one endpoint matrix, |C∩D|=10, |C′∩D|=6. The [third-set formula](../2026-12-30-fano-anypair-native/) gives |W∩D|=(3(10+6)−6)/7=6. Thus D contains four points of X and none of Y.

Exactly three f-positive sites are in X. They partition the f-negative shore by adjacency: every vertex of D outside C is bright for this Fano, and its unique X neighbor is outside D by independence. If c of the three marked positives are in the wings and i,j in the two dark cycles, counting contacts to the three negatives of each cycle gives
~~~
 2i+c = 2j+c = 3.
~~~
In particular c is odd.

Both p and q are outside C and D because they see both signs of f. Each sees four points of C and four of D by Hoffman equality, hence exactly one of C∩D. Every point of this intersection is blind to f by independence, so this one point is r at both ends. Neither end can be in W since it is outside C. Each is either in Y (four X neighbors) or bright (one X neighbor). If u is the number of ends in Y, then u≤1 since Y is independent. Counting X neighbors at both ends now gives
~~~
 c = 4u + (2−u) − 2 [r in X].
~~~
Here each of the wing marks is counted once, and the sole possible common C neighbor is r. Since c is odd and at most three, u=1, r is in X, and c=3. All three marked wing vertices are on the wing of the end in Y.

Repeat for D using −f and its own Fano. Its end must be the other one: otherwise the two original Fanos would share that end and r, whereas a product-one pair has just one common root. Thus at **each** end, say p, there is a Fano rooted there with its four opposite tips exactly r and three nonzero sites of this companion on the p wing.

## Why both companions cannot be charged

If the other companion also came from set 2, we would have two Fanos through p, with their four-tip sets meeting just at r and with no mate edge joining their two exclusive triples. This is impossible. We include the local reason so that no size condition from a large pencil is needed.

Orient both Fanos positively at p. Each has six other positives, the six remote labels of pairs of its tips, and three remote negatives, as in the [rooted Fano description](https://github.com/mxym/math/commit/6786eef540ad554175ca063d707bd6d9d9ea8020). The pair is of product two: they share p,r, and a common square would require a second common tip. Each of the three exclusive tips of the second field sees p and hence is bright for the first. It needs a negative neighbor of the first. In the absence of cross mates none can be a tip of the first (r is mated to q), so each must use a remote negative. One remote negative cannot serve two: it would then be their remote label, a positive of the second field, impossible for this aligned pair. But one of the three remote negatives of the first is blind to the second by the product-two table; neither a shared tip nor an exclusive tip seeing p can be blind. There are only two available. This proves the contradiction.

At most one companion at each double edge is in the selected old sets. Picking one unused companion at every double edge proves the all-rank claim. No claim is needed about which companion, or whether even one collision is realizable.

## Joint rank-38 counts

Use the notation D₀ (ordinary count), g (genuine positive-charge 121 count), I=2772−g−8D₀ and Z of the [ordinary square-star proof](../2026-12-31-rank38-ordinary-square-stars-313/), with k,m,P_x its local counts. The [two-direction cap](../2026-12-21-all-rank-two-direction-cap/) gives H≥g/2−693. Hence the term Z + 292H in the original 55-term inequality has the bound
~~~
 4(Z + 292H) ≥ 4(900172 + 146·1386)
                   + Σ_x (19596 k + 292 P_x − 13133 m).
~~~
Indeed 292H≥146(1386−I−8D₀). The coefficient of I drops from 5045 to 4899, still positive. Substituting I≥Σ k−8D₀ cancels the extra D₀ charge exactly. This changes the old star price, rather than assuming the old optimizer maximizes g. The same 99-station recurrence minimizing the local costs modulo 16 with at least nine even m gives −2955076. Thus Z + 292H ≥ 363759, and
~~~
 2399T + 18600F + 30223N ≥ 1412974 + 292(binom(F,2)−h).
~~~
Use the three upper bounds on h and τ≤T in the [integer frontier](../2026-12-31-rank38-ordinary-frontier-321/), changing only its constant from 1380562 to 1412974. The smallest T not rejected by these tests for each N is
~~~
 N= 0.. 9 : 333 321 310 298 286 274 262 251 240 230
 N=10..19 : 219 209 198 188 177 167 156 145 135 125
 N=20..29 : 115 105  95  85  76  67  58  49  42  36
 N=30..39 :  30  26  22  18  16  12   9   7   5   4
 N=40..41 :   2   0
~~~
The two linear bounds and the endpoint claims follow, with larger N automatic. Run `python3 -IB verify.py` for the integer checks, including both local parity possibilities, the 99-station minimization and the full frontier. It uses the cited structural inputs as theorems.
