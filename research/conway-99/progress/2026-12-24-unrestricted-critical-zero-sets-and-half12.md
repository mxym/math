# The actual four-zero-neighbor cover and the cost-24 inverse

Work in the positive-pair unit-direction receipt framework of 3274c5e3 and ef32b99d, with D the same-sign-degree-at-least-three signed sites of δ. A signed site x of same-sign degree a has exactly 4+2a signed neighbors (a of its sign and 4+a opposite). Thus one degree-four site has exactly two zero neighbors, and BOTH must be the two positive roots: just **one** such site suffices to force P completely. Larger same-sign degree was already impossible.

Assume all D sites have same-sign degree three. Their actual zero-neighbor sets C_x each have exactly FOUR members. Each possible P must meet each C_x, and any two C_x intersect in at most two sites. For d=1 this forces a root in a specified four-set. For d=2, with i the intersection size, every possible P either uses a member of that intersection or chooses one of each of two disjoint differences of size 4−i, at most (4−i)² nonintersection pairs.

For d≥3 there is at most one universal root z in all the C_x (two possible universal roots would have ≥3 common neighbors). If there is no universal root, there are at most **12** unordered covering pairs in total, irrespective of the ambient 99-site universe. Indeed a subfamily of at most four of the sets already has empty intersection: start with two, and for each of their ≤2 intersection sites choose one set missing it. If some three sets have empty intersection (including the case some two already do), fix such a triple C_1,C_2,C_3. Let a_i be the number of members of the other two sets, all missing C_i; each a_i≤2. The size of the portion exclusive to C_i is 4−a_j−a_k. Since any pair covering three sets with empty total intersection must use a double-cover member, the exact number of ways on this triple is

    Σ_{i<j}a_i a_j+Σ_i a_i(4−a_j−a_k)=4Σ_i a_i−Σ_{i<j}a_i a_j ≤12.

The last expression is nondecreasing in each a_i in the range 0..2. Otherwise a minimal obstruction has size four. Its four triple intersections contain distinct sites, since all four have empty intersection. Those witnesses fill each inner pairwise intersection to its cap of two, so the triple witnesses are unique and any additional site occurs in at most one of the four sets. Each four-set has only one free singleton choice beyond its three triple witnesses. A cover can use two triple witnesses (≤6 possibilities), or a triple witness plus the single extra member from the set it misses (≤4 possibilities). Total ≤10 there. Additional D can only delete pairs.

If a unique universal root z exists, remove it from all four-sets. The remaining sets have size three and their pairwise intersections have size ≤1. Their total intersection is empty because d≥3. An empty-intersection subfamily of at most three follows by the same argument (add a third constraint if two were disjoint). The preceding formula now gives at most 3Σa_i−Σ_{i<j}a_i a_j≤6 with a_i≤1. Hence every pair either contains the actual z or is one of at most six exceptions. At d≥5 there are NO exceptions, by the earlier five-neighbor lemma. The unique-root restriction and these exceptional-pair counts concern geometric candidates only.

**Cost 24 in the same-P short forest.** For true δ with r=12, consider m selected same-P r=12 edges of that direction, b_i−c_i=δ, and write K_i for their 23 common zero-δ negatives. Distinct edges have t_ij=37−b_i·b_j≥12. For nonadjacent P={p,q}, let j_p,j_q∈0..4 be the equal numbers of positive and negative δ-neighbors of the two roots. Let H∈0..2 count their common zero-δ neighbors, and d∈0..mH sum K occupancy there. The four pieces of the zero-δ domain excluding P have sizes

    H, 14−2j_p−H, 14−2j_q−H, 69−2r+2(j_p+j_q)+H,

and K occupancies

    d, m(10−j_p)−d, m(10−j_q)−d, m(15−r+j_p+j_q)+d.

Use J(s,n)=the exact minimum sum of squares of n occupancies with sum s (infeasible if s outside 0..mn, J(0,0)=0). For m=7 the maximum of (23m²−ΣJ)/2−12C(m,2) over the displayed integer ranges is 1, attained at (2,2,2,14). Thus Σ(t_ij−12)≤1. The six-dimensional neutral Gram modulo seven for b_i−3d_p has diagonal 5 and off-diagonal −(t_ij−12). At most one weight-one edge, along with singletons, gives a nonsingular rank-seven Gram (the edge determinant is 24), impossible. Hence the r12 tariff is **at most six per actual (δ,P)** as opposed to one at r≥13. For adjacent P the earlier bound r+t≤18 already gives one. These are not a tally of how many cost-24 directions actually exist.

The finite integer maximum in the cost-24 argument was independently reproduced by direct enumeration of all four stated integer ranges.
