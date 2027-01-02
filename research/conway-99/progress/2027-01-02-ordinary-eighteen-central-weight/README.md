# Every coherent eighteen-family pays weight 111; perpendicular eighteen-families have 37 common triple sites

Zhang, Yongxian. Let eighteen ordinary 016 fields of an SRG(99,14,1,2) be oriented with every pair having real product +2. Let m(x) be their multiplicity at a vertex x. For the seven values 0 through 6 respectively put
```
w = (−5, −5, −3, 3, −3, 3, 5).
```
Then **Σ w(m(x)) ≥ 111**. This is a rank-free, palette-free inequality on the 99 physical vertices of one actual family.

Use the [eighteen-family incidence ledger](../2027-01-02-ordinary-eighteen-edge-ledger/README.md), which already proves that m≤6 and leaves 42 possible global budgets. The verifier independently replays all of its integer prices, retains the surviving vertex types in each budget, and applies 94 further marked-vertex exclusions with exactly the same physical columns and demands. For each budget it checks an integral price that contradicts Σw≤110: the new last coordinate is w(m), its target 110, with one positive slack column because 110 is an upper bound. No numerical solver output is taken as a proof.

Now suppose two such eighteen-families are mutually perpendicular, of multiplicities m and n. The real Gram of their 36 fields is two independent blocks 14I+2J. For the minus-four projector Q/63=(27I−9A+J)/63, project further off these fields. Its diagonal, multiplied by 3150, is
```
25(56−9(m+n))+9(m²+n²).
```
Indeed (14I+2J)⁻¹=(I−J/25)/14; oriented fields of either family everywhere agree in sign. Nonnegativity and m,n≤6 therefore give m+n≤7. For all these integer pairs the elementary inequality w(m)+w(n)≤6[m=n=3] holds. Summing twice the first theorem gives at least **37 vertices of simultaneous multiplicity (3,3)**. This in particular applies to the only rank-42 configuration at 36 ordinary axes, but does not presume it exists.

Run `python3 -IBu verify.py --up PATH/2027-01-02-ordinary-eighteen-edge-ledger` (the default is the adjacent upstream package). Standard-library Python 3.10+, integer arithmetic.
