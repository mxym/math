# Blind traces of an ordinary 016 at a Fano, and a general projection price

Zhang, Yongxian

Fix a Fano of an SRG(99,14,1,2). Write S for its 14 support sites, W for its 15 blind sites and L for its 70 bright sites. Every bright point has one neighbor on each Fano shore and exactly three in W; W is independent and misses S. Give an ordinary 016 axis a sign. Let s₊,s₋ count its two signs in S and b₊,b₋ the corresponding counts in W. With no hypothesis on rank or on other fields:

* |s₊−s₋|≤1. In particular an ordinary/Fano intersection of exactly two sites **cannot lie on one ordinary shore**, whether or not the two sites have the same Fano sign.
* If s₊=s₋+1, then (b₊,b₋)=(3,0); the sign-reversed statement holds as well. In fact s₋≤2.
* If s₊=s₋=0 then b₊=b₋≤2. If s₊=s₋>0 then b₊=b₋≤1, and if s₊=s₋≥4 then both vanish.

These are necessary alternatives. They do not exclude two opposite ordinary signs on one Fano shore or assert the existence of any remaining type. For the unoriented two-site perpendicular count in [the 125 ledger](../2026-12-24-mixed-fano-016-and-ff-125-whole-inventory.md), the surviving possibility is that the ordinary signs are opposite and the Fano signs agree. The old whole-field payment is retained, not doubled.

**Short proof.** For any zero-sum −4 field g, dotting A1_W=3·1_L with g gives Σ_W g=3Σ_S g. In particular b₊−b₋=3(s₊−s₋). The ordinary support is bipartite 4-regular on two shores of eight, and two same-shore sites have at least one common neighbor inside that support (this is immediate from the [ordinary board](../2026-12-31-ordinary-exterior-load-budget/)). All four opposite-sign ordinary neighbors of a point of the ordinary support in W are bright.

Suppose σ=s₊−s₋≥2. Then s₊≥2, b₊≥6 and s₊+b₊≤8 force σ=2, s₊=2, b₊=6, and s₋=b₋=0. The six blind positives need 24 incidences at the eight bright negatives, each of which sees at most three W points. Each sees exactly three of the six, leaving just one ordinary positive neighbor in S. The two ordinary positives in S would have no common ordinary negative neighbor. This contradiction excludes σ≥2. At σ=1, b₋≥1 implies s₊+b₊≥5 and leaves only three bright ordinary positives, too few for even one blind negative. Thus b₊=3 and b₋=0.

The negative neighbors of any three ordinary positives in W must occupy at least six bright sites: the three points need twelve incidences, and among five bright sites at most one can see all three (otherwise two stations share three neighbors). This bounds s₋ by two at σ=1; at σ=0, writing b=b₊=b₋, it implies b≤2 even if s₊=0. If there are two blind positives then their four ordinary negative neighborhoods overlap in at most two places; they require at least six distinct bright negatives. Hence b=2 forces s₋=0. If b=1 then four bright negatives are needed, forcing s₋≤3. This finishes every assertion.

**General quadratic form.** Let g be any real zero-sum −4 eigenfield, x its restriction to S and b its restriction to W, σ=Σx, j=f·g with signed Fano f. With P− the [residual bright projector](../2027-01-02-fano-bright-complement/), put R=P−g_L. The exact identities are
~~~
||R||² = ||g||² −3||x||²−xᵀ A[S,S]x − j²/7 − (7/3)||b||² + σ²,
R_y = g_y + [a_yᵀ(3I + A[S,S])x − 2σ]/7 + b_y·b/3    (y∈L).
~~~
Here a_y and b_y are the two Fano-support contacts and three blind contacts. Indeed K=27I−9A+J is 63 times the full −4 projector. In the projection expense 63(g|_{S∪W})ᵀK_{S∪W}⁺(g|_{S∪W}), the W zero-sum part contributes (7/3)(||b||²−9σ²/15). The nonconstant S part contributes xᵀ(3I+A[S,S])x−σ²/2+2j²/14: on the 12 shore-zero-sum directions (3I+A[S,S])/63 is the inverse, while on the signed Fano direction its eigenvalue must be +1/63 rather than −1/63. The constants on S and W are σ/14 and 3σ/15. Applying K to (σ·1_S/70,0) returns these constants, hence costs 9σ²/10. The three corrections to the cost total −σ². Crossing these same three components with the known two and three contacts at y gives the displayed entry formula; R is zero on S∪W.

In particular if R=0 and g is integral then b is constant modulo three: the entry formula gives Mb=0 modulo three for the 70×15 bright/blind incidence M. The triples form a simple 2-(15,3,2) design: any two blind points have exactly two common neighbors, both bright. In a kernel coloring over the ternary field every triple is monochromatic or contains all three colors. In a nonconstant coloring each cross-colored pair forces a third color. The three cross-color pair counts are equal (each pair lies in two rainbow triples), so all color classes have size five. Within each class 20 pair incidences would have to split into contributions of three from monochromatic blocks, impossible. Thus the kernel consists exactly of constants. This supplies a second proof of the exceptional two-same-ordinary-shore exclusion: the forced (s₊,b₊)=(2,6) has xᵀA[S,S]x=0, so ||R||²=−j²/7. Equality would put the nonconstant blind indicator in the ternary kernel.
