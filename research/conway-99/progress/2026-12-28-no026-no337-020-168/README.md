# No genuine 026 and no bad 337 forces at least 168 actual 020 axes

Zhang, Yongxian. In rank 38 with no signed-unit 026, let B be the actual bad-337 count and L the number of unoriented actual 020 axes. **If B=0, then L≥168.** This excludes the entire strip L≤167 of the first (+018,no026) entry on the B=0 face, not B=0 at higher stock. The [previous exact family](../2026-12-28-no026-no337-020-154/README.md) required L≥154.

The only new priced row in the whole bundle is the [unrestricted rank-38 odd finite character times real 018-split-vector inequality](https://github.com/mxym/math/commit/a834121d5c7d50444a921180bfca88e0e339f330):

    312 a8 +20 V(16,20,36) −8 V(20,22,30) +T1 −48 T0 ≥0.

Every one of the 24 certificates uses it with strictly positive multiplier. All other rows have the same geometric definitions, sources, and scope as the previous 154 proof. In particular D counts unoriented ordinary 016 axes, J=C222 counts original-native 22-cocliques only; the real Hoffman-transfer motif and variance bounds apply to whichever native blocks actually exist. None of the additional experimental higher-degree or mixed-stock rows is used.

To verify, suppose L≤167. The eight by three original D,J intervals partition exactly 6364 integer pairs with 1≤D≤148 and 0≤J≤42. In the cell D=2,J≤2 use the box Turán consequence Q≤5·167·L/12. Elsewhere we use the weaker consequence Q≤5·168·L/12, valid under the same supposition. The remaining cell D=0 is already excluded on all of B=0 by the [original-coordinate bound B≥2781](../2026-12-28-no016-no026-337-2781/README.md). Every strict certificate gives L>167. The smallest is the exact rational 861701924068165952105161661122103046 / 5131762820336808264169756341669043, not an assertion of realizability. On every cell other than D=2,J≤2 the certificate in fact applies under L≤168 and proves L>168.

Run python3 -IB verify.py in the repository or pass the explicit three files ATLAS.zip BASE.py STOCK.py. The verifier checks the exact source digests, all price signs, all 221 coordinate equalities in every certificate, full disjoint integer case coverage, and the strict lower bounds. Its 24 decompositions use 3044 nonzero multipliers. Floating-point searches are not part of verification.
