# Clean independent shores versus three pure octad splits

Zhang, Yongxian

Rank 38, fourth branch without true 125 (neither true 018 nor true 026). Both remaining no125 supports are in scope. This is a set of necessary conditions, not an exclusion.

## All candidates, without assuming any small-edge axis exists

Write N for the number of true native 123, 0≤N≤11. Let X be the number of clean genuine native **unoriented** neutral 028s with at most one edge on each shore. X0 is its subset with both shores independent: “clean” means no true native 123 at angle 14 (in absolute value). Each shore has the same number of edges; if it has zero or one it is automatically a matching. Write b=choose(N,2). At most b genuinely native 028 axes are unclean by the actual 123-pair inverse. ZA+XA collectively bound the two-shore supply of zero/negative-capped edges. More precisely every true 028 with ≥2 edges on a shore contributes 4 or more distinct such flags, **unless some edge has a positive cap**. This cannot happen: an oriented 028 shore has no triangle (three all-positive vertices induce a triangle only if D_triangle−w has forbidden charge-three cost25). Thus the two global rows are
```
ZA+XA >= 4(U-b-X),   ZA+XA >= 2(U-b-X0).
```
Here these raw counts can contain nonunit surplus, which only increases the left hand side. Both signs of every true axis contribute to the raw flag count. See the dense proof's first-stage row for the same physical justification.

In the [original exact N-price](https://github.com/mxym/math/commit/d56283a688617e15f36e00ccde1bfaff0a3a9fcb), only row `t/no0 = ZA+XA−4(U−5N)` requires X=0; its multiplier is 8918/963759. All other rows used for this price are unrestricted on the two no125 supports. Inserting its actual scalar slack 4(X−5N+b) gives
```
X >= ceil((963759 N−799688)/35672)+5N−b.
```
A separate original-221 certificate uses the row `t/no00 = ZA+XA−2(U−5N)` with multiplier 8918/1096035 and obtains lower price −7925152/1096035 for −N. Inserting the slack 2(X0−5N+b) gives
```
X0 >= ceil((1096035 N−7925152)/17836)+5N−b.
```
Example: as N runs 1,...,11 the first lower bounds are 10,41,71,100,128,155,181,206,230,253,275. For N=8,9,10,11 the second gives **60,118,176,232 genuinely two-shore independent, clean axes**. No edgeless axis is claimed for N≤7.

## If X=0 instead

Use [the 111-octad proof](https://github.com/mxym/math/commit/065d394840c0f7c74688e42911f243338db1de66) and let its right-hand side divided by three be a. It proved directly that the number G2 of **distinct e=2 matching true 028 axes physically obtained from an octad** satisfies G2≥3a≥331. Each such axis belongs to exactly one octad: both of its positive and both of its negative edges must be precisely the four octad edges. A matching octad has three different unoriented split directions. Call it pure if all three are e=2 axes. If P counts pure octads and O all octads, G2≤2O+P. The exact four-literal-236s-per-octad inverse gives 4O≤B, the genuine native236 count. Thus
```
P >= 3a−B/2 >= 327226/4459 >73,
```
so there are at least **74 different pure octads**. Separately, a split axis shared by two physical octads must use four disjoint edges on each shore (see the literal-octad double-grid lemma). Since every genuine native 028 is clean and e≥2 in the X=0 corner, each such shared axis contributes at least four to R−4U. Its total multiplicity-two count is at most (R−4U)/4≤99961/4459<23, hence at most **22 directions**.

For a pure octad O made of edges Ei, denote by zi the unique common neighbor of the two endpoints, and by Xij the eight exterior sites touching Ei and Ej (one endpoint of each). Every split's shore consists of two octad edges and the two outer caps and the eight Xij sites on the complementary pair of edges. The total of exactly two shore edges leaves these outer ten vertices independent. Over the three divisions and both signs, this shows the four zi are mutually nonadjacent and **each of the six eight-point Xij is independent**. At each of the eight octad points its local matching outside its own cap-edge therefore pairs tips in different Xij groups, two pairs of each of the three group types.

## Verification

Same inputs and standard-library command as the 111-octad proof:
`python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory`.
The nozero price has an explicit row whitelist with no N=0 or X=0-only side rows. The three-goal dense-corner consequences use N=0 only after the old first-stage proof, and the unrestricted prices are interpreted by their displayed analytic slack, not asserted unconditionally with zero slack.
Independent cold replay: all upstream certificates, all N=0..11 unrestricted demands, and the three new original-221 prices PASS (45/51,44/37,36/43 positive/signed rows); exit status 0.
