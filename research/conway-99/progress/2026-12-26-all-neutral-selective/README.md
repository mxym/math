# A single real charge-one bank for every neutral repeat, with three selective 018 shells

Zhang, Yongxian

Use the original 016/018/026/337 four-family slots. Choose the founder once in each neutral-occupied slot: favor 016, then 018, then 026, breaking ties by a fixed total order. Let H count the distinct **actual** positive-charge-one fields W=d_p−f−g for all nonfounder *neutral* receipts there, not for the 337 additions; let H18 count those same fields receiving at least one 018/018 receipt. There is no absence, rank, or extension assumption in the following inequalities. Write RN for total neutral multiplicity minus the number of occupied neutral slots, O for the number of 018-occupied slots, and N for the number of unoriented genuine 018 lines. Then
~~~
X=18N−O,    X≤2H18,
RN ≤ 5H−3H18 without exclusions,
RN ≤ 4H−2H18 if there is no 337.
~~~
H18 is a *subpopulation* of H, not a second invoice to add to H. With no 026, all neutral repeats belong to this subpopulation, hence RN≤2H18. Only the cost-45, 47 and 51 charge-one shells can contribute to H18. Conversely not every field in those three raw shells issues a receipt. No global shell-supply upper bound is assumed.

**Why one bank works.** Two 016s and a mixed 016/018 cannot share a slot. For an extra 026 the construction, (W,p) inverse, and the unconditional four/five-root bounds are [proved here](https://github.com/mxym/math/commit/dc25cceedc991af5a7eeb55ca0be8349e261fc8d). For two arbitrary signed-unit neutral sources with m_i points of each sign, the identical proof gives positive mass s=m1+m2−3−c≤23, with c the number of opposite signed shared sites. Root-neighborhood values of W, the far integer obstructions and the inverse do not change. At an adjacent issuing root one source must still have a negative-shore degree-two center, as shown by the 14 support incidences. The added pair type 018/018 has independent shores, and so can never give such a center. The exact four/five-root checks therefore apply jointly to all neutral extras, **not separately to each source family**. The X pure 018 extras contribute exactly the excess over one founder per 018-occupied slot.

**Selective price.** On any common slot of an 018 pair signed positively at the root their inner product is j=7,8,10 and opposite signed overlaps vanish ([published signed support and slot theorem](../2026-12-25-all-rank-018-slot-and-support/README.md)). Consequently s=15 and W has exactly j−5 double sites (all others lie outside the shared root and four signed neighbors). Thus ||W||²=31+2j. For any r issuing roots of this particular *same* W, even if all the other founders or extras are 026 and even if 337 exists, let t be the number of edges inside the root set; t≤r. For positive and negative double counts a,b with a+b=j−5, the integer inequality
~~~
β(4r−2t,15−2a−r)+β(2t,r)+β(10r,26−2b) ≤ r(r−1)−t
~~~
allows r≤2. Here β(v,n) is the minimum sum of pair counts when v incidences are distributed on n sites. This proves the selective bound and both joint bounds.

**All of rank 38.** For D,N,T unoriented true 016,018,026 and B positively charged 337, the [original count](../2026-12-24-repriced-016-global-24671-47949-34330.md) gives R−B≥S−55,440, S=16D+18N+2T+B. Adding the two possible records per 337 increases excess by at most 2B, so RN≥R−2B≥S−55,440−B. In particular 5H+B≥S−55,440+3H18, or 4H≥S−55,440+2H18 when B=0. These are supply requirements; large H or B may meet them.

On the entire no-018 branch, including where **B>0**, a stronger restored tradeoff is
~~~
5H + 4B ≥ 98,344.
~~~
In the [published NB original-221 receipt](https://github.com/mxym/math/commit/a68488b9af226455188f6685bfc494ee81c56ca8), N=0 accounts for every face equality other than the single row B=0, whose coefficient is exactly −6785303/3315432. Move this row from the right to the left: without assuming B=0,
~~~
16D + 2T + (10100735/3315432)B − 55,440 ≥ 163024605331/1657716.
~~~
Replacing the coefficient by 4 produces an even integer on the left, hence at least 98,344. RN≥16D+2T−55,440 gives the advertised inequality. At B=0 the sharper four-root result gives 24,586 distinct fields, not merely 19,669. Neither this nor the three selected short costs closes an entire main branch.

Run `python3 -IB verify.py /path/to/NB.json` using the above unmodified published receipt. Its full 221-column identity can be independently replayed with its original Python script; this supplement verifies the degree/packing specializations and the exact face-row restoration.
