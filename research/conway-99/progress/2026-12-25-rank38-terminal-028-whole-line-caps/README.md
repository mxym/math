# Across the entire graph, a terminal physical 028 has at most 6, 4 or 3 co-positive 337 exchanges

Zhang, Yongxian

On the rank-38 seven-family face (016,020,121,125,127,226,337), fix any actual unoriented signed-unit 028 f with five inner edges per 14-site shore. The total number of genuine radius-fourteen 337 exchanges on this f is **at most 6,4,3 when J=0,1,2**, respectively, summed over *all* positive pairs. Here J counts the two-edge paths in the two shores. There is no J>2 with an actual exchange by the [terminal junction theorem](https://github.com/mxym/math/commit/8d1d62d875340f2e2c2cfde8c10696f8ef29d793). This is a constraint on real 028 lines, not an upper bound on raw 028 inventory, an existence proof, or a rank exclusion.

## Three physical exterior moments

Use the [unoriented transfer and reconstruction](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5). The set I of isolates in both shores is independent and has i=8+J sites. Orient f=S−T and use x=b+1_S on the 71 exterior sites V; x, with two positive and 21 negative sites, encodes each unordered exchange uniquely, and is unchanged on reversing f. Let t=d_S=d_T outside, and define **w=d_I** (both shores at once). Every record satisfies

    x²=23,  sum_V x=−19,  x·t=−18,  x·w=−2i.
    sum_V t=120,  sum_V t²=226−2J,  sum_V w=10i,  sum_V tw=20i−κ,

where κ is the number of edges joining I to the J degree-two shore sites. Indeed (Ax)_s=k_s−2 at every shore station by the equation for b. Each isolate sees four stations in the opposite shore and none on its own shore. Therefore the shore w-sum is 4i, with no contribution from the isolates. With i_S,i_T isolates per shore, (A1_S)·(A1_I)=12i_S−4i_T+28i, using A²=12I−A+2*ones; its shore part is 4i+κ+16i_S, yielding the displayed mixed moment.

Write the number of junctions on each shore as s,u in {0,1}. Let a,b be the total w-values on each shore's junctions, so κ=a+b. On S its (10−2s) degree-one stations receive a total w-sum of 4(4+u)−a; on T the corresponding total is 4(4+s)−b. The only remaining shore groups are the s,u junctions themselves. The full w-square is 12i+2i² since I is independent. Subtract from it the minimum sum of integer squares in these four groups with their respective sizes and totals. This gives an upper bound W2 for the exterior w-square without assuming that the bounded incidence data come from a graph. The two junction totals have bounds 0≤a≤s(4+u), 0≤b≤u(4+s).

Project every x orthogonally away from the actual common span of 1,t,w on V. The subtracted vector is identical for every x, so the residual z has equal squared radius, preserves pair distances, and gives z·(x−x')=||x−x'||²/2. Explicitly use the actual t-variance d=226−2J−120²/71, mixed moment h=20i−κ−120(10i)/71, t-response v=−18+19(120)/71. The w variance after removing 1,t is at most L=W2−(10i)²/71−h²/d. The common squared radius is bounded by

    V0=23−361/71−v²/d−(−2i+19(10i)/71−vh/d)²/L.

All relaxed table denominators used here are strictly positive; if the actual remaining w variance is zero, its response must be zero as well, and this upper bound remains valid. With exact balancing, the maximum V0 for J=0,1,2 is respectively **4402/587, 22209/3320, 97980/16411**.

## Actual short-neighbor prices

At one record let a,b now count neighbors at half squared distances seven and eight; their oriented differences have cost 14 (Fano lines) and 16 (true 016). Radius nine is excluded because a cost-18 neutral is signed-unit and absent. In this palette there are at most two actual Fano lines, orthogonal when distinct ([source](../2026-12-23-last-seven-fano-016-angle-two-price.md)). At a fixed point one cannot have both orientations of the same line, since the records have identical squared radius. Thus a≤2.

Two distinct 016 differences g,g' have product at most eight; for a fixed g and one product-eight partner g' the only other possible partner is g−g', as in the [true 016 angle theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md). This last one cannot lie in this neighbor family since z·g=z·g'=8. Product seven would give the absent true 018. Thus the exceptional product-eight pairs form a matching, and each other pair has product at most six. A Fano F and one 016 difference can have product at most five here: the neutral minimum bounds it by eight; at eight F−g is Fano of product six with F, impossible by the [physical Fano product bound](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md); at seven g−F is another 016 of product nine with g; at six F−g is 018.

Let H be the sum of the a Fano differences, and G the sum of the b 016 differences. Then

    ||H||²=14a,    ||G||²≤C=6b²+10b+4 floor(b/2),
    z·H=7a,   z·G=8b,    H·G≤5ab.

For a,b>0, project along H. With h=H·G this gives
    V0 ≥ 7a/2 + (8b−h/2)²/(C−h²/(14a)).
The weakest bound occurs at the largest h=5ab: in the feasible range the denominator is positive, and the expression is decreasing up to min(16b,7aC/(8b)), which is at least 5ab. A zero actual residual denominator would force 8b=h/2, impossible. For a or b zero use the single-vector inequality instead. Independently, when b>0, the inequality 64b²≤V0 C≤V0(6b²+12b) bounds b by at most 4 for the three radii here. The exact caps indexed by a=0,1,2 are

| J | maximum b at each a |
|---|---|
|0|4,3,0|
|1|3,2,impossible|
|2|2,1,impossible|

Summing pairwise half squared distances r over the n records gives at most n² V0/2. Every pair costs at least ten except the two short types. The resulting necessary condition n(10−V0)≤10+max(3a+2b) first gives n≤7,5,3 at J=0,1,2.

## Last small graph check

Color exchanges at half-distance seven red and those at eight blue. Every red component is a vertex, an edge, a path on three vertices, or a four-cycle. Indeed the only available Fano differences are two orthogonal physical lines, and equal norm fixes the active levels of each signed linear coordinate; a connected component lies among four corners of their orthogonal rectangle. All actually present distance-seven sides are colored. Nonidentical vertices with a common red neighbor are at actual radius fourteen. A blue triangle is possible but each blue edge has at most one common blue neighbor, by the matching rule above inside every blue neighborhood. A vertex cannot be blue adjacent to both ends of a red edge: their 016 differences would have product nine. Equivalently there is no red/blue/blue triangle.

If a red line is used twice, orient its two edges alike: distinct first endpoints differ by a vector perpendicular to that red line (both equal-norm inputs have the same product with it). The two longer diagonals, when measured as the two opposite-orientation cross pairs, have half squared distance d+7 with d the exchange radius between the first endpoints. Since 2V0<15 one needs d=7. Then these four records form an actual red square. Thus if no square is present at most **two red edges** occur in the whole family.

The checker exhausts all red-component shapes on seven or five records (ignoring labels up to a permutation) and all subsets of blue edges among the remaining pairs. It uses the displayed neighborhood caps, the exclusions above, and costs fourteen for each opposite pair of a red wedge, ten for leftover pairs. These are all lower bounds on actual cost. On seven records at J=0 the lower bound is strictly greater than floor(49V0/2)=183; on five at J=1 it is strictly greater than floor(25V0/2)=83. Taking subfamilies proves 6/4/3 across all positive pairs. No realization of these upper ceilings is implied. Run `python3 -B verify.py` (standard library).
