# What every Fano pays in the two-common-tip bound

Zhang, Yongxian

Continue under the hypotheses of the [390 bound](https://github.com/mxym/math/commit/52bd19e980cbc13d8e53f972a8324f7bfa10691c), including absence of a genuine 018, so that distinct Fanos and 016s cannot share a rooted triple. Let L be the number of all physical unoriented Fanos, L0 those orthogonal to the native 123 Y. Then
```
D + 0.1302 L + 0.744792 L0 ≤ 390.861061.
```
All finite decimals are exact. In particular D=390 and L≥7 are incompatible.

A real Fano has two seven-point independent shores and bipartite incidence masks given by cyclic translates of {2,4,5,6} modulo 7. Every two points in one shore have exactly two common neighbors in the other; no exterior point sees two same-shore sites. Use every restriction of the signs of Y to this 14-point core with six total Y-positive sites, independent positives, at most one Y-negative edge and the same exact inside-neighbor/exterior-deficit necessary tests as in [the 27-slot Fano proof](https://github.com/mxym/math/commit/95ed1412e2d475c36e4d4a8670f7c376df6f626c). Do not remove any class using an unproved shell test. Of 56,155 necessary signed restrictions the native angle is a multiple of seven, hence 0 or ±7; collapsing by inventory and angle class leaves 51 price columns.

For a Fano core the 56 actual root triples, all four ordered-tip charges on each directed separating nonedge, and their refined two-common-tip colors may be inserted in the corresponding joint 016/Fano budgets. There are no exterior deficient same-shore pairs here. To see the fine prices apply, the recovered real label (x,q) determines its common pair u,v, and the directed (p,q,x) receipt pins the three transversal tips p,u,v at x. Identical physical triples cannot belong to two different Fanos or to both a Fano and a 016 on this no-018 face ([disjoint-hole theorem](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba)). The previous [Fano/nonedge price](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e) justifies the additional uncolored per-pair costs of four. No terms from sole-016 station, edge or defect budgets are extended to Fanos, nor are penalties attached to any star/reciprocity rows.

The verifier reproduces the full integer objective and integer shortfall correction of the 390 certificate, and computes the additional charges. Minimum prices in units of 1/12,000,000 are 10,499,904 when orthogonal and 1,562,400 otherwise. Run `python3 -IB verify.py` with Python, NumPy, SciPy sparse and Node.js; no optimization is required.


Independent cold replay confirmed the complete 56,155 restrictions, 51 source columns, and both exact integer Fano minima including the original shortfall allowances.
