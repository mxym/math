# An all-size short-exchange price without a tight-subset hypothesis

Zhang, Yongxian

In rank 38 with no genuine unit 026, for **any** m distinct actual 337s with the same positive pair, their weighted short-exchange count satisfies
  
    3 Q_m ≥ 7m−137.

This supplements the [earlier prices](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) Q_m≥m−18, 2Q_m≥3m−55 and Q_m≥2m−38. In particular Q_26≥15, Q_27≥18 and Q_30≥25, previously 14,17,24. The six-group restrictions below at m=22,23 also apply without any tightly priced 21-subset or absence of genuine 024. On the seven-marker face the whole graph now needs Q≥35,152, or ≥17,576 distinct short pairs; if S=1 it needs Q≥36,578, or ≥18,289 distinct pairs. These numbers use the [lower bounds B≥96,443 / 97,054](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29). These halved-weight bounds are not the best unweighted bounds: the old Q_19≥1 means the graph of genuine short pairs has independence number at most 18 in each fiber. Turán gives N_m≥T_18(m)≥m−18, hence N≥B−18·4158≥21,599 (S=1: 22,210). Neither stock counts distinct difference axes or proves nonexistence.

## Exact five-anchor ledger

For two fields put w=(r−19) modulo seven in 0..6, W=Σw, and L_actual=Σ(r−19); then W=L_actual+7Q. The earlier four physical support blocks give the explicit upper L(m). The actual residues have norm five in a nondegenerate square-determinant six-dimensional seven-space. Let k be the largest size of an orthogonal subfamily. For k≤3 use Turán W≥T_3(m). For k=4 use the original circle comparison. For k=6 use the absolute digit/sorted line multiplicity price from the [tight-fan theorem](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4), including either sign of an anchor. Only k=5 needs a new argument.

Among orthogonal five-tuples choose one maximizing the sum of the multiplicities of its five **oriented** residues. Sort their duplicate counts d_i, excluding one chosen representative each. Complete the five anchors to a norm-five orthogonal basis, and record each outsider by its six digits a_i=−v·e_i in 0..6. These satisfy Σa_i²≡4 modulo seven. Its cost to the five anchors and their exact oriented duplicates is Σ_(i≤5)(1+d_i)a_i, and the cost between two outsiders is (4Σa_i a'_i) reduced to 0..6. The five anchor lines alone cost Σ d_i(d_i+1) in this oriented convention; any opposite copies are still counted among outsiders.

Here is the useful replacement restriction: if an outsider has exactly one nonzero *first-five* digit, at position i, its oriented multiplicity is at most 1+d_i. Otherwise replace e_i by one such field: this is an orthogonal five-tuple of strictly greater total oriented multiplicity. This works also for an opposite copy, and is applied independently at each actual residue, not at each absolute-value pattern.

By the five-anchor residue circle there is no anchor cost one. Class C has anchor cost two (two ones and nonzero last coordinate); class H costs at least three. For fixed (d,c,h), first apply the proved old class and induced-subset Turán bounds, including the [five-anchor C/H improvement](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4): each H paying only three at the anchors has positive weight to every C, and an H paying more already supplies the extra one. Drop the corresponding combined cost if it is replaced by an induced weight bound; this is exactly the partition prefilter in the earlier checker. Nothing feasible is deleted by this prefilter.

Generate all actual residues with the required six-digit square sum. In each retained box enumerate nondecreasing multiset selections with the exact pair costs. A candidate is discarded if its anchor costs together with the least remaining C/H costs and the obligatory T_5(c+h) for pairs among *all* outsiders exceed the budget. At a partial selection current costs include interactions with already chosen fields. Two further rigorous lower bounds for a continuation are (i) minimum current cost in each class times its remaining population, plus T_5 of the remaining population; (ii) within each class take the required least marginal charges from all candidates, respecting the single-support ceiling. The j-th further copy of one candidate costs its current charge plus 2(j−1). In (ii) there is no additional Turán charge and interactions between distinct future types are discarded. Only a surviving full multiset would count as a possible leaf. There are none in the following five-anchor ledgers.

| m | trial Q≤ | allowed W≤ | retained five-anchor inventories | six-anchor result |
|---:|---:|---:|---:|---|
|22|6|63|26|only unsigned counts (2,4,4,4,4,4), (3,3,3,4,4,5), (3,3,4,4,4,4); same-oriented in every group|
|23|8|68|17|only (3,3,4,4,4,5) or (3,4,4,4,4,4); same-oriented in every group|
|26|14|87|73|none|
|27|17|94|106|none|
|30|24|109|1|none|

At 22,23 the six-anchor slack is less than the penalty 3(n_min−1) for opposite copies, so all retained groups truly are oriented and no off-axis fields remain. Neither of those two family sizes is ruled out by the table. The proof uses the weaker original L(m) even at 22,26,27.

For m≤17 the new linear bound is automatic. For 18≤m≤32 combine the preceding improved entries with the [older full list and Q_24≥11,Q_25≥13](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4). For m≥32 average Q_32≥31 over all 32-subsets. Each physical pair appears with probability 32·31/[m(m−1)], so Q_m≥m(m−1)/32, and 3m²−227m+4384 is positive by its negative discriminant. Summing over all 4,158 choices of the unordered positive pair gives 3Q≥7B−137·4158.

## Three improvements to the actual support radius sum

Also, without a tight subset: L_actual≤20 at m=22, ≤−12 at m=26 and ≤−26 at m=27. At the previous upper endpoints use D=3I−A, with the actual opposite hats H negative in every source, and form the following integer fields:

| m, old L | physical field (subtract the sum of all m sources in each row) | charge, norm squared, values at (P,H) |
|---|---|---|
|22,21|9D_P−5·1−Σb|(−3,37,0,−1)|
|26,−11|11D_P+D_H−6·1−Σb|(0,12,−1,+1)|
|27,−25|12D_P+D_H−6·1−Σb|(−1,19,+1,0)|

The negative of the first is a genuine 337 with its two positive sites precisely H; their common neighbors P are both zero, impossible without true 026 by the [opposite-hat theorem](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109). The second field is nonzero by its displayed corner values, below the neutral minimum 14; the third is below the charge-one minimum 21. The table follows from familiar corner products and ||Σb||²=18m²+19m−2L_actual. The [true signed-unit test for charge three, cost 37](https://github.com/mxym/math/commit/d7963e4ff2600e747f99130e59685d79ed7bd1f8) does not assume any symbol-level normalization.

Reproduce with Python 3 standard library and the pinned older short-circle checker:
  
    python -I verify.py /path/to/short-circle/verify.py
