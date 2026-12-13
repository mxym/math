# Every edge of the three-double triangle recurs

Author: Zhang, Yongxian.

Use the first marked case of mxym/math b052263b7f33b83db87bca80964a305f476d2c11. Specifically, X is a putative 118-cap in PG(6,3), every four-space has size at most 19, and all 19-pencils have widths 46,43,43,43. The infinity section H is the 46-point model (0,21201328,55) or one of its eight transported presentations. In canonical coordinates the exterior sum is a=010120, the exterior second moment is zero, and the three companions of every 18-cut in H whose normal does not annihilate a have widths at most 43. Use the projection R of that model, with rows 000001, 000110, 012122, 101002.

Suppose exactly three projected sites are doubled. Then **at least seven distinct 16-cut directions have a 27-point layer with two doubles and two missing sites. Each of the three pairs of doubled sites occurs in at least two distinct such directions.** These are necessary conditions, not an exclusion of the three-double case.

## Ingredients

In the quotient V=F₃⁴ let D be the three doubled sites, E the twelve missing sites, and f=1_E−1_D. The cited result shows D is noncollinear. Of the 40 projective linear directions u, eight give pullbacks Rᵀu cutting H in 19 points, thirty in 16, and two in 10. Call them types 19, 16 and 10. For the three parallel affine hyperplanes, let

    g_u(j) = (1/3) Σ_{u(y)=j} f(y).

These are integers: the total of f is nine, its first and second moments vanish modulo three, and the residue indicator modulo three is 1−(u(y)−j)². Their sum in each direction is three. The true exterior count at a residue is 27−3g_u(j). The minimum possible entry is −1, and negative entries require all three doubles in the same layer.

We use two verified consequences of the earlier work. For type 19 the row is (1,1,1). For type 16 a zero entry must be in a layer containing at least two doubles: a simple 27-point layer is impossible, and so is a 27-point layer with one double and one missing site, by the new outside allowance of eleven in b052263b7f33b83db87bca80964a305f476d2c11. Neither exclusion is presumed for type 10.

## Line sums

Let Π be the affine plane of D, with coordinates in which D={(0,0),(1,0),(0,1)}. This is just notation on the plane; no automorphism of the physical H is required. Put q=|E∩Π|.

Four directions C are constant on Π. The sum over C of the g-values on Π is q: a site in Π contributes four times and any site outside contributes once before dividing by three, so the sum is (9+3(q−3))/3.

There are four parallel classes of lines in Π. For each class there are nine directions whose restriction to Π has exactly that class as level sets. Indeed 13 directions annihilate its line direction and four of them are constant on Π. Fix one such line L and write E_L,D_L for the numbers of missing and doubled sites on it. Over the 13 directions, using in each case the residue of L, the g-values sum to

    (13(E_L−D_L)+4(9−E_L+D_L))/3 = 12+3(E_L−D_L).

A point outside L is at the same residue as L for four of those directions, and a point on L for all 13. Removing C, the nine values thus sum to **12+3(E_L−D_L)−q**.

Three of the parallel classes are indexed by the three edges i of the triangle, each with a nine-direction family B_i. In those directions D has occupancy pattern 2,1,0. Let A be the last family, in which the three sites of D are separated. All rows outside C are nonnegative. Every type 16 direction in A must be balanced, since no layer contains two doubles. In B_i a type 16 row is either balanced or has zero on the edge and entries 1,2 in some order on the other two lines. The latter case gives exactly the required two-double layer. No row in B_i can give a different pair.

## At least seven directions, and all three edges

Let m_i be one if the third point of edge i belongs to E, zero otherwise. The nine values on that edge have sum 6+3m_i−q, hence deficit from nine

    Δ_i=3+q−3m_i.

Every type 19 contributes zero deficit. Every type 16 contributes one precisely for a required layer, zero otherwise. Each type 10 contributes at most one, by nonnegativity outside C. The edge third points are different, so Σm_i≤q. Consequently ΣΔ_i≥9, and at most two units can come from type 10. This proves the total bound seven, counting distinct directions.

If some edge has no required layer then Δ_i≤2, forcing m_i=1 and q≤2. If q=2, both type 10 directions must be in B_i, so A is balanced. Every line L of its class contains one double, and 9=9+3E_L−q is impossible. If q=1, the sole missing site in Π is one of (2,0),(0,2),(2,2). None of these sites lies on any of the three lines y=1, x=1 or x+y=0, the parallels to the three edges through their opposite vertices. Each such line contains one double and no missing site, giving sum 8 over its nine directions. Each family B_i would therefore need a type 10 direction since all other directions give at least one in that residue. This would require three type 10 directions. Thus every edge occurs.

## At least two occurrences on each edge

This strengthening uses the exact energy identity. Write e(g)=(Σ_j g(j)²−3)/2. Since f has total nine and squared sum 15, counting each equal pair on 40 directions and each distinct pair on 13 gives

    Σ_{u,j} g_u(j)² = (40·15+13(81−15))/9 = 162,
    Σ_u e(g_u) = 21.

Balanced rows have energy zero; permutations of (0,1,2) have energy one and permutations of (0,0,3) have energy three.

Suppose edge i occurs only once. Then Δ_i≤3. If m_i=0 this forces q=0. If m_i=1 then q is 1, 2 or 3. The preceding q=1 argument still applies. For q=2 some line in class A has no missing site, giving sum 7. Both type 10 directions would have to be in A, leaving deficit Δ_i=2 to type 16 alone, a contradiction.

There remain q=0 or q=3 with m_i=1 in the latter case. In both cases Δ_i=3, requiring both type 10 directions in B_i, both with zero in the edge residue. The energy from A is zero. The energy in B_i is at most 1+3+3=7. The other two edge families have energy exactly their deficits since they have no type 10 directions.

For C let c denote the entry on Π. Its other two entries are positive (a zero there would be a simple full layer in type 16; type 19 is balanced). Thus c is −1,0 or 1. The respective maximum row energies are 4,1,0. This includes the possible negative signed bucket, not an assumption of nonnegativity.

* If q=3, the four c-values sum to three, hence three ones and one zero. The energy is at most 1+7+6+6=20, impossible.
* If q=0, equally many c-values are −1 and 1, hence C contributes at most eight units of energy. The other two edge families contribute three each. Reaching 21 requires energy seven in B_i, so both type 10 rows there are permutations of (0,0,3). On the parallel through the opposite vertex the six balanced rows contribute six, the one unbalanced type 16 contributes one or two, and the two type 10 rows contribute a multiple of three. This cannot total nine as required by the line sum.

This proves the strengthening. All occurrences on edges sharing a vertex must contain the very same two physical lifts over that doubled site. There is no independent change of coordinates for different occurrences.
