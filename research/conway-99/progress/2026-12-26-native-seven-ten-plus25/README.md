# Seven through ten real −4 directions with a native station difference require at least 2k+25 supporting sites

Zhang, Yongxian

Suppose a k-dimensional subspace of the real −4 eigenspace of an SRG(99,14,1,2) includes (3I−A)(e_p−e_q), p≠q. For k=7,8,9,10 its support must now have size at least **39,41,43,45**, respectively. Together with the [new six-direction proof](https://github.com/mxym/math/commit/7e4a800dea88d62bf8093a3daa28bcd07321743b) this gives 2k+25 for k=6 through 10. This is not contingent on a modular rank, symmetry, palette, or any physical defect operator. These are necessary conditions; no Conway graph or whole-rank exclusion follows by themselves.

It suffices to contradict a set S on exactly n=2k+24 vertices (extend any smaller support). Use the [existing two-shore/difference moment proof](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489): it checks −4 multiplicity at least k and one genuine +3 companion (A+4I)(e_p−e_q). This companion is nonzero, supported on the same stations as (3I−A)(e_p−e_q), since the two native eigenspace projections of e_p−e_q both have positive norm. We add the following necessary exact prices **before** that complete finite walk enumeration. All integer interval tests and outward spectral endpoints inside it are unchanged.

## Anchor partition

Put a=A_pq, and let h of the 2−a common neighbors lie in S and ℓ=2−a−h outside. The p-only and q-only neighbor classes P,Q each have twelve vertices, all in S. Denote the remaining sites of S by R, with r=n−26−h. If j_i and j_o are the incidences from R to the inner and outer common vertices, j_i+j_o≤r: two common vertices already share p,q so no R-site can see both. Every R-site needs two common neighbors with each anchor, whence b=2r−j_i−j_o is its group's number of edges to each of P and Q. Let v be the number of R-edges, 0≤v≤binom(r,2), e,T,M the total edges, triangles and sum of squared inner degrees of S. Then
```
e = b₀ +2b+j_i+v,     b₀=56+4h (a=0), 49+2h (a=1).
```
These base-edge counts follow from the two 14-neighbor matchings, as proved in the [37-site edge lemma](https://github.com/mxym/math/commit/bfce733ddb79b5dca0707a57a8fc6edecb791594). Both anchors have inner degree 14−ℓ. For a=0 the twenty ordinary exclusive neighbors have inner base degree four, the 2h matched to retained common vertices have three, and the 2ℓ matched to outside common vertices have two; for a=1 all 24 have three.

Let Tbal(s,d) be the minimum sum binom(d_x,2) for s nonnegative degrees summing to d, obtained by balancing them, and Qbal(s,d) the analogous squared-degree minimum. Disjoint witnesses for pairs in R therefore give the necessary constraint
```
Tbal(r,2v)+2Tbal(12,b)+Tbal(h,j_i)+Tbal(ℓ,j_o) ≤ r(r−1)−v.
```
The right side is the sum of actual common-neighbor capacities of all R-pairs. This includes witnesses at outer common vertices as well as on both exclusive shores.

## Two simultaneous prices

There are T₀=10+2h anchor triangles when a=0 and T₀=12+h when a=1, counting a common p,q triangle only once. None meets R; they meet the exclusive shores in B_U=20+2h or B_U=24 vertex incidences. The total internal degrees of R, the 24 exclusive sites U=P∪Q, and the h inner common vertices are
```
d_R=2v+2b+j_i,
d_U=2b+(80+6h+4ℓ if a=0 else 72),
d_H=j_i+(4 if a=0 else 2)h.
```
At each station x the seven matched neighbor pairs give deg_S(x)≤7+#all-S-triangles through x. Pay the anchor triangles first. Each additional triangle can pay at most three incidences in R and U **together**, giving
```
3(T−T₀) ≥ max(0,d_R−7r)+max(0,d_U−168−B_U).
```
Counting only one of these groups is weaker and can leave apparent extreme diagrams.

Independently the actual squared-degree inventory satisfies
```
M ≥ 2(14−ℓ)²+Qbal(r,d_R)+Qbal(24,d_U)+Qbal(h,d_H).
```
Also its complementary crossing degree-square sum is 12n−2e+2n²−M by A²=12I−A+2J. The ℓ outer common sites have crossing degree total u=(4 if a=0 else 2)ℓ+j_o. Therefore that sum is at least Qbal(ℓ,u)+Qbal(99−n−ℓ,14n−2e−u).

For every (e,M,anchor degree) retain **the weakest** lower T over all physical-parameter rows consistent with both degree-square bounds; unsupported rows are impossible. Feed these exact rows into the referenced two-sided moment and centred four-walk replay. This only removes configurations violating stated necessary conditions on both real shores. The endpoint ledger is:

|n,k|raw one-sided (e,M,T,degree)|initial native spectral rows|two-sided plus remote check|final walk survivors|
|--|--:|--:|--:|--:|
|38,7|2093|426|491|0|
|40,8|1851|308|167|0|
|42,9|1274|161|71|0|
|44,10|859|74|17|0|

The number can rise when a two-sided step introduces the four-cycle coordinate. To reproduce, fetch the cited original [native-pair checker](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489) (the directory containing the Python `verify.py` with `EXPECTED={(31,4),…}` mother ledgers) and run `python3 -I -B verify.py ORIGINAL_NATIVE_PAIR_DIRECTORY`. Only the Python standard library is needed.

Independent cold replay confirmed all four dimensions, each with zero final survivors. The exact two-sided counts 491,167,71,17 were reproduced in full.
