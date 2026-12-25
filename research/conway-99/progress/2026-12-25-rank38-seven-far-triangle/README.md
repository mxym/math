# Seven-palette 337 lower bound from the far layer of an actual root

Zhang, Yongxian

In the **rank-38** branch with genuine palette exactly **016,020,121,125,127,226,337**, the graphwide number B of actual (naturally oriented) 337 fields satisfies

**96,383 ≤ B ≤ 98,753.** In particular the prior weighted short-exchange demand Q≥2B−162162 gives **Q≥30,604**. No candidate graph or whole palette is excluded by the interval. This does not apply to all graphs with seven or more types. Genuine 026 is absent, not every raw nonunit square-26 field.

The earlier [two-sphere ledger](https://github.com/mxym/math/commit/b48b1e0a62e52e51afec9210b064d633a87d9b57) proves S∈{0,1} for the genuine extra native 123 count. If S=1, its stronger 96,968≤B≤98,399 remains unchanged. The new lower bound is certified in the S=0 case by a strict original 221-coordinate rational price between 96382.66685 and 96382.66686, improving the old integer floor 96,326 by 57. Neither the upper bound nor any impossibility claim is newly asserted.

## A constraint on the 84 far sites
Fix a graph vertex o and write N,F for the 14 near and 84 far sites. Each near site k has a unique mate in N (the link of o is a perfect matching). Each far site y has two distinct, nonmate parents in N. Every unordered nonmate pair is used by precisely one y. The three triangle kinds, apart from the 7 triangles meeting o, are as follows: 84 triangles with one near site and two far sites (six per near site), and 140 triangles entirely in F. There is no triangle with two near sites and a far site: adjacent near sites already have common neighbor o.

For y in F and k in N count the far neighbors of y with parent k. If k is a parent, the adjacent pair y,k has one common neighbor and this is far, since the mate of k cannot be the other parent. If k is not a parent but its mate is, that mate accounts for one of the two common neighbors, leaving exactly one far one. Otherwise precisely two common neighbors exist and both are far. Thus the count is 1 at four near sites (the two parents and their mates), and 2 at the other ten, totalling 24 incidences for the twelve far neighbors of y.

Classify the vertices by their signed field value. For each far color c and near color p, sum this identity over all far y of color c and all near k of color p. The first term on the left computed by interchanging the two adjacent far vertices is the sum over far sites v of (number of p-colored parents of v) times (number of c-colored far neighbors of v). Add the numbers of c-to-p parent incidences and c-to-mate-of-p parent incidences. The exact sum is twice the number of p near sites times the number of c far sites. Neither a sample graph nor an averaging assumption is used.

Introduce the numbers of near-far-far triangles for each near color and unordered far-color pair, and far-far-far triangles for each unordered far-color triple. They reproduce the original triangle moments by color. Around a near site its twelve far neighbors form six disjoint pairs. For any subset of far colors meeting m of these neighbors the number of crossing pairs is between (m mod 2) and min(m,12−m). For every ordered pair of far colors, each oriented far-far edge belongs to one triangle having its third vertex near or far. All these are necessary simultaneous linear conditions; they are not claimed sufficient.

## Exact replay
The earlier 369 complete field histograms and 10,839 rooted color signatures are imposed unchanged. In each relevant histogram choose one occupied color deterministically and enumerate **all** allowed signatures at the chosen root color. Every physical field has such a root. Seven new signed prices cover all 199 rooted alternatives they need across the four shell/sector pairs, alongside five earlier joint prices with 101 whole-histogram receipts. For each disjunct the verifier reconstructs the rows above, their predecessor rows, the physical atom recipe, the signed integer dual multipliers, and every finite variable cap. Integer residuals at negative coefficients are explicitly paid against the cap. The last rational identity is checked on all 221 original coordinates. No numerical LP runs in this verifier.

Use the atlas, base checker, geometry archive, prior 337-stock checker, physical-domain package, and Python-FLINT import directory from the two-sphere instructions. Add the two-sphere directory as the last argument. Its local rows and domain receipts are checked by hash. The old price-checker, physical-domain files and base ledger are also checked, not silently replaced by an LP output.

```
python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ STOCK_VERIFY_PY PHYSICAL_DOMAIN FLINT_PY TWO_SPHERES
```
