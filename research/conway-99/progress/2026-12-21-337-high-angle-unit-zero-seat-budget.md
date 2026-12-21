# Zero-height near seats are limited in high-angle unit differences of rooted 337s

Zhang, Yongxian

Work in an SRG(99,14,1,2) with no true026, so both common neighbors of the two positives in every genuine337 are negative. Consider two true337s b,b′ with the same closed-star seed (p,O) and physical product q in {17,...,23}, and assume their difference F=b−b′ is signed-unit. Neither independence of the two F shores nor a common maximal extension is required. A zero-height seat is an old near-zero vertex of O which misses the support of F.

**Conclusions.** If the two fields have the same positive pair, at most two seats of O have F-height zero. If the second positive roots are distinct, at most two have height zero for q=19,...,23, and at most three for q=17,18. This excludes prescribed local support patterns, not an entire angle or the nonunit-difference case.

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

Take a subset T of ℓ zero-height O seats, where ℓ is 3 or 4, and use c=g−D_T−d_p, with D_T=Σ_{t∈T}d_t. The O seats are pairwise nonadjacent by no026. Therefore ||D_T||²=23ℓ+2ℓ(ℓ−1), and when D_T is removed the p-entry becomes ℓ−1. Using the station product rule x·d_t=7x_t+2·charge(x), the two cases give:
```
 ℓ    charge(c)     norm(c)                       c(p)    b·c=b′·c
 3      k−11      2k²−41k+205+14δ−14e             −1      2k+7δ−40
 4      k−12      2k²−45k+230+14δ−14e              0      2k+7δ−46
```
For the angle equality, F·h=k and F is orthogonal to the stations of p,T. At distinct old second positives u∈S and v∈R, c_u=1−d_S(u) and c_v=1−d_R(v), each at least 1−e. If u is the shared second positive, c_u=2−height_F(u); p and u are nonadjacent, the two common neighbors lie in the p-star and hence are outside F, so height_F(u)≤6 and c_u≥−4.

## Volume bound

Let M=N_b∪N_{b′}, of size k+35−δ. Write P=Σ c⁺, a=charge(c) and t=||c||². The number of negative sites of c satisfies
```
         |N_c| ≥ 2P+(33a−t)/2 .
```
Indeed its total negative magnitude is P+11a, and every unit of negative magnitude in excess of one per occupied site costs at least two in t−2P−11a. Summing the two old negative-shore identities gives a bound on the negative magnitude within their union:
```
  Σ_{x∈M} c_x⁻ ≤ 2P−2Σ_{x∈P_b∪P_{b′}} c_x⁺−c(P_b)−c(P_{b′})+2 b·c .
```
This holds because the distinct old positive sites are outside M (when δ=1 the unit difference forces each second root to be zero in the other field). The overlap |M∩N_c| is at most this negative magnitude.

For shared positive pairs (δ=0), use ℓ=3. Bounding the positive mass on the old roots from below by c_u⁺ gives
```
   |M∪N_c| ≥ −k²+34k−171+7e+2c_u⁺+2c_u .
```
For every k=14,...,20 this is at least 101, since c_u≥−4 and e≥0. Hence the three-seat case is ruled out.

For distinct second positives (δ=1), the same three-seat bound becomes
```
   |M∪N_c| ≥ −k²+34k−191+5e+2(c_u⁺+c_v⁺).
```
At k=16,17,18 it is at least 101: if e=0 both root values are +1, and otherwise 5e≥5. At k=19,20 instead use ℓ=4, which already gives the lower bound −k²+36k−206+5e, exceeding 99. These exhaust the stated q=17,...,21 conclusions.

## The two remaining distinct-root angles

For q=23, k=14 and ℓ=3, c has charge three and norm 37−14e. If e>0 the cost is below 33. Otherwise c is true337: Σ c_x(c_x+1)=4 rules out a positive double, and moving a negative double up gives the pure nonpositive charge-four shell of norm44 while making that site positive. Its positives are exactly u,v, and c(p)=−1. The table gives b·c=−5. But b and c have a shared positive u, a +/− contact at p, and v is zero in b (unit difference). Their product is therefore the number of shared negatives, contradicting −5.

For q=22, k=15 and ℓ=3, c has charge four and norm 54−14e, so e>0 is below 44. If e=0, u,v are positive singles and p is negative. No positive double is possible: moving it down gives charge three norm33, necessarily nonpositive, although both u,v remain positive (off the moved site the shift only increases coordinates). There are at most five positive singles because t−11a=10. Both old products are −3 and c(p) cancels the old common positive u or v in each product. Thus all three additional positive sites must lie in both old negative shores, and c shares no negative with either. The five positive singles use all the excess, forcing c to be unit with 49 negatives. The original negative union has 49 sites, disjoint from these 49, and u,v are outside both sets, totaling 100. This rules out ℓ=3 and completes the result.

