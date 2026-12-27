# Rank 38: the angle-four demand starts at D=319, with five whole-face discharging prices

Zhang, Yongxian

**Scope update:** These discharging inequalities in fact hold at every rank. The only original rank-38 input was the disjointness of literal rooted 016 triples, which is [explicitly rank-free](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca) by the [all-rank angle-six exclusion](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). All local core and Fano role tests are rank-free. The rank-38 application using the 221-coordinate stock prices retains its original scope.

Fix **one physical unoriented Fano line** and write D for the global unoriented true 016 count. For its pairs with d running over all those 016s put a=|F·d| and k=(|supp F∩supp d|−a)/2; B(a,k) counts actual unoriented pairs, once apiece. Let A4=B(4,0). Each of the following rows is valid independently on **all rank 38**, even when true 018, 026 or 125 exist:
```
 t A4 + h B(6,0) + j B(2,0) + p B(0,1) + q B(0,2) ≥ s D − c .

 t      s       c         h      j      p      q
1045   1184   377048     889    788    788   1104
 137    160    51016     125    100    100    144
 411    632   212716     508    316    316    461
1027   1864   646772    1366    932    932   1237
  76    464   183204     173    232    232    212
```
The [rank-free exterior exclusion](https://github.com/mxym/math/commit/9f2ea1c4745b26af1e49a47b70924bf818c019cf) has eliminated every other angle-two incidence; all remaining such pairs supply actual 026s. With no true 018/026/125 the four surcharge classes vanish by the [mixed-Sidon inverse and perpendicular 125 witnesses](https://github.com/mxym/math/commit/03461eee1906). In that case separately round **up** the maximum of zero and the five ratios (sD−c)/t for each Fano. This yields:
```
D                 318   319   357   366   370   380
A4 per Fano ≥        0     1    45    56    60    72
```
For L physical Fanos these lower bounds may be multiplied by L without double-counting direction pairs. Whole-graph angle-four pairs inject into distinct unoriented true 022s. For unrestricted applications, sum the same row over Fanos and use B(6,0)≤L018, B(2,0)≤L026 and 2B(0,1)+2B(0,2)≤7U125 *globally* by the cited mixed invoice. In particular one obtains L(sD−c)≤t L022+h L018+j L026+(7/2)max(p,q) U125. It is not valid to drop the surcharges in an unrestricted support or to apply a per-Fano conclusion to the Fano-free case.

**Proof.** Use the same four station roles, form of the quartet weight key and transversal-triple principle as in the [initial single-Fano price](https://github.com/mxym/math/commit/e3246e4fe8a5e5d0058d3cf92d3eb2af0943db94). More precisely the weight uses the center color and four sorted tip colors up to shore flip; different tables may use different keys, and all unlisted values are zero. The certificate contains five separate integer tables of quartet weights and literal tip-triple prices. For each table, each of the four independent star-role types, and all of its 560 concrete transversal quartets, verify that the quartet weight is no more than the sum of the four triplet prices. Triplet prices are nonnegative. Every literal rooted triple is occupied by at most one 016 at rank 38, so the sum of *all* 016 station weights is at most the five-row constant c (with any common normalizing scale applied consistently). The printed integer tables are the simplified result; internal multipliers are exact common rescalings.

Independently reproduce all 2,057 physical candidate colors on the signed 016 board and apply the **59 exact integer outer-shell certificates** to all their orbit representatives, as in the predecessor. Use all 1,432 remaining necessary colorings, not just sample realizations. For each of the five tables verify its pointwise inequality on each surviving board: sum of the sixteen weights plus t if its angle is 4, and the corresponding exceptional surcharge for its angle/contact pattern, is at least s. This is equivalent on all board colorings to checking every canonical representative, since the weights are invariant under core relabelings and swapping the two Fano shores. Summing over all actual 016s gives the stated prices; there is no native-field condition or angle-distribution independence assumption. The stronger demands arise from pricing the *same* Fano against all actual 016s after disallowing nonphysical joint exterior board types. This alone is not a rank or entire support exclusion.

Run `python3 verify.py` in this directory within a checkout (or pass the directory of the allrank-mixed-angle2 predecessor as the sole argument). No solver or nonstandard library.
