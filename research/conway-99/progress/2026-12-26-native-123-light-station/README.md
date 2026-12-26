# A nonorthogonal native 123 uses a station of 016-degree exactly two or four

Zhang, Yongxian

In rank 38 suppose there is no genuine 026 and no genuine 125. Count true 016 directions without opposite sign; let d(v) be the number of these directions nonzero at a graph vertex v, and let D denote their total. We do not impose absence of 018 here; the statements need only the indicated native classification, ordinary angular exclusions, and 016 root-block packing. Let Y be any genuine native 123 oriented to sum −11. Its positive sites which actually witness nonzero contact with the 016 span will be called marked in this note. The following simple facts quantify **actual incidences**, not formal histogram types:
* At a singly marked Y its sole marked vertex has d(v)=2, and only one Y can be singly marked there.
* At a doubly marked Y its two marked vertices are joined, and each has d(v)=4. Exactly the same four 016 directions occur on both vertices, with opposite signs.
* There is no third marked vertex. No vertex can be both a single and a double mark.
* Combining just the previously published root triple deficits, if D≥402 there is at most one nonorthogonal Y and at most two 016s meeting it nonorthogonally. If D≥410 all these Y have no positive edge. If D≥417 all are orthogonal to all 016s. These degree and deficit deductions also apply to any subcase satisfying their prerequisites, independently of a choice of native 123 Gram.

## Actual pairing and projections

Write d_p=(3I−A)e_p. For an integral field of charge t (coordinate sum −11t) its dot with d_p is 7x(p)+2t. Distinct original 016 buckets have constant cross products in the absence of a true 026; within one bucket, oriented to its common residue, the Gram is 14I+2J. Thus the contrast span for each bucket is orthogonal to other buckets and to its own mean. Its norm-28 elementary roots are f_i−f_j; different such roots are orthogonal or have product ±14, unless equal up to sign. In coefficient coordinates their metric is fourteen times the usual one. These are the [published physical contrast identities](https://github.com/mxym/math/commit/d1a977a99afe8c87a69ca82f15ab65d2bb0b5813).

The native Y has 016 products divisible by 7. Absolute product ≥14 would give an integral charge-one field Y∓f of squared norm ≤11; if equality it consists of eleven minus ones and otherwise zero, impossible by Ax=−4x−2 at a negative site. Orient a hit so Y·f=7. Then Y−f is charge one, norm 25, in the ordinary 016 residue sector. The [original 125 census](../2026-12-20-rank38-global-trip-census/README.md) says its only nonunit possibility is an 016-translate by a station, with a **unique positive double** at a site p. Consequently Y_p=1, f_p=−1, and u=d_p−(Y−f) is a genuine 016 field with u_p=1. Thus Y−d_p=f−u has square 28 and belongs to the original zero class; f and u lie in the same oriented original bucket, with ordinary product 2. Moreover Y·u=−7, so −u is exactly the partner of f, in the same pair at p. The signed orientation of the original bucket either agrees with both of f,u or reverses both: its pair cancels on the bucket mean.

Conversely each such realized root Y−d_p determines its source pair uniquely by the 016 Sidon theorem or the orthogonal elementary-root metric. Distinct p give distinct directions: for p,q positive on Y, (d_p−Y)·(d_q−Y)=7−7A_pq, so if both directions occur they are orthogonal and p,q are adjacent. A 123 has at most one positive edge, by the same published contrast theorem. Within each pair the products of Y with the two source columns are ±7, so different pairs have no source in common (the double-site inverse is unique). All other columns are orthogonal to Y. Consequently the projection onto the span of all neutral 016s is
```
P Y = (1/2) Σ_marked p (Y−d_p).
```
Indeed the right side pairs to +7,−7 on each designated pair in its fixed bucket orientation, and zero on every other field. It belongs to the real column span without requiring independence of all means.

For a single mark p this gives P d_p=−(Y−d_p)/2. The difference is determined by the station and so is Y; this projection has nonzero dot with precisely the two 016s of the source pair, giving d(p)=2. For two marks p,q, P(d_p+d_q)=0, so f(p)=−f(q) for every 016. Also d_p−d_q=(d_p−Y)−(d_q−Y) is a difference of two orthogonal roots. They have four different field endpoints (in different contrast buckets or disjoint within one). Against any other 016 the difference pairs to zero; it pairs to ±14 at each of the four source fields. Since d_p−d_q pairs to 14f(p), d(p)=d(q)=4.

## Root triple deficits and thresholds

Use the [root packing](https://github.com/mxym/math/commit/f43afaf33147c2745303c7c0146a3d0286e42f72). For every v put s_v=70−d(v) and for a physical edge uv, ℓ_uv=20−r_uv where r_uv counts fields using both ends. The triple-agreement exclusion necessary for the published packing now holds unrestricted by the [real angular bound](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). The 4s_v uncovered transversal triples on the seven matched pairs of N(v) include exactly 3ℓ_vu triples through a fixed tip u. In particular 4s_v≥3ℓ_vu, Σ_{u~v} ℓ_vu=4s_v, and s_total=6930−16D.

One root gives s_total≥4s_u. For distinct p,q, charge the two tip sets of uncovered triples at each exterior vertex. For nonadjacent roots their two common neighbors can each double-count at most ten triples (the third tip belongs to one of the five other mate pairs). For adjacent roots, within their single common neighbor the tips are mates, so no triple is shared; omit the two endpoint contributions already counted as full s_p,s_q. This gives
```
p not adjacent q: s_total≥4(s_p+s_q)−5,
p adjacent q:     s_total≥4(s_p+s_q)−(3/2)(20−r_pq).
```
In the double case d(p)=d(q)=r_pq=4 forces s_total≥504. For two single roots d(p)=d(q)=2 the lower bound is at least 514. Thus at D≥402, when s_total≤498, only one single can survive. D≥417 already excludes such a station by the one-root inequality s_total≥4·68=272.

For D≥410 this leaves at most one hit pair of 016s. If any Y had a positive edge u~v, its reflected Y'=d_u+d_v−Y is another true native 123 (the positive-edge involution in the prior 028/123 account). For every field except possibly the two hit sources, d_u+d_v=Y+Y' pairs to zero, so the two field entries are equal in magnitude and opposite. Therefore d(u),d(v)≤r_uv+2. The adjacent two-root inequality forces s_total≥514−(13/2)r_uv≥384, greater than the allowed 370. No such positive edge exists.

These are conditional incidence statements, not an exclusion of an entire rank. Verify the endpoint arithmetic with `python3 -IB verify.py`.

Independent exact arithmetic PASS. Combining the degree-two/four lemma with the subsequently published [two-shell deficit price](https://github.com/mxym/math/commit/75cdcc903aaa95cf265e02983de38c081d939560), any marked station has s≥66, so s_total≥682. At D≥391 the total is at most674, impossible: all true native 123s are therefore orthogonal to every016 for D≥391 under the same hypotheses. In particular all surviving N≥6 layers have zero hits.
