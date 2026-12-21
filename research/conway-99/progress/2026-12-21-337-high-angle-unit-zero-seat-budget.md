# Zero-height near seats are limited in high-angle unit differences of rooted 337s

Zhang, Yongxian

**Shorter and stronger follow-up.** The [three-seat projection theorem](2026-12-21-337-three-zero-seat-projection.md) uses direct counting of far common negatives, yielding sharper zero-seat thresholds for a physical seed and, under its shell absences, full injectivity on three specified rows. The station-budget calculation here gives an alternative inequality; the results are not additive exclusions.

Work in an SRG(99,14,1,2) with no true026, so both common neighbors of the two positives in every genuine337 are negative. Consider two true337s b,b′ with the same closed-star seed (p,O) and physical product q between 14 and 23, and assume their difference F=b−b′ is signed-unit. Neither independence of the two F shores nor a common maximal extension is required. A zero-height seat is an old near-zero vertex of O which misses the support of F.

**Conclusions.** For q=15,...,23 at most two seats of O have F-height zero, whether or not the two fields have the same positive pair. The same conclusion holds for q=14 when the positive pair is shared. This excludes prescribed local support patterns, not an entire angle or the nonunit-difference case.

## One norm identity for all cases

Put F=1_S−1_R, k=|S|=|R|=37−q. Write δ=0 for equal positive pairs and δ=1 otherwise. The F shores have the same internal edge count e (the cross-edge count is 4k+2e by summing the eigen-equation on either shore). Let d_x=3e_x−1_{N(x)} be a station. The field
```
                h=A1_R−3·1_S−1
```
has charge 9−k and norm 2k²−25k+99−14e. Indeed ||A1_R||²=12k−2e+2k² from A²=12I−A+2J, while the signed crossing contributes −6(4k+2e). Here b(S)=δ, b(R)=−k+δ, hence b·h=33−2k−7δ. Also F vanishes on the closed star at p, so h_p=−1 and h·d_p=11−2k. It follows that
```
      g=b−h−d_p:    charge k−7,  norm 2k²−25k+89+14δ−14e.
```
At p this has value −1; at every zero-height O seat it has value +2.

Suppose there are three zero-height O seats, and let T be their triple. Use c=g−D_T−d_p, with D_T=Σ_{t∈T}d_t. The O seats are pairwise nonadjacent by no026; thus ||D_T||²=81. On subtracting D_T the p-entry becomes +2. The station product rule x·d_t=7x_t+2·charge(x) then gives
```
    charge(c)=k−11,      ||c||²=2k²−41k+205+14δ−14e,
    c(p)=−1,             b·c=b′·c=2k+7δ−40.
```
For the angle equality, F·h=k and F is orthogonal to the stations of p,T. Also c vanishes at every t∈T (2−3+1), and T misses the original negative union. At distinct old second positives u∈S and v∈R, c_u=1−d_S(u) and c_v=1−d_R(v), each at least 1−e. If u is the shared second positive, c_u=2−height_F(u); p and u are nonadjacent, the two common neighbors lie in the p-star and hence are outside F, so height_F(u)≤6 and c_u≥−4.

## Volume bound, including the near-seat correction

Let M=N_b∪N_{b′}, of size k+35−δ, and W=N_b∩N_{b′}. Let P=Σ c⁺, a=charge(c), t=||c||², and N_c the negative sites of c. Then
```
   |N_c| = 2P+(33a−t)/2 + (1/2) Σ_{c_x>0} c_x(c_x−1)
                          + (1/2) Σ_{ν=−c_x>0} (ν−1)(ν−2).
```
Its total negative magnitude is P+11a. Expand t−2P−11a as Σ_x |c_x|(|c_x|−1) and remove twice the excess of the total negative magnitude over its occupied-site count. Both remaining terms in the displayed equality are nonnegative. At a negative coordinate of magnitude m≥3 the latter sum has the term (m−1)(m−2)/2.

Summing the two old negative-shore identities bounds the negative mass in their union by
```
  Σ_{x∈M} c_x⁻ ≤ 2P−2Σ_{x∈P_b∪P_{b′}} c_x⁺−c(P_b)−c(P_{b′})+2 b·c−Σ_{x∈W}c_x⁻ .
```
Indeed the two negative-shore masses double-count exactly their common part, and each positive mass is bounded after subtracting every old positive vertex. The old positive sites are outside M by the unit-difference assumption. The number of negative sites within M is at most this mass, with a further allowance for any negative magnitudes in M beyond one per site.

Let s be the single fourth O seat and H its F-height; let Y=N(p)\O be the ten old negative seats, all in W. At y∈Y, c_y=2−height_F(y)+1_{y is a mate of a seat in T}. The three distinct link mates are all in Y. Since p is height zero, the A² identity gives height sum 2k over its neighbors. Thus Σ_Y height_F=2k−H and
```
   Σ_Y c⁻ ≥ L=2k−23−H .
```
This strengthens the mass bound by L from the negative mass double-counted on W. Separately, replacing negative mass by number of sites within M saves at least L−10 more, since Y has only ten sites. Finally c_s=3−H. If H≥6, the excess in the whole-support negative-site bound at this coordinate saves another (H−4)(H−5)/2. These are three distinct corrections: the repeated mass on W, the excess of mass over sites within M, and the excess of squared magnitude over the mass-to-site estimate on the whole support. Since −2H plus this allowance (taken as zero for H≤5) has integer minimum −11, at H=6,7, their total improvement over the crude bounds is at least 4k−67. In addition, the three sites of T are c-zero and outside M, so any bound on |M∪N_c| must leave at least three places unused.

For equal positive pairs (δ=0), the crude union bound (before those corrections) is
```
     |M∪N_c| ≥ −k²+34k−171+7e+2c_u⁺+2c_u .
```
At k=14 it already exceeds 99, since c_u≥−4. For k=15,...,23 add the improvement and the reserved places. The resulting necessary total is at least −k²+38k−243, whose minimum on the stated range is 102.

For distinct positive pairs (δ=1), the crude bound is
```
      |M∪N_c| ≥ −k²+34k−191+5e+2(c_u⁺+c_v⁺).
```
At k=15 it is already at least 98 (when e=0 both root values are +1; otherwise 5e≥5 in place of their contribution), and the three reserved places suffice. Alternatively, k=15 gives charge four and norm 54−14e; thus e=0, and no positive double can shift down to the pure nonpositive charge-three norm33 shell while u,v remain positive. All five allowable positive singles must then be used, with the three others in the common old negative set to give the two inner products −3. This gives 49 new negatives disjoint from the 49 old negatives, with u,v outside both sets. For k=16,...,22 use the corrected bound: it implies a necessary total of at least −k²+38k−251, which is at least 101 on that range.

## Remaining angle 23 with distinct second roots

Here k=14, so c has charge three and squared norm 37−14e. If e>0 the cost falls below 33. Otherwise c is true337: Σ c_x(c_x+1)=4 rules out a positive double, and moving a negative double up gives the pure nonpositive charge-four shell of norm44 while making that site positive. Its positives are exactly u,v and c(p)=−1. The table gives b·c=−5. But b and c have a shared positive u, opposite signs at p, and v is zero in b (unit difference). Their product is therefore exactly their number of shared negatives. This contradiction completes the result.

