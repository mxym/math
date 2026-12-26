# One common station for the entire native 123 shell on a rank-38 spread face

Zhang, Yongxian

Assume J=C222=4, U=C028/2−6S+E=0 and δ=C339−231−22J−S−E=0. S=C123−99 counts genuine ordinary-sum +11 native 123 fields; E counts those with exactly one internal edge in their negative six-point shore. This does **not** assume 016, 018, 024, 026 or 337 absent. There is a physical station p, the common center of a four-Hoffman spread, where **all S fields are +1**; every one has ordinary product 4 with **every** original-native Hoffman block, and there is no extreme −12 pair. The actual one-station 123, 028 and 339 populations are determined by S,E and one integer h. No transitivity assumption is made.

## The spread and all fields at its center

By the [native spread-price theorem](https://github.com/mxym/math/commit/9576853f8925f7dbff7505f3ec96993de83ea7c1), no two blocks meet in eight when U=0. A nonconcurrent one-intersection triangle gives a unit native 339 with three independent negatives, charged to δ. Thus the four blocks all meet in one station p and form its complete native spread, satisfying Σ H_i=1+d_p, where d_x=(3I−A)e_x. Their common missed sites are precisely the 14 neighbors of p. For an arbitrary genuine Y of ordinary sum +11 the four products Y·H_i lie in {−3,4,11}; summing gives 9+7Y(p), because Y·d_p=7Y(p)−2. If l and k count values −3 and 11, then l−k=1−Y(p).

For a Y with independent negative shore a low value gives W=H_i+Y, a native 339 with no negative edge and no negative double (the negative sites are original Y-negatives). It cannot occur when δ=0: the exhausted shell consists of 231 negative physical triangles, 22J negative-doubled H−d_x, and the S+E nontriangle 339 with a negative edge. Thus l=0; since Y≤1, this forces Y(p)=1 and k=0.

For an edged Y, let uv be its sole negative edge. Its unique native mate Z=−d_u−d_v−Y also has the edge uv. If any spread member H contains an endpoint, it contains exactly one by independence. Then (Y+Z)·H=1, because d_x·H=7H(x)−4. The only pair of allowed products summing to one is {−3,4}. The low field plus H gives a native 339 whose unique possible negative edge uv has been destroyed, and which has no negative double. Again impossible. Thus u,v are both common missed sites of the spread, i.e. in N(p). They are one of its seven physical matching edges; their unique common neighbor is p. Since (Y+Z)(p)=2 and Y,Z are unit, both equal +1 there. This proves the common station for all S fields.

If Y·H_i=11, then Z=H_i−Y has ordinary sum11, square23, is native and is genuine: if Z were a literal −d_x, then Y=H_i+d_x would exceed +1 at x. Since the whole genuine shell has value +1 at p, H_i(p)=Y(p)+Z(p)=2, impossible. Thus k=0 and l=0 for every Y. Also if Y·Z=−12 then H=Y+Z is an original native 22-coclique, impossible at p for the same reason.

## Complete actual station counts

Let h be the number of these S genuine fields for which p lies on a positive edge. The positive shore is a matching (one edge if unedged on its negative shore, two otherwise), so h counts fields, not edge ends. Entry labels use the ordinary-sum **positive** orientations for 123,222,339. At p:

    native 123: −3:1,  0:84,  +1:14+S.
    native 222: +1:4.
    native 339: −2:4, −1:7+h, 0:140, +1:168+S+E−h.
    native 028, including both signs: −1:4S−h, 0:4S−2E+2h, +1:4S−h.

All unspecified values have count zero. The 99 literal 123s are −d_x. The 231 physical triangles T contribute −D_T(p)=−1 seven times, +1 for the 14·6=84 triangles meeting N(p) but missing p, and zero on the other 140. In this count a triangle outside p cannot have two neighbors of p by λ=1. The four families of 22 doubled fields H−d_x (x∈H) contribute four −2 and 84 (+1). All remaining 339s are exactly the invertible transports Y−d_a−d_b on positive edges ab. As the positive shore of Y is a matching and Y(p)=1, p either is an endpoint of ab (output −1), or misses both endpoints (output +1). The two counts are h and S+E−h. This accounts for every 339, including any with one positive double located elsewhere.

For 028 use the [physical 028 transfer](../2026-12-21-last-six-native28-unit/README.md): with U=0 every neutral direction has a double. A positive double at q gives the unique decomposition X=d_q+Y with Y(q)=−1. The genuine Y count is S; a literal −d_x would give neutral cost 42 or 56 instead of 28 (or zero if x=q). Each original Y has exactly 6 negative sites for q. At p, q is distinct from p and X(p) is 0 if q∼p, else +1. The affine row at p gives 2+d_C(p) negative neighbors of p where d_C(p) is its positive degree 0 or 1. Thus summing yields 4S−h decompositions X(p)=+1. A 028 with two doubles has one of each sign. Both X and −X have positive-double decompositions and hence have nonnegative value at p, so they both vanish there. Therefore every counted +1 decomposition occurs just once in the full oriented raw shell (no orientation with only a negative double can have +1 at p). Symmetry yields as many −1s; subtracting from C028=12S−2E gives the zero count.

## Exact relation of product-9 and product-minus-five pairs

Write P₁,P₂ for the unordered distinct genuine 123 pairs with product nine whose unoriented difference has respectively one or two doubled coordinates; U=0 exhausts all differences. Let Q be the unordered product-minus-five count. Then

    P₁+2P₂ = 2Q−E.

Orient a difference A−B by a positive double at q (one choice for type one, two for type two). Then Z=A−B−d_q is native, has sum +11, norm 23 since (A−B)·d_q=14, and Z(q)=−1. It is not literal as that would write A−B as d_q−d_x of the wrong norm. Thus Z(p)=1, while (A−B)(p)=0 gives d_q(p)=−1, i.e. q∼p. Both A(p) and A(q) equal +1; B(q)=Z(q)=−1. The equality B+Z=A−d_q gives square 36 and B·Z=−5. Also A·Z=9. In particular B and Z are distinct.

Conversely, for B·Z=−5 let W=B+Z−d_p. It has ordinary sum 33, norm 39 since (B+Z)·d_p=10, and W(p)=−1. The negative-doubled fields never take −1 at p. If W=−D_{p,q,r} is a literal triangle, B+Z=−d_q−d_r and B,Z are the two mates on the negative edge qr (both are −1 on q,r). Conversely each mated pair contributes exactly this case, since its supporting edge has triangle cap p. The number of such unordered pairs is E/2. No above orientation can map to one: its generating A would be −d_q or −d_r, not genuine.

For every other W the unique negative edge containing p is pq, and W=A−d_p−d_q on the unique inverse edge transport. This determines q and A=B+Z+d_q. It has exactly two inverse marked orientations, (A,B,q) and (A,Z,q). Indeed B(q)=Z(q)=−1, so the two differences have a positive double at q; both give product 9 because d_q has product −9 with either B or Z. No third orientation is possible: any inverse pivot q' is adjacent to p, has B(q')=Z(q')=−1, hence W(q')=−1, so pq' must be the unique negative edge. Counting the orientations establishes the identity and does not declare different candidates from duplicate labels to be different pairs.

These are conditional necessary conditions, not a candidate construction or by themselves a contradiction. To compare with the standard positive-charge site atlas, negate the displayed 123,222,339 values and leave 028 symmetric.