# Three of the six actual A–B shapes are impossible

Zhang, Yongxian

Stay on the [two surviving t=3 common-center geometries](https://github.com/mxym/math/commit/a115fb459df02bade715f3b647eb2165697467ba). We exclude **three of six** possible shapes of the common nine vertices A∪B, uniformly for both physical axes by a single-sided test on all 5,196 sign-support boards. In particular **there is no +1 of H in A**. The two large parameter geometries remain open, as does the selected rank-42 endpoint. This is not nonexistence of the whole graph.

## The six small shapes

Write A={a,b,c}, where ab is the common positive matching edge and c is the [real fork](https://github.com/mxym/math/commit/1034c8f4010e9960315d9ffe1b5d67dd1b96a7ee). Its two distinct mates are i∈X and j∈U. At each vertex u∈A we have H_u=3−deg_B(u) and H_c=−1. Thus c sees four B sites. In the no-optional geometry the three B-degrees total ten, H_a+H_b=0 and each value is −1,0,1. Up to interchanging a,b the degrees are (3,3,4) or (4,2,4). In the both-optional geometry the degrees total eleven and H≤0 on A, giving (4,3,4) up to the same symmetry.

Each B vertex has a mask in {0,...,7}, with bits 1,2,4 for adjacency to a,b,c. Sort the six masks, minimizing the tuple under exchange of a and b. The real edge ab has its unique triangle cap simultaneously in Q_q and Q_w, hence in B; exactly one mask contains both a and b. The pairs ac and bc are nonedges with at most two shared B neighbors each. These conditions alone give six types: the three (3,3,4) types are **035566, 124567, 134566**; the two (4,2,4) types are **114567, 134556**; the unique (4,3,4) type is **135566**. Leading zero in 035566 is a site adjacent to none of A, not an omitted entry.

## A single forced common neighbor on each side

In each of **114567, 134556, 134566**, there is a **unique** B site u of mask 4, so u~c. On *every* possible q-side template of each respective shape, u is adjacent to the q-positive fork mate i. On the w side the same one-board statement forces u~j. The two different vertices i and j would be common neighbors of the adjacent pair c,u, contradicting λ=1. There is no search over pairs of templates or numerically estimated angle here.

The universal single-sided adjacency is an exact application of the [full 5,196 two-edge support classification](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe). Try both signs of **all** 5,196; this proof does **not** rely on first removing the 759 subsequently excluded boards. Choose either of the two positive edges as ab, either endpoint of the other edge as c and its mate as i. Choose the fifth Y-site y from the seven negative isolates; the other six form B. Every matched Y-endpoint sees a single A site and the two ends of its edge see different A sites. The isolated y sees zero or one A site, always misses c, and sees i by the double-center 448 result. If H has a positive site in A, it sees y (and the corresponding argument applies to v). For each exclusive positive site u′ its opposite-axis height is its B-degree plus the optional landing indicator. These eight heights must be one or two, sum to 17−3=14, and dominate the site's A-degree. In the optional case the landing is an unmatched X site adjacent to y. We count a template once if at least one landing is possible, not once per landing; neither the count nor the result asserts that the template extends.

| optional edges | common B masks | oriented one-side templates | with i adjacent to the unique mask-4 vertex |
|---|---|---:|---:|
| absent | 035566 | 375 | no mask 4 |
| absent | 114567 | 315 | **315** |
| absent | 124567 | 907 | 770 |
| absent | 134556 | 131 | **131** |
| absent | 134566 | 567 | **567** |
| present | 135566 | 576 | no mask 4 |

In the surviving 124567 type, at most one of the two actual templates may be one of the 770 with this adjacency: at least one must come from the other **137**. In particular, both (4,2,4) shapes are entirely gone. In either surviving parameter geometry H is nonpositive on A. The no-optional geometry now has precisely five H-positive exterior sites, four in N(x) and a unique further one outside N(x); that further site has to neighbor both y,v. The both-optional geometry has exactly the four near ones. These last deductions use the [238 count](https://github.com/mxym/math/commit/da35e1a32e5b0b8e06697900c46e8a29bcf2d36d) and [448 equality](https://github.com/mxym/math/commit/8a1cf2a5d19e542d66fad6b08ee9d502b16d7576).

Run `python3 -I -B verify.py OUT`, using the two hash-pinned compact enumeration files in OUT from the 5,196-board proof. This scan uses only the Python standard library and the two actual input tables, no external solver.
