# At most two real angle-ten triangles per three-cube shadow

Zhang, Yongxian

This refines [the true E10 triangle theorem](https://github.com/mxym/math/commit/90b90853414b8eacebf7b61d215bfb39829117a9). Fix an oriented physical three-cube shadow with its disjoint signed eight-site cubes z_1,z_2,z_3, sharing H=(A+4I)z_i. We prove at any rank that it supports at most two different triangles of actual norm-18 lines. Write D_3 for the number of actual norm-16 axes in such shadows, so there are D_3/3 shadow pairs up to sign. If T counts all angle-ten triangles, and W the number of true unoriented (16,20,36) boxes of norm-18 lines, then
```
3T <= min(2D_3, D_3+W).
```
In particular the 5D_3 endpoint-wedge cap in [the four-cycle-free theorem](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a) can be reduced accordingly. This does not eliminate a solitary triangle, a full marking face, or the graph.

**Physical tails are disjoint.** Write each real triangle as the fields z_i-t_s, s indexing the triangle, so (A+4I)t_s=H. By the triangle theorem, t_s has five entries of each sign outside all cubes. Its two blind stations, one of each sign, have no cube neighbors. Its four nonblind stations of each sign touch exactly one station of that same sign in each cube (H agrees there with t_s); they all see the opposite blind of their own tail. Inside the tail each nonblind has precisely two opposite nonblind neighbors and the opposite blind, and each blind sees all four opposite nonblinds and no opposite blind. No same-sign tail edges occur. H is ±1 on the three signed cubes themselves; elsewhere it is 0 or ±1 because each physical cube shore is a four-point set in which every pair already has two common neighbors in the cube, so an external point sees at most one of each sign.

Distinct triangles on the same shadow have disjoint *blind pairs*: fixing any two of the three cubes fixes their 016 difference and its unique unordered e=12 split; the actual 018 decompositions of this e=12 half-color use disjoint blind pairs by [the blind-root inverse](../2026-12-23-unrestricted-018-018-diff016-slots/README.md). Equivalently one may cite [the single-axis proof](https://github.com/mxym/math/commit/52a61b60a7573ebde14de78d80abff0748affd7e). A blind of one triangle cannot be a nonblind of another because H vanishes at the former and not the latter. Every remaining overlap has the same sign by H. Thus d=t_s.t_u is the nonnegative number of shared sites. Along each cube i the distinct roots z_i-t_s and z_i-t_u have product 8+d. The nonzero true difference t_s-t_u has squared norm 20-2d, hence d<=3 by the neutral minimum. If d=3 this difference is Fano, and each exterior vertex sees at most one point of either Fano shore (two points in the same Fano shore already have both common neighbors in its opposite shore). Every shared site is nonblind in both tails. In each it sees precisely three opposite tail sites. If l of those are common opposite sites, it therefore sees 3-l vertices of each shore of t_s-t_u. Height at most one forces l>=2. The bipartite set of three shared sites would have minimum degree at least two, impossible. If d=2 the two triples have corresponding product-ten edges between each of the three same-cube root pairs, producing a four-cycle using any two cubes. If d=1 their same-cube products are nine, [excluded](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d). Thus d=0: all actual tails of the shadow are disjoint.

**Blind graph.** Assume there are three tails, write b_s for the signed vector of its two blind sites, v_s=t_s-b_s, and split v_s=v_s^+-v_s^- and b_s=b_s^+-b_s^- into their nonnegative indicators. The six blinds are outside the support of any chosen two-cube difference 016, have no neighbor there, and hence belong to its actual blind forest (see [the zero-star forest theorem](../../unpublished-neighbor-sieve/n16-zero-star-forest.md)). Use each physical blind vertex only once.

For two different tails s,t consider edges between their two blind pairs. An edge does not have degree one at both ends in this bipartite subgraph. Indeed if u of s sees just the blind v of t, then (At_t)(u)=H(u)=0 forces at least one neighbor of u of sign opposite to v in t. It must be a nonblind, adjacent to v. The reverse argument at v, if it also had degree one, supplies another distinct common neighbor in s. This is impossible on the edge uv. Therefore a nonempty two-pair graph must be a two-edge star or a three-edge path: a disjoint matching is forbidden by the edge argument, and a four-cycle by the blind forest. Put J_st=b_s^T A b_t. A two-edge star gives zero signed edge sum, a three-edge path gives ±1, and two different three-edge paths would already put six edges on six vertices of a forest. Consequently sum_{s<t} J_st >= -1.

**A signed two-walk count.** For a physical station y let d_s=(Av_s)(y), a_s=(Ab_s)(y), and
```
p_s=(Av_s^+)(y)(Ab_s^-)(y)+(Av_s^-)(y)(Ab_s^+)(y),
P=sum_s p_s,   K=sum_{s<t} d_s d_t.
```
Let C be the 24 cube sites, U the 30 tail sites, and O the 45 remaining sites. At any station outside tail s, d_s=H(y)-a_s, and a_s lies in {-1,0,1}. If H=0 and a_s is nonzero, the blind of that sign is a neighbor and an opposite nonblind neighbor is necessary to balance, so p_s>=1. If H is nonzero, then H a_s>=0: a lone opposite blind neighbor would necessitate at least two nonblinds of the sign of H, both adjacent to the opposite blind, giving two common neighbors on an edge. Thus for y outside all tails, if H is nonzero all d_s have the same weak sign; if H=0 then p_s>=a_s^2, giving P+2K>=(sum_s a_s)^2. In particular sum_O(P+2K)>=0.

From A^2=12I-A+2J and the four edges from a blind to the opposite nonblinds, sum_all p_s=2(8-4)=8. Put I_st=v_s^T A b_t+b_s^T A v_t. Since t_s^T A t_t=t_s.H=8 for disjoint tails, v_s^T A v_t=8-I_st-J_st. The v_s are disjoint zero-sum vectors, so
```
sum_all P=24;     sum_all K=-24+sum I_st+sum J_st .
```
On C all a_s=0, d_s=H=±1, and P=0, hence sum_C K=72. On a site of v_s with sign epsilon=H, d_s=-2epsilon (the two opposite nonblind neighbors); on a site of b_s of sign epsilon, H=0 and d_s=-4epsilon. For the two other indices t,u, these give respectively
```
K=-3+epsilon(a_t+a_u)+a_t a_u   on supp(v_s),
K=4epsilon(a_t+a_u)+a_t a_u     on supp(b_s).
```
Write V=sum_{s} sum_{y in supp(t_s)} a_t(y)a_u(y), where t,u are the two other indices. Summing the last display over U gives -72+sum I_st+8 sum J_st+V. Therefore sum_O K=-24-7 sum J_st-V. On U one always has P+2a_t a_u>=0: when H is nonzero the two a's have the same weak sign, and when H=0 their two outside-tail bounds give p_t+p_u>=a_t^2+a_u^2. Thus sum_U P+2V>=0. Combining all counts gives
```
0 <= sum_O(P+2K) = -24-14 sum J_st - (sum_U P+2V) <= -10 ,
```
a contradiction.

**Actual pair inventory.** Each shadow with two triangles creates one actual norm-20 neutral difference r=t_s-t_u, perpendicular to all differences between two of its cubes. For each of the three unordered pairs i,j of cubes, the four actual 018 lines z_i-t_s,z_j-t_s,z_i-t_u,z_j-t_u yield a (16,20,36) box: the 016 step is z_i-z_j, the 020 step is r, and their perpendicular axis is the sum of a diagonal pair of fields of squared norm 36. The four lines are its half-sums. These are three distinct boxes. Conversely from such a box one reads the two product-ten edges along its 016 direction. If both are the edges of contributing triangles, each extends uniquely by the three-cube rigidity theorem and thus recovers the two triangles. No box is charged twice, even between different shadows. The bound now follows by counting the first triangle in each shadow once and the possible second one at cost three boxes.

The adjacent script tests every local signed blind imbalance and both station expansions by exact integers, enumerates every graph on the three blind-pairs under the two named necessary rules, and checks the global signed costs. It is not a search over unseen points of an SRG.
