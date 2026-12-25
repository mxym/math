# Exact incidence injections for every equitable 33-set: station, edge and triangle stocks

Zhang, Yongxian

Let A be the adjacency matrix of SRG(99,14,1,2). Write d_x=(3I−A)e_x, D_B=Σ_{x∈B}d_x. A genuine 333 t=−1_T is the negative indicator of a 33-set inducing a union of cycles, with six neighbors in T at every outside vertex; write τ(T) for its number of triangle components. We count genuine integer fields in the same graph lattice, where charge a means Σg=−11a and Ag=−4g−2a·1; adding/subtracting station fields and the allowed integral 1-shift are the same operations as in the [triangle reflection](https://github.com/mxym/math/commit/2e89b77bed9ef0f02262ee49d9d0bbd517bb3a2a) and prior native shell arguments. No prescribed positive or negative marking is needed for the combinatorial injections. Let N be the total number of such T, and U=Σ_T τ(T). Different charge/square bins are not added together as if they were the same stock.

**Necessary inequalities for full field stocks:**
```
G244 ≥ 66N,                    G347 ≥ 33N−3U,
G361 ≥ 165N+3U,                G375 ≥ 33N−U,
G454 ≥ 66N−3U.
```
At N=412 the first bound is 27,192. Applying the [selected-face triangle bound](../2026-12-24-rank42-333-triangle-reflection) 4U≤10N+3696 gives U≤1954, hence G347≥7734, G361≥67980, G375≥11642 and G454≥21330. These are lower bounds on actual fields; shell totals can be much larger. They do not eliminate H=0 or the 412 endpoint.

## Triangle entries have unique inverse images as long as the triangle is not contained

For a graph triangle F let L_F be its 36 immediate exterior neighbors; R_F is the other 60 vertices. Each point of L_F sees only one point of F, since each edge has only one common neighbor. D_F is +1 on F, −1 on L_F, 0 on R_F. Set
```
g=−1−D_F−t,                 l=|F∩T|.
```
This genuine charge-three field equals −2 on F minus T, −1 on F∩T, +1 on L_F∩T, zero on L_F minus T, and is −1 or 0 on R_F according as the point is outside or inside T. There are 18−6l elements of T in L_F (sum T-neighbors over F, subtract the internal incidences), so its square is 75−14l.

* l=0: the three −2 sites are exactly F.
* l=1: the two −2 sites are adjacent; the unique common neighbor completes F.
* l=2: the unique −2 site z is outside T. Its neighbors in F are −1, all its other neighbors belong to L_F, where the field is 0 or +1. Thus **the only two negative neighbors of z** are precisely the other two points of F.
* In each of these cases recover the original T from t=−1−D_F−g. In particular each (F,T) event consumes a different field **over the whole graph**, not merely at the fixed F. At l=3 this is the complementary-mark involution; we do *not* count it injectively across different F.

Each T has 33 internal edges and 7·33 vertex/triangle incidences. Its numbers of graph triangles at l=3,2,1,0 are therefore τ, 33−3τ, 165+3τ, 33−τ. Summing the injections gives the stated 347/361/375 bounds.

## Two station injections; two populations in the same 454 bin

For every p outside T, t−d_p has charge two, square 44 and a unique −3 at p, so all 66N such fields are distinct. For p inside T, t+d_p has charge four, square 54 and a unique +2 at p. These 33N fields are also distinct.

For any internal edge xy of T set
```
g_e=−1−d_x−d_y−t.
```
This genuine charge-four square-54 field has exactly two −2 entries, at x,y: the pair (x,y) and then T are uniquely recovered. Write z for their unique common neighbor. The field has +2 only if z is in T, and then only at z; otherwise it has **no** +2. Indeed D_{xy} is 2 at x,y, −2 at z, −1 at the points adjacent to just one of x,y, and zero elsewhere. Thus all 33N−3U nontriangle-edge images without +2 are disjoint from the entire set of the 33N station images above. In the triangle case the images really do coincide: if F=xyz lies in T and t'=−1−D_F−t, then g_e=t'+d_z. No triangle overlap was counted twice.

## The exact angles for the rank-42 extra-123 application

Use the [unique extra-123 marking](https://github.com/mxym/math/commit/8321a8f200f2453bfaaf3400481119fe377cbff0): i(g)=(s·g−2a)/7, j=i(t), s_B=Σ_{v∈B}s_v. Let P be the six positive sites of s, x=|T∩P|, k(g)=Σ_P g, and k_B=Σ_P D_B. Every individual event goes to the following exact bin:
```
station outside   t−d_p          (i,k)=(j−s_p,      −x−k_{p})
station inside    t+d_p          (i,k)=(j+s_p,      −x+k_{p})
triangle l<3      −1−D_F−t       (i,k)=(−1−s_F−j,   x−6−k_F)
edge inside       −1−D_e−t       (i,k)=(−1−s_e−j,   x−6−k_e)
```
The same formula at l=3 gives the partner mark j'=−1−s_F−j, x'=6+k_F−x. This can be used even when there is no high mark. Totals alone do not prove a contradiction: the refinement concerns which bins can pay.

Run `python3 -I -B verify.py` (standard library) for the local coordinate, degree, cost/charge, incidence and endpoint arithmetic. Unique recovery is from the explicit signs above, not an enumeration of putative 99-graphs.

