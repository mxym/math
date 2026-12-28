# Matched 016/018 splits and separate native-028 second moments: B=0 forces D≥25

Zhang, Yongxian. At rank 38 in an SRG(99,14,1,2) with no genuine unit 026, let B count positive-charge genuine 337 fields and D unoriented ordinary 016s. For all D=12..24 and J=0..42 the original 221 coordinates give B≥841, without a bound on the number of 020s and allowing genuine 018s. Combined with [the D≤11 exclusion](../2026-12-29-no026-low-ordinary-11/README.md), **B=0 forces D≥25**. Neither B=0 nor the whole rank-38 first entry is excluded.

**One ordinary center.** Fix an orientation f of an ordinary 016. Its m distinct unordered actual 018 decompositions are f/2±u, with half-vector u taken modulo sign. Here u²=14, u·f=0. The [crossing-eleven bound nine](../2026-12-29-018-angle10-saturation/README.md) and [crossing-twelve repeat theorem](../2026-12-24-eta-true026/README.md) give m≤10 at *each* f: without any actual unit 026 the sum of the nonnegative crossing-twelve binomial repeat counts vanishes. The two corners of each split have product −10 and product 8 with f. Conversely every absolute angle 10 pair of 018s, or oriented mixed product 8, gives the split by taking the short sum or difference. Norm 16 and 18 neutral fields so obtained are unit: a doubled station would after correction give charge-one cost below its minimum 21. Therefore the total over unoriented f is a10 and every split gives two mixed contacts.

Pass to the usual six-dimensional residue space over F7; bars denote actual classes, and native means zero residue. For any split, its 018 residues lie on the same projective line iff ū=0. Indeed f has norm 2 modulo seven, each endpoint has norm 4 and product 1 with f; a proportional endpoint is necessarily f/2 modulo seven. Equivalently, if the two signed summands are proportional then their sum f is nonzero and they both must be f/2. With t(f) the number of splits having ū=0 this proves
```
sum_f t(f) = c10 = cx8/2.
```
c10 and cx8 count actual unordered 018/018 and mixed 016/018 contacts with equal projective classes, not numbers of residue classes.

For each distinct pair u,v there is one *physical* box with perpendicular axes f, u+v, u−v; conversely the box and the marked center recover the pair. The [thirteen-box inventory](../2026-12-24-rank38-thirteen-physical-boxes/README.md) gives the literal multiplicity for each center. Let M be the sum of the populations of all boxes with 016 counted at each occurrence of 16; it equals sum_f binom(m(f),2). Thus 2M≤9a10. Write Z_j for actual (16,28,28) boxes with exactly j native 028 axes. If ū=0 or v̄=0 then u±v have norm divisible by 7 (both u,v have norm 14); the only possible physical lengths in the complete inventory are then 28 and 28. If exactly one residue is zero, neither axis is native: this contributes to Z_0. If both are zero, both axes are native: this contributes to Z_2. Conversely the latter condition implies both ū=v̄=0 since 2 is invertible. Therefore
```
Z_2 = sum_f binom(t(f),2),          4 Z_2 ≤ 9 cx8,
0 ≤ M−Z_0−Z_2 ≤ sum_f binom(m(f)−t(f),2).
```
These statements retain physical multiplicities and do not identify nonnative boxes by residue alone. More generally every linear inequality valid on
```
(m,t,binom(m,2),binom(t,2),p,1),  0≤t≤m≤10,  0≤p≤binom(m−t,2)
```
for integer m,t gives the same inequality on (a10,c10,M,Z_2,M−Z_0−Z_2,D). The fifth component is per-center the number of box pairs counted by neither Z_0 nor Z_2; only pairs with both residues nonzero enter it. The checker tests the two endpoints in p for all 66 possibilities, not a floating convex-hull computation.

**Each 028 center.** All neutral 028 centers, whether unit or not, form the unoriented 028 shelf. Its native part has H=C028/2 members and the rest L28−H. The marked angle-4 018 pair gives its unique short difference of norm 28; equal classes mean this difference is native (positive product 4 fixes the sign since 18≡4 mod 7). Thus the two first moments of true split counts are precisely c4 and a4−c4. By the same three-axis recovery the second binomial moments are
```
native:     T_0+U_0+Z_1+2Z_2;
nonnative:  T_1+U_1+2Z_0+Z_1,
```
where T,U mark the 028 in (20,24,28),(22,22,28), and subscript 0 means native. In particular a box with two native 028s is counted twice for native-028 centers, but once at its 016. Writing n for the number of centers, s for their first moment and p for their second binomial moment, 2p−2is+i(i+1)n≥0 for every integer i≥0, by summing (m−i)(m−i−1) over centers. No assertion that every raw 028 is unit is needed.

**Replay.** Six exact prices cover 559 cells (two D intervals, three J intervals), with 699 nonzero coefficients. The smallest bound is 14694803660365639092415069598937974933354367/17493382351126905532607331624424287617822, strictly greater than 840. The previous whole-221 forms, actual stations and reproducible original inputs are those in the [275 package](../2026-12-29-no026-b0-020-275/README.md). Run `python3 -IB verify.py` in a checkout, or give the atlas ZIP, base and stock paths as in that package. All identities are compared on all 221 coordinates; no optimizer is needed.
