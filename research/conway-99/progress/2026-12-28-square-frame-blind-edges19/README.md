# The full eight-station square frame admits at most nineteen blind-to-blind edges

Zhang, Yongxian

In every SRG(99,14,1,2), let S be an induced square, C its four edge caps, c the number of adjacent pairs in C (only opposite cap pairs can be adjacent), and W the sites outside S∪C that miss *all eight* anchors. Put n=|W| and e=e(W). With c=0:
```
 e≤19;   e=19 requires n=19.
 n≤18 implies e≤18, and n≤16 implies e≤17.
```
This is about *all* edges induced on the actual W, independent of markings or rank. No candidate graph was selected. In particular if R counts all admissible physical square/middle-edge frames from the 125 ledger, even without requiring the middle edge cap to be square-blind,
```
 R ≤ 19S0+10S1+5S2 = 39501−27Π+4S2,
 R ≤ 18S0+10S1+5S2+X19 = 37422−24Π+3S2+X19,
```
where S_j counts physical squares with j adjacent opposite-cap pairs, Π is the physical induced prism population, and X19 counts the uncovered squares (c=0) with n=e=19. One may reduce each right side by one per doubly covered but non-grid square as in the existing c=2 result. The seven- or eight-field support lines and the number of actual 125s are not being conflated with R.

**Baseline.** The [eight-anchor Schur bound](../2026-12-22-native125-square-inverses/) gives n≤19−3c and 2e≤3n−γ_c n² with γ=1/23,2/19,1/5. For c=0 and n≤19 its right side is increasing. Thus e≥20 would require n=19, e≥19 would require n≥17, and e≥18 would require n≥16. The upper bounds 10 and 5 at c=1,2 remain available.

**Short integer obstruction.** Write D_X=(3I−A)1_X; it has charge |X|, and the all-ones vector has charge −9. Assume c=0 and define
```
 Y=D_W−a D_S−2 D_C−1.
```
This is an actual integral station combination of charge q=n−4a+1. At all four square corners Y=3−a; at each cap Y=2a−7. For the norm, D_S²=60, D_C²=116, D_C·D_S=−24, D_W·D_S=D_W·D_C=8n, and D_W²=21n+2n²−14e. Also any charge-q vector has sum −11q, so every integral charge-q field satisfies its mass bound Y²≥11|q|; for q positive, Y²−11q=Σ_i Y_i(Y_i+1). Each marked +1 costs two units of this nonnegative integer budget. The four critical evaluations are:
```
  (n,e)    a    q    Y²    values at roots/caps   obstruction
  19,20    4    4     46          −1,+1          46−44=2 < 8
  18,19    4    3     39          −1,+1          39−33=6 < 8
  17,19    3    6     58           0,−1          58 < 66
  16,18    3    5     43           0,−1          43 < 55
```
The table and the monotone Schur bound prove the assertions without an LP or approximation. Each nonedge is a diagonal of exactly one square, giving 2079 squares. Marking a prism face yields S1+2S2=3Π, giving the displayed global bounds.

For the only remaining nineteen-edge case, Y at a=4 has charge four and norm 60, with those same four positive caps; their eight units leave just eight further units of defect on the 91 external sites. In particular Y(w)=2−deg_W(w) for w∈W and Σ_{w∈W}Y(w)=0. These are constraints, **not** a proof that all degrees are two, nor that any such square extends to a graph. Run `python3 -IB verify.py` for an independent standard-library Gram and range check.
