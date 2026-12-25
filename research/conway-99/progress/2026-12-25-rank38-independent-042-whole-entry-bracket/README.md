# Independent 042 triples, the exact nonunit-028 correction, and a whole-entry 337 bracket

Zhang, Yongxian

All four statements below concern a hypothetical rank-38 Conway graph. They do not exclude a whole entry branch. Fields, site flags, and projective lines are physical, not formal local allowances.

| Scope | Necessary inventory |
|---|---|
| Entire rank | Native genuine 123 count S≤260; M+300D+1000L≥11,619 |
| Neither raw 016 nor raw 024 (121,337 allowed) | M≥11,686; S≤141; M−H−2N−5U≥10,537 |
| **Neither genuine 018 nor genuine 026** (raw nonunit 026 and 121 allowed) | **74,066≤B≤106,246**; J≤7 and D≤696 |
| Preceding row, additionally no 121 (the entire raw 026 shell is then empty) | **88,755≤B≤106,139**; 215≤D≤623 and J≤3 |

Here B=G337 counts the actual positive-charge fields, D=G016/2, L=G024/2, H=G020/2, T is the unoriented genuine 026 count, and M=T+B+4G121. Native S=C123−99, J=C222; N=6S−E and U=C028/2−N are the nonunit and unit unoriented native 028 counts. E counts the S fields having one positive edge. The second row requires at least 2,109 further net receipts on the pure T face after the 8,428 possible directions and the indicated physical allowances. The third and fourth rows force respectively 18 and 22 actual 337s on some one of the 4,158 nonadjacent positive pairs. The stronger row is not a theorem for the entire third row.

## 1. Exact independent-triple inverse

For two distinct nonadjacent positives p,i of a genuine native 123 b and a b-negative j missing both, set y=d_p+d_i−d_j−b. It has cost 42, charge zero, values +2,+2,−2 at the independent p,i,j. Conversely any such signed independent triple of any native 042 gives b of cost 23 and charge one by the same formula. Its marked values +1,+1,−1 exclude the literal station exception d_s. Count the unsigned line, choosing its sign to give the indicated two positives. The total number of **flags**, before forgetting the triple, is 3·98406·atom912: 98,406 independent triples, three choices of the negative member.

