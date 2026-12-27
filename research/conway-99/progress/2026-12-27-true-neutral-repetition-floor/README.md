# Neutral-only repetition cannot be paid by 337: three original-coordinate prices

Zhang, Yongxian

For the actual six neutral families in the [strict seven-family slot account](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), let R_N be the sum of multiplicity minus one over neutral-occupied slots. R_7 analogously includes the 337 records, B counts positive-charge 337 fields. At Seidel rank 38:

| Hypothesis | Necessary physical count |
|---|---:|
| No 018; genuine 026 and 337 unrestricted | R_N ≥ 33,396 |
| No 018 and no genuine signed-unit 026 | R_N ≥ 58,259 |
| No 018 and no genuine signed-unit 026 | R_7−B ≥ 146,450 |

In the second line write m_s for the actual number of neutral records at each slot. There are only 55,440 slots. Therefore Σ_s(m_s−2)_+≥2,819, and in particular Σ_s binom(m_s,3)≥2,819. This does **not** say that 2,819 different slots contain triples: a highly occupied slot can supply more than one. In this branch the only neutral families are 016,020,022,024. At most one 016 can be present at a slot, so each such triple contains at least two of 020,022,024. These are necessary stocks, not a contradiction. The first line bounds **neutral-only** repeats without subtracting B; it is not the older R_7−B bound under the same hypothesis. The new R_N bound at no018/no026 is independent of the selected tree or source priority. No improvement of the unconditional 15,304 bound or full rank exclusion is claimed.

## Matching-shore source calibration, without 337 receipts in R_N

Let L_i count genuine **unoriented** neutral lines of squared size i=20,22,24. At each orientation f the number e of edges in the negative shore equals that in the positive shore. Write E_i=Σ_f e; C_i counts, again over **all orientations**, the negative edges whose unique triangle cap is positive. M_i is the count of distinct isolated positive points capping at least one negative edge, summed over orientations. P_i is the actual number of eligible (f,p) pairs, hence
```
P_i=iL_i−2E_i−M_i,        0≤M_i≤C_i≤E_i.
```
Indeed, by the seven-family theorem the shores are matchings with e≤1,2,3 for these sizes. The 2e positive endpoints cannot be used, each other positive point has exactly four negative neighbors and is disqualified precisely when it caps at least one negative edge. This argument works outside rank 38, without assuming any mark absent. For i=20,22, in fact C_i=E_i: same-shore triangles are impossible; if the cap of a negative edge is zero, translating f by (3I−A)1_triangle gives a charge-three field of square i+11 and with +1 at the former zero. Its sum is −33, so one positive alone requires square ≥35. At i=24 one must not throw away zero caps. Also P_20≤20L_20−(5/2)E_20. For a line with e=1, the opposite shore caps are both positive in their respective orientations. They cannot both lie on the opposite matched edge, or the edge between the two caps is in two different triangles. At least one of the two caps is isolated. This last upper restriction is separate; it is not used as a lower price.

In the original chart E_i=238392·atom(468,471,474) and C_i=238392·atom(3644,3647,3650) respectively. The first weights are 693 graph edges times 344; the latter are 231 graph triangles times three choices of positive cap times 344. The verifier independently reconstructs the marked atom labels from the original station atlas. All three norms are ordinary mod 7. The sign symmetry in the mark compression does not halve the physical count.

Use the older [physical 026 and 337 calibration](https://github.com/mxym/math/commit/4eaf12f9afc1d4d69b0f5907372c8deeea91748c). Write T for genuine unoriented 026; E for oriented true 026 negative-edge stock; B1 for path-marked 337 population and B2 for actual positive-zero-zero triangle marks in 337s. The signed-unit zero-cap bijection identifies B2 with zero caps of true 026 negative edges. No triangle can lie in a 026 shore, so at most E−B2 isolated positive roots can be lost to the remaining caps. Its exact formula yields
```
P_26 ≥ 26T−3E+B1+B2,
T=L_26−4G121,  E=238392·atom478−12G121,
B1=2860704·atom2813,       B2=238392·atom3703.
```
Put D=L_16, N=L_18, P_o=16D+18N+Σ_(i=20,22,24)(iL_i−2E_i−C_i). This P_o is a **lower bound** on the true eligible non-026 neutral source total. Then in all ranks
```
R_N ≥ P_o+26T−3E+B1+B2−55440.
```
If T=0, every positive 337 root is eligible, since any nonindependence of its four zero neighbors would be a positive-zero-zero triangle, producing a true 026 by the bijection. Independently of occupancy overlap across families, the whole seven-family ledger then has at least P_o+2B records on at most 55,440 slots. Thus R_7−B≥P_o+B−55440 in this domain. We did not add two different tree revenues or confuse different meanings of B2.

## Exact rank-38 replay

The three identities use respectively 128, 118 and 102 priced rows on all 221 original columns. The source data and validated [three-stock whole-rank checker](../2026-12-26-rank38-three-stock-whole-rank/check.py) supply the original cone. The additional selected rows are the named whole-rank marks and moment prices of the [seven-family verifier](../2026-12-27-rank38-seven-family-strict-slots/verify.py), together with the physical shore-edge caps. For example the row unit26 is T−b[3] on angle-three 016 pairs, not an assumption of 026 absence. The only absence equations needed are 018 and its pair counts for all three targets and T=0 for the last two. No assumption on Fano counts, 121, 125, or 337 counts is made. Exact rational lower bounds before ceiling:
```
37849379331/1133362
1018138550192/17476305
17395627204396/118782721
```
Run `python3 -IB verify.py source.zip base.py ../2026-12-26-rank38-three-stock-whole-rank/check.py ../2026-12-21-rank38-five-support-54/station-atlas.tar.gz` with the [pinned original source archive and basis](../2026-12-24-rank38-global-small-shelf-prices/README.md). The frozen verification uses only the Python standard library. All orderings of which neutral receipt to retain produce the same R_N on this actual slot population.
