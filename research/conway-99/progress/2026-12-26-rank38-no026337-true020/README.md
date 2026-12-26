# Missing 026 and 337 forces genuine 020 lines and tens of thousands of actual 018 boxes

Zhang, Yongxian

**Theorem.** In rank 38, if the true 026 and 337 shelves are empty, at least **38,322 different physical four-018 boxes** have a norm-20 axis, and there are at least **seven different unoriented genuine 020 axes**. There is no restriction on 016, 018, 022, or the nonunit norm-26 directions. In particular the entire face missing genuine 020, 026 and 337 is impossible. The two-absence domain itself is not ruled out.

For each complete physical box write its three unoriented axis costs in increasing order as t, with multiplicity. The integer v[t,k] counts actual boxes, k being the number of native cost-28 axes. The sum Z over all (t,k) with 20 in t counts every such box ONCE even when it has two norm-20 axes. These are the [thirteen genuine box types](../2026-12-24-rank38-thirteen-physical-boxes/README.md), not arbitrary formal triples. A physical axis q is an ordinary integral sum or difference of two actual 018s and has charge zero. At norm 20 a coordinate of absolute value at least two would, upon subtracting the corresponding signed station, yield an integral field of absolute charge one and norm at most 20+23-28=15, impossible by the [short-shell proof](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e). Thus every cost-20 axis is signed-unit.

The first original-coordinate certificate gives
```
Z >= 30355139177555034185815465628045067090068187 / 792127473762212934392468986408359472424 > 38321.
```
It uses the [original 221-coordinate atlas](../2026-12-24-rank38-global-small-shelf-prices/README.md), the [native-016 contrast domain](../2026-12-26-native-016-contrast/README.md) and the [disjoint actual mixed 024 charging](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e), b4+g<=L024+1386. In particular T=L026-4g=0 does not set the nonunit count 4g to zero.

**Number of distinct 020 axes.** Fix an actual norm-20 axis q and orient each split x+y=q (interchange of x,y is immaterial). Its midpoint displacement u=(x-y)/2 has squared norm 13. For m such splits on q, the [support/site moment](../2026-12-24-true-split-support-frame/README.md) gives sum over all ordered pairs (u.v)^2 >= (25/4)m^2. Distinct splits have absolute product 0,1,2,3 or 5 by the thirteen-box table (partner costs 26±2|u.v|). At product 5 the two splits give an actual product 10 from the *fixed* endpoint x to one endpoint of the other split (the endpoint products are 5±5). This assignment is injective since translating the endpoint by q determines its mate. So there are at most [six](https://github.com/mxym/math/commit/ce43134bea20dd02adcf3c0bbceb62cfd31c4f7b) such other splits for each split. At product 3 the partner costs are 20 and 32. Different unordered pairs of splits on this q give different other 020 axes, by [two-axis unique completion](../2026-12-24-no-16-16-20-20-cube/README.md); the complete box fixes its pair of splits on q. Let ell=L020 and let w_q count the pairs at product 3. Comparing squared products to 4 off the diagonal now gives
```
(9/4)m^2 <= (169-4)m + 6(25-4)m + 2(9-4)w_q
             = 291m + 10w_q,       w_q <= ell-1.
```
Sum this over the true 020s. Write E=a8 for the total splits, H for the actual (20,20,32) boxes and S for the count of boxes weighted by multiplicity of 20 among their axes. Then sum m^2=E+2S and sum w_q=2H. Consequently (9/4)(E+2S)<=291E+20H. If ell<=10, the pointwise quadratic bounds m<=129. Hence E<=129ell, 2S<=128E and 2H<=9ell. Using just these additional necessary inequalities, the second price gives
```
ell >= 438837396350002925382178098351407937 / 63364928091472231328636691974833226 > 6.
```
For ell>10 no certificate is needed to conclude ell>=7.

**Replay.** Use the public source.zip and base.py listed in the original atlas, and the published sibling native-016-contrast/check.py and atlas.py together. Run:
```
python3 -IB verify.py source.zip base.py ../2026-12-26-native-016-contrast/check.py
```
All four inputs are fingerprinted. No optimizer or third-party package is required. The checker independently reconstructs each of the 221 coefficients of both targets using rational prices (127 and 114 nonzero rows).
