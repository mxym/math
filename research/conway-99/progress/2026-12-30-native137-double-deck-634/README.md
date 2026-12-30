# Thirteen signed-double shapes of 137 and a 634-field bound allowing 226

Zhang, Yongxian

At rank 38, suppose there are genuine 018 fields, but no ordinary 016 or genuine 020, 024, 026. There must be **at least 634 genuine 226 fields**. We do **not** assume that 226 is absent, that any individual 226 has a specified hat, that 121 is absent, or that the native Hoffman count J has any prescribed value. This strengthens mere presence in the [preceding palette exclusion](../2026-12-30-native137-palette-exclusion/). It is a lower bound, not an exclusion when sufficiently many 226s are allowed.

We use positive charge q for mass −11q, so d_x=(3I−A)e_x has (q,n)=(1,23) and pairing 7Y(x)+2q with Y. The following two double-site restrictions do not need rank, nativity, or a marker assumption.

* A 236 cannot have two negative doubles. If they are adjacent, correcting one by adding d_p gives a charge-three/norm-39 field with a negative triple, impossible since a second station addition yields charge four at norm ≤32<44. If they are nonadjacent, adding both station fields gives charge four and cost 36+46+4−40=46 with +1 at both corrected sites. This contradicts the positive budget Σ Z(Z+1)/2=(46−44)/2=1.
* A 339 cannot have two negative doubles either. If they are adjacent, one correction yields 446 with a negative triple, beyond its same budget one. For nonneighbors put Z=Y+d_p+d_q, so (q,n)=(5,57) and both values are +1. The field −1−Z has charge four, norm 57−110+99=46, and two negative doubles costing two against the budget one.

For an original-native 137 field put r=#(+2) and s=#(−2); ignore any other coordinates, including triples. As in the previous paper, positive doubles are independent, and when r≥2 at p,p′, S=d_p+d_p′−Y is a genuine unit native 123. Hence r≤2, and **every** negative double sees at least one member of {p,p′}, since otherwise S equals +2 there. Negative doubles are independent since correcting one would otherwise cause a negative triple in 236. Correcting one leaves all the other negative doubles there in 236, so the stronger restriction above gives s≤2. For s=2 at u,v the 339 field T=Y+d_u+d_v is +1 at u,v; it has only one remaining positive budget unit. For any positive double p, T(p)=2−#neighbors of p in {u,v}. Thus p sees at least one negative double and at most one of the r positive doubles sees only one. In particular the (2,2) type has three or four cross edges. These tests leave exactly **13 necessary shapes up to independent permutations** of the plus and minus sites. There is no assertion that all thirteen can occur.

For clarity the three linear inequalities used on these shapes are recorded below. Each count is of an **unordered** subconfiguration in the signed doubles of one field. Write N,P for the number of minus and plus vertices; B for the number of unordered plus pairs; F,E for the numbers of cross pairs with zero and one edge. Let A_x (resp. B_x) count triples with two minuses and one plus (resp. two pluses and one minus) and x cross edges. Direct evaluation on the thirteen shapes gives
~~~
2B+2A₁−2B₁+A₂−2B₂ ≥0,
N−F−E+2A₁+B₁+B₂ ≥0,
2−N−2P+F+2B+E+2A₁−B₁−B₂ ≥0.
~~~
The checker enumerates the elementary bipartite masks themselves, not a stored LP hull, and evaluates all three lines on each one. It sums the resulting inequalities over all original-native 137 fields. It also imposes the three vanished counts for a nonedge of two negative doubles in 236, an independent triple of negative doubles in 236, and a nonedge of two negative doubles in 339, from the rank-free proof above.

**Remaining rows and exact price.** The independent signed shapes are translated back to the ordered original station atlas exactly as in the preceding palette exclusion. The 016/020/024 shelf zeros are valid for actual neutral unit fields; at these norms a double would correct below the charge-one minimum. The checker removes the 226-specific zero assumptions. Its remaining specialized inequalities are the two [private-overlap and seven-family 022 counts](../2026-12-30-first-native-hoffman-dichotomy/README.md), the [unit-028 split refund](../2026-12-29-121-native-028-refund-prices/README.md), and the actual integer 022 count on splitting multiplicities. Their underlying geometry does not exclude 226: the 022 [overlap theorem](https://github.com/mxym/math/commit/2c0226ca6575a422a8a1372715de93accb266a63) and [double-seven local theorem](../2026-12-30-121-double-seven-box-excluded/README.md) state this explicitly. For the 028 refund one only needs the real orthogonality of splittings (no 016 and at least one of 020/024 absent), the all-rank unit-axis restriction to three orthogonal splittings, and native genuine-123 registration of a nonunit axis via d_p−X, none of which uses absence of 226. Likewise F≤1 follows from the genuine Fano-pair transfers (no genuine 020,024,026), and g≤1386 from the two 121s per physical edge in the absence of 024. Genuine 226 of cost 26 is automatically unit: a positive double corrects to charge one at cost ≤13, a negative double to charge three at cost ≤29.

Exactly 129 nonzero multipliers verify in all 221 original coordinates that
~~~
G226 ≥ 59557641350675516384 / 94071799519275029 > 633.
~~~
The number of physical fields is integral. No assertion about the formal support count, or about the full first entrance, is made here. Run `python3 -IB verify.py` in the repository tree, or provide the same six source paths as the preceding palette exclusion.
