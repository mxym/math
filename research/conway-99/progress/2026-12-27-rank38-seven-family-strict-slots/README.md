# Seven families on the same 55,440 slots, with one joint charge-one cost

Zhang, Yongxian

For any hypothetical rank-38 Conway graph, take the actual 016, 018, 020, 022, 024, signed-unit 026, and 337 marks. Write B for the number of positive-charge 337 marks and N for the number of unoriented 018 marks. In the common slot ledger below let R7 be total records minus the number of occupied slots, summing **multiplicity minus one**, not unordered pairs. Then

| Domain | Seven-family excess | Original four-family excess |
| --- | ---: | ---: |
| Entire rank 38 | R7−B ≥ 15,304 | R4−B ≥ 2,987 |
| Entire rank 38, pricing 018 | R7−B+10N ≥ 44,516 | R4−B+10N ≥ 26,487 |
| No 018 (026 and 337 unrestricted) | R7−B ≥ 79,877 | R4−B ≥ 29,231 |

The last four-family number strengthens the [28,437 result](../2026-12-26-neutral-026-rooted-shelf/README.md). The seven-family and four-family excesses are **not interchangeable**. In particular a large R7 is not an upper bound on R4, and we do not assert that each extra short mark contributes repetitions whenever it occupies previously unused slots. No universal upper bound for the charge-one stock is known here. There is no rank-38 exclusion.

## The three added families: a strict physical receipt

A slot is a root p and four independent neighbors Q; the 14 neighbors span seven disjoint edges, hence there are 99·C(7,4)·16=55,440 slots. We keep every record of the [original account](../2026-12-23-rank38-four-family-overlap-2986/README.md). For an added signed-unit neutral field f with m=10,11,12 sites of each sign, and for each orientation separately, add only roots p with f(p)=1, the four neighbors in Q all equal to −1, and zero at the other ten neighbors. The four negative neighbors must be independent. Arbitrary four-subsets from larger sets do not count.

The sign shores are matchings (for 024 see the [previous single-field proof](../2026-12-21-n024-ten-positive-packing.md)). A short proof simultaneously covers all three costs. A triangle T of negative sites would give f+(3I−A)1_T of charge three and cost 2m−3<33, impossible since the total sum is −33. A negative induced path T on three vertices would instead give cost 2m+11≤35, yet its two endpoints both become positive. A charge-three integer field of sum −33 with at least two positive sites has squared norm at least 37. In these computations f·(3I−A)e_i=7f_i and ||(3I−A)1_T||²=21·3+2·3²−14e(T). Negate f for the other shore. The raw neutral costs ≤24 used below are all signed-unit by the usual station inversion.

Let e be the common number of edges on either shore (count cross incidences in both directions using Af=−4f). At a vertex outside the support let h be the identical number of neighbors on each shore. Counting edges to one shore gives Σh=10m−4e. A pair in that shore has 2 common neighbors, or 1 on its e edges. Since the shores are matchings, the same shore supplies none, and the opposite shore contributes (m−2e)·6+2e·10. Thus Σ C(h,2)=m(m−7)−9e, and consequently
~~~
0 ≤ Σ (h−1)(h−2)/2 = m²−19m+99−5e.
~~~
Therefore e≤1,2,3, respectively. At least m−2e positive sites are isolated on their shore; by Af=−4f each has exactly four negative neighbors and all other neighbors zero. A root fails independence only if it completes a triangle on a negative edge. Each of the e negative edges has exactly one common neighbor of its endpoints. Hence at most e more roots fail. Both orientations together supply at least 2(m−3e) ≥ 14,10,6 records respectively, even allowing empty or overlapping obstructions.

## One stock of actual charge-one fields; caps cannot be added

In every slot with a neutral record choose one founder f, favoring 016, 018, 026 before 020, 022, 024, breaking ties by a fixed order. For each further neutral g put W=(3I−A)e_p−f−g. The root and its four Q neighbors have W=1 and the other ten neighbors W=−1. Thus (W,p) recovers Q, the founder, and g, independently of the families and of any repeated occurrence of W. Let RN7 be the neutral-only excess and H7 the number of distinct actual W so obtained. Not all raw charge-one fields are in H7.

