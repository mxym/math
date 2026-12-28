# Three 026s on eleven positive pins cannot produce two ordinary 016 differences

Zhang, Yongxian

At every rank and with every palette, suppose three distinct genuine 026s are all positive on eleven sites Q. The [eleven-pin theorem](https://github.com/mxym/math/commit/17c1372ed784791ae2007c3000cd93e55678d15c) shows Q independent, puts their half squared distances r_ij in 8..13, and gives Σr≤29. In fact the three distances cannot include two eights. Consequently **without 018**, the only remaining three-source arrays are 8,10,10 and 8,10,11. Neither is asserted feasible.

Assume r_01=r_02=8. The two genuine ordinary differences f=y_1−y_0 and g=y_2−y_0 have scalar product 16−r_12. The universal ordinary pair bound |dot|≤4 requires r_12≥12, and r_12=13 would give absolute product three, which is also [excluded at every rank](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204). Hence r_12=12. The three differences have no doubled coordinates (cost ≤24 would otherwise station-shift to charge one of cost at most 19). Thus no two fields have opposite signs anywhere. Their positive shores are the common Q and two mutually disjoint private points E_i per source. Put N_i for its thirteen negatives.

Every two ordinary fields of product four meet in [exactly a full agreeing square, with no opposing common coordinates](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/). Orient f and g as above. Their two common negatives must be exactly E_0. Their two common positives are precisely N_0∖(N_1∪N_2); no private E_1 or E_2 is common to the two differences. The square joins each common positive to both common negatives. In particular E_0, E_1 and E_2 are all independent, each being contained in a shore of one of the ordinary differences.

Write t=|Γ(x)∩Q|, a_i=Σ_(E_i)t, the number of edges within either shore of y_i, and b_ij=e(E_i,E_j), W_ij=N_i∩N_j for each ordinary edge. For clarity, the [ordinary-difference counting argument](https://github.com/mxym/math/commit/54e07d231def2d9aa8fddc0da0f1d152a15ec7ba) here uses *only the single pair*:
```
Σ_(E_i) d_(W_ij) = a_i+b_ij;
16+a_i+a_j+b_ij−e(W_ij) = Σ_Q h ≤ 11+k,
```
where h is ordinary height, and k the number of the eight height-two sites in Q. It follows that max(a_i,a_j)+b_ij≤k−5≤3. If any of the four private points has t=0 then k≤6: each signed support site sees two distinct high sites. If all four have t≤1 then also k≤6. Indeed k=8 would put two neighbors in Q at each, and k=7 forces each to have t=1 and be adjacent to the omitted high site. Then a_i=a_j=2 forces b_ij=0 from the bound max(a_i,a_j)+b_ij≤2, so its four support neighbors are independent. This is impossible: their two positives have exactly one common negative neighbor on the eight-site shore, hence cannot both avoid two different negatives there.

At the central private pair E_0 the total number of incidences into N_0 is 8+a_0. Exactly four go to the two square sites outside W_01∪W_02. Summing the first pair identity over j=1,2 and allowing double-counted incidences into W_01∩W_02 gives
```
a_0+b_01+b_02 ≥ 4. 
```

It remains to bound t on the six private sites, without presuming a Hoffman set. Put u=1+(3I−A)1_Q−y_0−y_1−y_2. It has charge two, equals one throughout Q and has square 46: the norm of 1+(3I−A)1_Q is 330, its product with Σy_i is 231, and the latter vector has square 234−2(8+8+12)=178. Thus Σ u(u+1)=46−22=24, of which Q already uses 22. At each private site u=−t. Hence all six t are 0 or 1 except for at most one value 2 (no higher value is possible).

If either of the central t is zero, both ordinary pairs have k≤6, so a_0+b_01+b_02≤2, a contradiction. If both central t are one then at least one of the pairs contains no exceptional value, again forcing k≤6 and a_0≤1 against a_0=2. Otherwise the two central t are two and one, hence a_0=3. The unconditional bound max(a_0,a_j)+b_0j≤3 gives b_01=b_02=0, also contradicting the central lower bound four.

In the absence of true 018 there is no r=9, as that difference would already be a genuine unit. Since all r≥8 and their sum is at most 29, the two stated arrays follow. This excludes a complete necessary contact type, not all triples or the graph.

Run `python3 -IBu verify.py` for the finite integer checks.
