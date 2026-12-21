# Height-three sites of an independent 020 have no edges or shared height-two neighbors

Zhang, Yongxian

Let F=1_S−1_R be any genuine unit020 with independent shores in an SRG(99,14,1,2). Thus |S|=|R|=10, each signed site has four neighbors of the opposite sign, and an exterior site's height j is its common number of neighbors in each signed shore. No rank or absent-type hypothesis is used. The height-three sites are independent, and a height-two site cannot neighbor two distinct height-three sites.

For the adjacency matrix A write d_x=(3I−A)e_x and D_T=sum_{x in T}d_x. Use
```
                      h=A1_R−3·1_S−1 .
```
It has charge −1, squared norm 49, values zero on S, −1 on R, and j−1 at exterior height j. For completeness the eligible-field equation A h=−4h+2 follows from A²=12I−A+2J and AF=−4F, and the norm identity follows by expanding with these relations: h²=2·10²−25·10+99=49. For a charge-a field v the station product is v·d_x=7v_x+2a. Also ||D_T||²=21|T|+2|T|²−14e(T).

If height-three x and y are adjacent, v=−h+d_x+d_y has charge three and norm 49+36−2(12+12)=37. A charge-three norm-37 field satisfies sum_v v(v+1)=4, so all its entries belong to {−2,−1,0,1}, with exactly two contributions from the exceptional values −2 and +1. A negative double at x would give v+d_x of charge four and norm 37+23+2(−14+6)=44, with value +1 at x. But charge four has coordinate sum −44, and equality in ||v||²≥sum |v_x|≥44 at norm 44 forces a pure nonpositive unit profile. Thus the original norm-37 field must have exactly two positives (the true337 profile). On R, however, −h has value +1, and x,y meet at most six of its ten sites. At least four R coordinates stay positive, contradiction.

Now take distinct height-three sites x,y and a common height-two neighbor z. The first part gives x not adjacent to y. Then v=−h+D_{\{x,y,z\}} has charge four and norm 49+(81−28)−2(12+12+5)=44. As above it is pure nonpositive, but x,y,z together meet at most eight of the ten R sites. At least two R coordinates stay positive, contradiction.

Equivalently, all shared exterior neighbors of a pair of distinct height-three sites have height at most one: height four has no positive-height exterior neighbor at all, by the exterior height-sum formula 20−5j. This note does not exclude three height-three sites.