Write e for the positive edge count of b. Its negative graph has 1+e edges; a negative j sees 2+d(j) positives, where d is negative degree. At e=1 the positive edge pq has a negative triangle cap r; b*=D_pq−b is its genuine reflected buddy. These facts and the signs of d_s are in [the preceding paper](https://github.com/mxym/math/commit/71292639200584f101fb1cbb7f9841edf847ace9). Let ψ_b=1 if the two negative edges meet, otherwise zero. At e=0 put ψ_b=0. Ψ=Σψ_b also equals 8316·atom3090: a negative three-site path in a 123 cannot come from the literal d_s (its negative neighborhood is a matching). The two canonical signatures are T0/C (0,42;2,2,−2) and T2/C (1,23;−1,−1,−1), up to the atlas sign, station, and automorphism actions.

An e=0 field gives 96 flags, as in the preceding paper. For e=1 choose a nonadjacent positive pair. There are 14 choices. The negative sites missing both contribute a base 14·17−(2·4·7+4·5·6)=62 before adding common negatives. The 17 negative sites have total binomial positive-neighbor overlap 25+ψ_b; the adjacent pair pq takes one, its negative cap. Thus there are 86+ψ_b flags. In particular the following identity holds in the physical problem:
```
Ψ = 295218·atom912−96S+10E = 8316·atom3090.
```

Here is the exact loss when the marked independent triple is forgotten. In y the **only** positive doubles are p,i. An additional positive double would require a negative neighbor k of j missing both p and i. But the positive neighbor sets of j,k each have size ≥3 and meet in ≤1 (the edge has only one cap); their union contains at least five of the six positives. They cannot miss two. Apart from j, every negative double sees p or i, so j is also uniquely recovered in the chosen orientation. For two isolated positive pivots every other negative double sees **both** pivots, precluding a reverse reading. If p is on the positive edge pq and i is isolated, the only possible negative double seeing exactly one pivot is q: such a site must be b-positive, see exactly one pivot, and miss j. A second reading therefore requires q missing j. Conversely whenever q misses j, it exists: in the buddy b*=D_pq−b the independent triple (q,j;i) has the required signs and returns −y. This is a fixed-point-free reversal of physical oriented records. Mixed cases with q adjacent to j have just one reading.

For one e=1 field, partition its negative sites according to k=0,1,2 positive-edge endpoints seen (4,12,1 sites respectively). Let w,u,v be the sums of their negative degrees in these bins; w+u+v=4. For the four isolated positives the number of two-isolated-pivot flags is
```
30 + Σ_negative binom(2+d−k,2) = 42−u−2v+ψ_b.
```
The number of mixed flags with the *other* edge endpoint adjacent to j (unique reading) is 36−u: for each negative j with k=1, there are 3−d(j) choices of an isolated positive missing j. Thus the net contribution to the number of unoriented independent-triple axes, summed over buddies, is exactly
```
[(86+ψ_b)+(42−u−2v+ψ_b)+(36−u)]/2=78+w+ψ_b
```
per e=1 b. This is an orbit-weighted sum, not an assertion that all labels belong to one buddy. Each of these axes has at least two opposite-double nonedges. Every such nonedge inverse to 028 is nonunit: because there are only two positive doubles p,i, one can first try j as negative pivot (yielding ±(d_t−b) for the other positive pivot t). Otherwise the only eligible pivot is q in the reverse-reading case, since all other negative doubles see both positives; reverse the orientation and apply the same argument to b*. This separates genuine-028 inverses too. The absence of a magnitude-three coordinate follows either by the station formulas (the positive pivots miss each other, j misses both and the only possible −3 from two adjacent b-positive pivots at another b-positive violates e≤1), or directly from the per-site evaluation.

## 2. The one-opposite-nonedge correction, and the actual 028 edge ledger

Use the two disjoint one-opposite-nonedge inverses of the preceding paper. Let θ_b be the number of negative edges with a zero cap, Θ=Σθ_b=693·atom3803. At e=0 the old 388+14θ_b count remains valid. At e=1 write c for the number of negative edges whose cap is a positive-edge endpoint; m for the number of negative edges missed by one of those endpoints (one per edge at most). In the disjoint negative-edge case the four isolated-pivot base is 4·66. A zero-capped edge contributes +4, one per isolated pivot. A positive-capped edge has one positive seeing both ends, four seeing one end and one missing both; for an isolated positive, seeing one increases the count by 1, missing both reduces it by 12. Such an edge thus contributes −10 + [its cap is an endpoint] +13[its unique misser is an endpoint]. If the two negative edges meet, each edge has one positive seeing both and no misser: the two positive neighborhoods now have sizes 4,3 and union exactly six. All four isolated pivots meet both edges, each edge adding 3+[its cap is an endpoint]. Together the one-double stock is
```
244+14θ_b+c+13m+26ψ_b .
```
For the separate two-double inverse take an edge endpoint p, and a negative neighbor j of its partner q missing p. Across the two choices there are twelve j before discards. A negative edge surviving outside N(p) discards at most two; there are m such instances. Of the six zero-neighbor choices of i seeing p, at least five miss j: the common neighbors of p,j contain q (not zero) and only one other. Each unoriented output has ≤2 readings. This gives ≥30−5m real axes per e=1 b after reversal. The two one-nonedge families have different nonunit inverses and remain disjoint from §1 and the genuine 028 family by the marked nonedge proof. Combining all three sources gives ≥352+14θ_b+8m+27ψ_b per e=1 field (we may discard c and w) or 484+14θ_b per e=0 field.

We can also restore the **exact** unit-edge count in the old [028 shore inventory](../2026-12-21-last-six-native28-edge/README.md). Write R=693·atom486 for positive-single edges over all directed original-native 028s. The cited site's actual *label* calculation gives 24−8e−4u0+2v0−4ψ_b per 123, where u0=0 is the number of zero-capped positive edges and v0=1+e−θ_b counts positive-capped negative edges. Every nonunit is labelled by ±(d_p−b), with p positive. If it has one double the reading is unique; if it has two, there are precisely two readings, interchanged by the positive-edge reflection. The doubly-counted fields are uniquely listed by the *positive-double reading* f=d_p−b, with p an edge endpoint: its positive singles are the b-negatives missing p. Its positive-single edges sum to m across the two endpoints. Therefore when m_tot is the sum of m over e=1 fields, the genuine directed 028 shore-edge total equals
```
r + m_tot,      r = R−26S+6E+2Θ+4Ψ.
```
In particular r≤10(U−m8) and r+2E−2Ψ≥0: m8 is the number of genuine original Hoffman pairs meeting in eight (their 028 shores are independent), other genuine 028 shores have at most 5 edges on each orientation, and m_tot≤2(E−Ψ). No absence or choice of one extension is used.

## 3. Joining the two ledgers, and replay

Write A=C042/2. Replacing the older 123 contributions in the disjoint physical stock gives
```
A ≥ 5107+560S−132E+14Θ+27Ψ+1155J+110U+binom(J,2)+29m8.
```
Instead of 110U+30m8 use the untightened genuine-028 term 140U−3(r+m_tot), paying binom(J,2)−m8 separately for the size-one Hoffman intersections. The unused +8m_tot from §2 absorbs the loss (leaving +5m_tot). Using either m8≤binom(J,2) or m8≤U−r/10 gives respective lower terms 140U−3r or 139U−29r/10+binom(J,2) in place of the entire preceding U, binomial and m8 terms. The ordinary Hoffman incidences and integer tangents used in the predecessor apply unchanged. The stock families with or without true 028 were already separated there; §1 justifies this separation for the additional endpoint pivots.

The final two table rows separately impose no true 018 (no 018 pairs, triples or mixed 016×018 records); no true 026 means T=0, **not** G026=0. Only in the last row are all raw 026s absent, hence also the remaining 026 support flags. They are independent applications of the 221-coordinate chart; the new triangle rows need not carry a nonzero coefficient for every branch bound.

Replay: `python -I verify.py ATLAS_DIR BASE_PY` on the same hash-pinned inputs as the preceding paper. No solver is used for verification. The graph is not ruled out by these necessary inventories.
