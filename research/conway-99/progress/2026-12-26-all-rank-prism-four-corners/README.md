# Missing physical tile sides count all prism deficits: P ≤ 693 + 3G ≤ 1,083

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), let P count six-site triangular prisms, including those not contained in a nine-site grid, and G the number of nine-site rook grids. Then **P≤693+3G≤1,083**. Without any six-grid triangle one has **P≤1,056**. No restriction on rank, Fano fields, a lattice palette, or automorphisms is needed. The 1,083 value formerly applied only on a selected face via the absence of one-edge cap prisms; that absence is *not* claimed here.

## Exact side identity at a real site

Fix a site x. Its fourteen neighbours are seven matched pairs, each defining the direction (actual triangle) F_i through x. Each of the 84 far sites has exactly two near neighbours, in two distinct directions. For each unordered pair i,j, its tile B_ij has four sites, one for each pair of the two bits from i,j: the two chosen near sites are nonadjacent, and have a unique common neighbour besides x. There are four possible **sides** between two corners agreeing in one bit and different in the other; the two diagonals are not sides. A grid at this root and pair of directions is equivalent to the presence of all four sides. Indeed these are exactly the four other edges needed on the rook grid; the field argument below also shows that a diagonal is then impossible.

For F=F_i let t_F count triangles disjoint from F joined to it by three edges. Write δ_F=12−t_F. Among the disjoint triangles with exactly two cross edges to F, the number for which one such edge uses x is **2δ_F**. For each of the two pairs {x,u}⊂F, there are twelve edges between the x- and u-neighbour colour classes outside F (a perfect matching by the SRG parameters). Exactly t_F of these have their triangle also incident by an edge to the remaining site of F. The others have the specified two crosses and are disjoint from F.

Take w in the root neighbourhood on direction j≠i, and the two far corners v,v' in B_ij that take w as their j-bit. If vv' is absent, let z be the cap of the edge wv. It is far: the only near neighbour of w is its partner, and that partner has its common neighbour with w already spent on x. Also z is not on an i-bit since the only other corner taking w and any i-bit is v'. Thus the triangle wvz has exactly two cross edges to F, namely wx and the edge from v to its i-bit. The other corner v' witnesses a different such triangle. Conversely, in every two-cross triangle of the preceding paragraph, w is its unique site adjacent to x and is a root neighbour off F. Its cross edge to F's other site comes from a far corner v: no root neighbour off i touches an i-bit. The third vertex lies outside B_ij, so the side from v to its fellow corner on w must be absent (uniqueness of the cap of wv). This is a bijection between the 2δ_F triangles and the **ends** of all missing sides agreeing in the other direction's bit. Summing over i, each missing side is assigned to exactly one direction. At every root,
```
 Σ_{F∋x} δ_F = sum over its 21 tiles of the number of missing sides.
```

## Exactly one missing side is impossible

Here is the short-field detail without assuming a Fano-free case. For each real tile B=B_ij and its nine-site set Z={x}∪(F_i∖{x})∪(F_j∖{x})∪B, take H=(3I−A)1_Z+1 (|Z|=9, hence sum zero and AH=−4H). At x its value is 0; it is also zero on all fourteen near sites. Each of the four near sites in Z has four neighbours in Z (x, its partner, two far corners); each other near site has exactly one, namely x. At a corner H=2−d_B and its squared norm, using (3I−A)²=7(3I−A)+2J, is 14(4−e_B), where e_B counts **all** internal edges (sides and diagonals). Here e(Z)=14+e_B. Thus e_B≤4. At e_B=4 the entire field vanishes, so every corner has internal degree two. If three sides are present, the unique way of completing their P₄ to a cycle is the fourth side; a diagonal cannot replace it.

If exactly three sides are present and e_B=3, H has squared norm fourteen, and both endpoints of the path have H=+1. Recall briefly the actual short-field geometry. An integral neutral square-fourteen field cannot have an entry ≥2 in absolute value: if h(p)≥2 the negative mass is ≥8 from Ah=−4h, and then ‖h‖²≥‖h‖₁≥16. Thus each sign has seven sites. On the positive shore the opposite degree is 4 plus the internal degree. Counting pairs of positive neighbours of the seven negatives gives at least 7·6=42, exactly the SRG upper bound 2·binom(7,2) on common neighbours of all positive pairs. Equality forces both shores independent, and for each pair of positives both common neighbours are negative. The path endpoints agree in one near bit (the missing fourth side), so have that near vertex as a common neighbour, where H=0. Contradiction. Each nongrid tile therefore loses **at least two** sides.

## Sum over all roots

Each grid appears in precisely nine root tiles. There are 99·21=2079 root tiles. Every triangle occurs at three roots and Σ_F t_F=2P. Hence
```
3(2772−2P) ≥ 2(2079−9G),     i.e.     P ≤ 693+3G.
```
Insert the [all-rank grid bounds](https://github.com/mxym/math/commit/9fc62e68e6f20a692c5e65906b454f9e655f739b): G≤130 always; G≤121 when there are no six-grid triangles. The displayed prism bound is strict whenever any nongrid tile has at most one side. It does not settle the graph's existence.

Run `python3 -I -B verify.py` for the exact small counts.
