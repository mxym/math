# A fixed native Hoffman block: genuine 337-to-135 flags versus the extra native339 population, without assuming it empty

Zhang, Yongxian

On the rank-38 last-six face \(\{016,020,125,127,226,337\}\), fix **any actual original-native-zero** 22-coclique \(K\). Write \(H=C222\), \(L=C339-231-22H\), with positive-charge raw marks counted once. Let \(M\) count the physical genuine 337 fields whose negative shore meets \(K\) in twelve sites and whose positive pair misses \(K\). Then
\[
 M+320L\ \ge\ \frac{525485463680}{49588049},\qquad
 M+400L\ \ge\ \frac{92594627}{7601}.
\]
Thus the integer lower bounds on the left are **10,598 and 12,182** respectively. There is no requirement \(L=0\) or \(H\le6\), nor any assumption on positive-pair overlaps or the negative triangles of 337. One actual \(K\), hence \(H\ge1\), is needed. The second bound is the stronger of these two at integer \(0\le L\le19\), the first at \(L\ge20\). The earlier \(L=0\) result, **12,602**, remains better at zero. If \(L\le10\), then \(M\ge8,182\); if \(L\le33\), then \(M\ge38\). In particular if any actual native \(K\) has no such flag, \(L\ge34\). For fixed \(K\) these are distinct unit135 targets via \(b\mapsto b+1_K\). When combining several blocks, the earlier at-most-two inverse price applies, not an unproved cross-block injection. Nothing is asserted about a missing block when \(H=0\).

## Exact change to the fixed-block proof

Use the angular conventions, Cauchy, translations by \(-1_K\), one-site scalar atlas and rank-44 / rank-48 harmonic equations of [the fixed-block calculation](../2026-12-21-hoffman-fixed-native-n12-12602/README.md). The portable script includes a standalone copy of all needed finite-series and angle-row construction. In particular the integer angle is \(s=(-b(K)-4a)/7\); its harmonic linear product is \(s+2a/9\), not \(s\). The required 337 flag is precisely \(s=0\). Under the last-six face native014 remains empty, so distinct native 22-blocks intersect in one or eight independently of \(L\). Write \(0\le\delta\le H-1\) for the one-overlap degree of this fixed \(K\). The native-222 counts at \(s=2,0,-1\) therefore remain exactly \(1,H-1-\delta,\delta\).

The 231 literal native339 triangle fields and the \(22H\) distinct native339 fields having a positive double remain actual disjoint subsets. Exactly 154 of the triangle fields meet \(K\); the angular formula for a double mark \(d_p-1_J\) is \(s=(|J\cap K|-8)/7-\mathbf1_{p\in K}\). Hence the literal-plus-double lower populations at \(s=1,0,-1,-2\) are \(22,\ 77+14(H-1-\delta),\ 154+8(H-1-\delta)+21\delta,\ \delta\). Impose these as **lower bounds**, not equalities; the sum of the nonnegative extras over **all angles** is \(L\). Likewise the 99 literal native123 stations give lower counts 77 at \(s=0\) and 22 at \(s=-1\), rather than exhausting the native123 population. The number \(T=C123-99\) of the remaining original-native true123s satisfies \(0\le T\le L\): the previously proved native positive-edge transport gives \(L\ge T+E\), with \(E\) their nonnegative positive-edge inventory (see the [native stock statement](../2026-12-21-native339-empty-Hoffman-four-six/README.md) for the inverse and the zero-native014 scope). This is imposed as \(C123-C339+22H\le-132\). No fixed-angle equality distributing those extras, and no \(L=0\) bound on \(H\), is retained. \(L\) is a graph-wide native census and \(M,\delta\) are for the given physical block.

## Reproduction

Run \(\texttt{python3 verify.py PATH/TO/station-atlas.tar.gz}\) with the archived atlas from 2026-12-21-rank38-five-support-54 (SHA256 106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5). It requires only the Python standard library, reconstructs 179 columns, 192 equalities and 476 inequalities and reads dual320.json.gz and dual400.json.gz next to the script. For each target separately the 147 nonzero rational multipliers consist of 136 exact equality weights and 11 nonpositive weights on the \(\le\) rows. Every individual residual is checked nonnegative; the remaining scalar entries can lie only on genuine nonnegative count coordinates. The script verifies both rational constants exactly, rather than accepting a solver status or comparing decimal objectives.

The [standalone replay package](hoffman-n12-general-replay.tar.gz) has SHA-256 `9ec093dc240e12655a1916366d503443def1af8a178d35e4a0f7fbf9168284c2`. Both certificates have also been replayed against the [published station atlas](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz) as packaged.

## A lower bound relative to the entire 337 population

For the same fixed \(K\) and the same hypotheses, a third exact certificate gives
\[
 M+400L-\frac{G337}{10}\ \ge\ \frac{2663832}{17275},
 \qquad 10M+4000L\ \ge\ G337+1543 .
\]
Here \(G337\) counts actual positive-charge true337s over the whole graph, not a count divided by 344 or averaged over maximal extensions. For \(L=0\) this forces strictly more than a tenth of all true337s to make the marked transfer at **each** actual native Hoffman block. Combine it with the previous absolute lower bound of 12,602 rather than discarding that bound. It still has no implication if there is no native Hoffman block.

To check the third certificate, extract the original replay archive, put [verify_tenth.py](verify_tenth.py) and [dual-tenth.json.gz](dual-tenth.json.gz) beside its verifier, and run \(\texttt{python3 verify\_tenth.py PATH/TO/station-atlas.tar.gz}\). This rebuilds the same 179 columns, checks both earlier certificates, and applies a third 136-equality, 11-inequality rational dual to the indicated population-relative objective.
