# Point divisibility and a true nonstation-123 demand near the 1,103-prism endpoint

Zhang, Yongxian

Use the [station-generated pair fields](https://github.com/mxym/math/commit/5341d7aa82d463c85492ef526b1b68d51e97ff08) on an arbitrary hypothetical SRG(99,14,1,2). Write P for its number of unordered six-point prisms, kᵢⱼ=(‖fᵢⱼ‖²−23)/14, K=Σ_{i<j}kᵢⱼ=162162−147P. At P=1103 at least 93 of the 99 sites have *every* incident pair at cost 23. At least **540 distinct physical graph edges** must then be carried by a nonstation pair field at cost 23. If U and V count the distinct actual unit and nonunit nonstation fields carrying these edges, then
```
2U+3V ≥ 540 .
```
There must be at least **180 distinct nonstation pair fields**, or **270 if the graph has no Fano field**. We count charge −1 fields once (negate for charge +1). These are restrictions on this extremal prism case, not a claim about every 123 inventory or a whole-rank exclusion.

## Divisibility and the physical triangle deficit

With the notation of the preceding proof let Bᵢ be the real symmetric operator obtained by contracting T with the single vector yᵢ. Two applications of the stationary tight-frame identity give Σⱼ‖fᵢⱼ‖²=49‖Bᵢ‖²+121. Its diagonal field has cost 23, so
```
Lᵢ=Σ_{j≠i}kᵢⱼ = (7/2)(‖Bᵢ‖²−44).
```
Nine times ‖Bᵢ‖² is an integer directly: Bᵢ=Σ_C z_C(i)x_C x_Cᵀ, all 3z_C(i) integral and all x_C·x_D integral. Thus 7 divides 18Lᵢ and divides Lᵢ. At P=1103, Σ Lᵢ=42 so at most six sites have Lᵢ>0.

Let t_F be the number of triangles connected to the triangle F by three cross edges, and δ_F=12−t_F. The three cross-colour matchings on the twelve sites of each colour in the 36-neighbour graph of F show that t_F is a permutation's number of fixed points, so δ_F≠1. More generally 0≤δ_F≤12, and Σδ_F=2772−2P. On any edge ij of F the field f=fᵢⱼ takes values 1,1,9−t_F at the three sites. The raw triangle field D_F=(3I−A)1_F has square 39 and sum −33, so
```
‖f−D_F‖²=14(kᵢⱼ+t_F)−80.
```
Here f·D_F=7Σ_F f−6 since Af=−4f+2·1. The integral field f−D_F has coordinate sum 44, whence squared norm at least 44. Therefore kᵢⱼ≥max(0,δ_F−3). In particular Σ(δ_F−3)₊ ≤ floor(K/3). The number b of triangles with δ_F>0 is at least ceil((2772−2P−floor(K/3))/3). Every one of the 3b edges has a nonstation pair field unless it is long: a station at cost 23 would be the negative station of the unique triangle cap, which forces t_F=12. Consequently at least **3b−K** distinct edges have nonstation cost-23 fields. At P=1103 one gets b≥187 and at least 540 such edges.

## How many edges can one cost-23 field carry?

An edge carrying the field f has both endpoints of value +1. An integral f of sum eleven and cost 23 has no coordinate ≥2: at such a site the total negative mass is at least six by Af=−4f+2. Then its total absolute mass is at least 23, and its squared norm is strictly larger because that coordinate is nonunit. If nⱼ counts negative entries −j, the cost surplus is n₁+3n₂+6n₃=6. A −3 at z forces f=−d_z, since its product with d_z is 7f_z−2=−23. Two −2 sites would see at least ten positive units each, among only fifteen positives, and hence share at least five common neighbours, impossible. The nonstation alternatives are exactly the following necessary shapes.

* **Unit case:** there are 17 positive and 6 negative sites. Let a,b be the internal edge counts of those two shores. Comparing signed degrees gives a=b+1. Over positive sites p count pairs of their negative neighbours. Each p sees 2+d_pos(p) negatives, so the count is at least 17+4a. The total common-neighbour budget on all unordered negative pairs is 30−b. It follows that 5b≤9, so a≤2. No assumption that these edges actually arise as pair fields is needed.
* **Nonunit case:** there is a single −2 at z, three other −1 sites, and sixteen +1s. The true field v=f+d_z is neutral of square 14, and z is positive on it. The seven positive and seven negative sites of v have independent shores, opposite degree four, and any two positives use all their common neighbours on the negative shore. This is the [short-shore count](https://github.com/mxym/math/commit/22f5b7e18ad69dbf6efa9cd84691fff4213bdc05). The positives of f consist of the six other positives of v plus the ten neutral neighbours of z. These two groups are anticomplete: a positive of v other than z has no common neighbour with z of v-value zero. In N(z), a perfect matching of seven edges, the four v-negative neighbours cannot be paired with one another. The ten neutral sites therefore span exactly three edges. The six outside positives are independent. Hence f can carry at most three edges; without an actual Fano no such field exists.

This proves the stated demand. At other P the same certificate gives 2U+3V ≥ max(0,3b−K) with b as above.

## Incident t=12 triangles are forced to make a grid

There are at most five triangles F with t_F=12 through any actual vertex x. Such F has no disjoint triangle with exactly two cross edges (a₂=36−3t_F). Take any two different directions i,j through x, and a physical far corner u in the tile Bᵢⱼ. It sees near endpoint w in direction i and one endpoint in j. The edge wu has a unique cap u', necessarily another far site on direction i: in N(x) the only neighbour of w is its partner, whose edge to w is already capped by x. The two near neighbours of a far site cannot be the i-matched pair: their unique triangle cap is already x. If tⱼ=12, that other direction must equal j: otherwise the triangle wuu' has exactly two cross edges to the j-triangle, one from x to w and the other to u. Hence each of the two i-bit pairs in Bᵢⱼ is adjacent. Interchanging i,j gives the other two pairs when tᵢ=12 too, producing the actual four-corner square and hence a grid. Six such t=12 directions would force at least five grids on each, thus make all six full (g∈{0,1,2,3,4,6}), contrary to the [at-most-two-grid-full directions per site theorem](https://github.com/mxym/math/commit/15837db6b27a30ab3a32a778c5c2e1374e9c8da3). Do not confuse t=12 with g=6 in the converse direction.

Replay the handful of integer counts with `python3 -I -B verify.py`.