We claim that the [five-root and four-root checks](../2026-12-26-neutral-026-four-ticket/README.md) apply to this **entire single stock**. Here are all the inputs that could be affected by new contributors. For sources with m1,m2 points of each sign and c opposite-signed coincidences, the positive mass s=m1+m2−3−c≤23 (five near positive units and far negative source masses m1−4 and m2−4 before cancellations). The negative mass is s+11, all values have modulus at most two. If another issuing root q neighbors p, q is one of the four negative-source neighbors. At q the support incidences of the two sources in N(q) total 14: p counts twice, the unique triangle mate on pq counts zero, and each of the remaining twelve sites counts once by W taking only unit values at N(q). For source degrees i,j in their negative shores this total also equals 8+2(i+j), so i+j=3. Only a true 026 can supply a degree-two site and it has at most one such path center per shore by the [026 path theorem](../2026-12-20-unit-26-37-transport.md); 016,018 have independent shores and the three added shorts have matching shores. Therefore the issuing roots induce maximum degree two, and are independent if 337 is absent (a 026 path center produces an actual 337). This supplies the same constraints for every receipt simultaneously; the published remaining integer histograms and separating prices depend only on W and the issuing root set, not on the source families. In particular
~~~
RN7 ≤ 5H7   unconditionally;
RN7 ≤ 4H7   if B=0.
~~~
The stronger selective discounts are joint as well. Let H≤k be the subpopulation of H7 with an actual receipt whose sum of sign sizes m1+m2≤k. Let H18pure consist of fields with a true 018/018 receipt. The double-count of pairs of issuing roots on positive and negative single sites gives, writing r for their number, t for the edges among them,
~~~
β(4r−2t,s−r)+β(2t,r)+β(10r,s+11) ≤ r(r−1)−t,  0≤t≤r.
~~~
Here β(v,h) is the balanced integer pair minimum for v incidences over h sites; ignoring doubles only weakens this restriction. For s≤17 it gives r≤3 and for s≤20 it gives r≤4. The [pure 018 result](../2026-12-26-all-neutral-selective/README.md) gives r≤2 on H18pure even if other receipts on the same W have different source types; its double-site and own-shore hypotheses are unchanged. Since H18pure⊆H≤20⊆H≤23⊆H7,
~~~
RN7 ≤ 5H7−H≤23−H≤20−H18pure.
~~~
These are nested discounts, not independent budgets for each pair type.

Finally the 337 records can raise excess by at most 2B. Thus RN7≥R7−2B, giving 5H7+B≥15,304 in full rank 38 and ≥79,877 without 018 (the discounts are additive on the right). If B=0 instead, 4H7≥15,304 or 79,877 respectively. These requirements do not assert an upper bound on H7 or B.

## Original-coordinate prices and reproduction

Set D=L016, N=L018, T=L026−4G121 (genuine unoriented 026), and L020,L022,L024 the actual unoriented originals. Total records minus all slots give R4−B≥P=16D+18N+2T+B−55,440 and R7−B≥U=P+14L020+10L022+6L024. The six table entries are rational lower prices on P, P+10N, P under N=0, U, U+10N, and U under N=0; round upwards only after exact verification. We use the original 221 columns of the [unconditional incidence chart](https://github.com/mxym/math/commit/5cdcbc2a6f22936bd92a388c306e5910ccbbc4d1), never a contrast row requiring an absence. Only on the rows labeled no 018 are the 018, mixed 016/018, and triple-018 counts set to zero; no absence of 026, 337 or any of the added three short families is imposed.

```
python3 -IB verify.py source.zip base.py \
  ../2026-12-26-native-016-contrast/check.py \
  ../2026-12-26-rank38-three-shorts/verify.py \
  ../2026-12-26-rank38-three-stock-whole-rank/check.py
```

Use the [pinned atlas and base](../2026-12-24-rank38-global-small-shelf-prices/README.md) and keep the predecessor directories and original assets intact. Each line of prices.b64 is one exact gzip JSON receipt. The standard-library checker fixes their targets and scopes independently, checks the signs and all 221 coefficients, and exhausts the short-mass incidence inequalities. For the inherited elimination of six issuing roots and five independent roots use the linked four-ticket package's own verify.py and cert.json. No numerical optimizer enters verification.
