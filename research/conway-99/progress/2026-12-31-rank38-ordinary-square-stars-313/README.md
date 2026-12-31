# Square collisions at ordinary stars: T + 11N ≥ 313 at rank 38

Zhang, Yongxian

Let T and N count the genuine unoriented 026 and 018 axes, respectively, of a hypothetical SRG(99,14,1,2) of station rank 38 over F7. With no assumption on any palette,

    T + 11N ≥ 313.

In particular without 018 there must be at least **313 genuine 026** axes. Without 026 there must be at least **30 genuine 018** axes. Neither is a branch exclusion. The argument does not require an upper bound on Fano occupancy.

The new step is to count pairs of ordinary axes in the **same square at a vertex**. The number of distinct labels available for that square is constrained twice: by private pairs among active tips, and by private points among all remote labels. Keeping these two restrictions together with the price of active tips avoids optimizing incompatible stars separately.

## One global inequality, with its retained terms

Write F,D for the numbers of Fano and ordinary 016 axes, g for the number of genuine positive-charge 121 fields, and I=2772−g−8D. Use E for the count of marked positive edges on genuine positive-charge 123 fields, b4 for the number of unordered ordinary pairs of absolute product four, and L24 for the number of unoriented genuine 024 axes. In the notation of the [55-term unrestricted original-221 certificate](../2026-12-31-whole-026-fano-ordinary/) keep exactly the terms c1,c2,c4,c5, discarding the nonnegative c3,c6:
~~~
2399T + 18600F + 30223N ≥ 1049215 + 292(L24−b4) + Z,
Z = (11139(13I−8D+436) + 5794(2I−6D+730))/31
    + 146(4158+E+6F+2b4−56D).
~~~
This is one simultaneous price. We will prove **Z ≥ 331347**. We never use an independently optimized value of I or spend one of the displayed terms a second time.

## Count square pairs four times

For a vertex x, orient all m ordinary axes through x positively there. Their four negative neighbors are called tips. Write k for the number of active tips in the union, j for the number of the seven mate edges having both tips active. There are max(0,k−7)≤j≤floor(k/2). The 84 nonneighbors of x are in bijection with the nonmate pairs of tips via their other common neighbor.

In each of the m blocks five tip pairs are **full**: the other common neighbor is positive in this axis, making an alternating square. The sixth is **private**. The axis has two more positive vertices outside x and its five full labels. Use the [ordinary same-shore rule and core description](../2026-12-28-rank38-ordinary-016-cap142/). In detail:

* If two blocks used the same private pair, or one used it as a full pair, the two axes would share two negative sites. Both would then contain both common neighbors as positive sites, contradicting privacy. Thus the m private tip pairs are distinct and unavailable as full pairs.
* Each extra positive point has exactly one internal common neighbor with x. By the same rule on the positive shore none of these 2m points can be used by another block, even as a full label. Moreover its remote label has at least one active tip because of that one internal common neighbor.
* Of the inactive tips, 7−k+j mate edges are wholly inactive. No full or extra positive label uses two inactive tips.

Consequently the number s of **distinct** full labels at x satisfies both bounds
~~~
 s ≤ binom(k,2) − j − m,
 s ≤ 84 − 2m − binom(14−k,2) + (7−k+j).
~~~
We take the minimum, not a sum: a private tip pair in the first argument is allowed to be one of the extra positive labels in the second.

Let v run over the multiplicities of these s labels. They sum to 5m. Each label specifies one physical square, so P_x=Σ binom(v,2) counts its unordered pairs of occupants through x. For each integer i=0,…,5,
~~~
 P_x ≥ 5mi − binom(i+1,2) s
~~~
by the nonnegativity of (v−i)(v−i−1). This remains true if we replace s by its upper bound.

Now use the [ordinary-square theorem](../2026-12-31-ordinary-square-palette/). A pair on the same alternating square has either absolute product four, or product two after alignment with two opposite overlaps. The latter pairs split according as the two opposition sites are adjacent or nonadjacent, with counts B_e,B_n. The square is unique for each such incidence pair, and the theorem gives 2B_e≤E and B_n≤3F. At each of the four corners the common square is counted once, and every label counted above gives just such a square. Hence
~~~
 Σ_x P_x = 4(b4+B_e+B_n),
 E+6F+2b4 ≥ (Σ_x P_x)/2.
~~~
This retains the full multiplicity price rather than only counting repeats beyond the first on each square.

## All 99 stars together

Use the [active-tip theorem](../2026-12-31-second-active-star-tariff/): Σ_x m=16D, I≥Σ_x k−8D, and for k=4,…,14 the respective upper limits on positive m are 1, none, 3, 6, 8, 11, 15, 19, 23, 23, 23. We also allow (0,0). Substitution in Z gives
~~~
 4Z ≥ 4·900172 + Σ_x (20180k + 292P_x − 13133m).
~~~
At least nine m are even: their indicator modulo two is the all-ones vector plus the sum of the ordinary supports. It is killed by adjacency modulo two by the signed −4 equations. Its weight is odd since Σ m is even. From one marked point all fourteen neighbors must meet another marked point, and any other point can serve at most two of them.

For each m take the least displayed local cost over all k,j using the lower bound on P_x. For each prefix length retain the least sum at every residue of Σ m modulo 16 and every count of even m capped at nine. The empty prefix starts at (0,0) with cost zero; adjoining one m adds its local cost and updates the two indices. The 99-step value at (0,9) is −2275300. This minimization is over a superset: it does not assert mutual compatibility of the minimizing stars. We obtain Z≥900172−2275300/4=331347.

## Eliminate the Fano pair count

Write h for the number of unordered Fano pairs of absolute product four. The [four distinct sources](../2026-12-31-global-024-four-banks/) give L24−b4≥binom(F,2)−h. Thus
~~~
 2399T + 18600F + 30223N ≥ 1380562 + 292(binom(F,2)−h).
~~~
Combine with the [edge-projection inequality](../2026-12-31-rank38-edge-projection-198/), 65745T≥12296F²−352251F+40302h. Multiply the last two inequalities by 40302 and 292, respectively, to cancel h. The resulting right side, after moving the F terms, is a convex quadratic with integer minimum at F=45. Therefore
~~~
 115882038T + 1218047346N ≥ 36199184544.
~~~
The N coefficient is less than eleven times the T coefficient and the right side is strictly larger than 312 times that coefficient. Integrality proves the claim. Setting T=0 in the unrounded inequality gives N≥30.

Run `python3 -IB verify.py` to check the local prices, all 99 transitions, arithmetic and rounding, using only the Python standard library. The cited input theorems have their own replays; this checker uses them as stated.
