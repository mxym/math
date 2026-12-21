# True-good edge stock and usable-path parity on the terminal face

Zhang, Yongxian

The notation follows the [complete native 137 ledger](../2026-12-21-last-six-H0-101856/native137-complete-double-ledger.md) and the [usable D0 proof](../2026-12-21-last-six-H1-Q02/usable-D0.md). No negative-triangle condition is used.

## The parity price

At an independent positive root of a \(J_0\) field there are four zero neighbors. Those not paired to a negative mate occur two at a time in the matching link. Consequently any odd number of shared zero flags at that root having negative link mates requires one private flag counted in \(V_s\). A \(P\) flag toggles both endpoint bits, an \(F\) flag toggles exactly one endpoint bit, and a \(D\) flag neither. For the unordered profiles \(DDD,DDP,DDF,DPP,DFP,DFF,FPP,FFP,FFF\) the minimum number \(b\) of odd roots is \(0,2,1,2,1,0,1,0,1\) by those updates. For \(DDM\), the only profile with \(M\), the two incidences at each of its endpoints cancel, and \(b=0\). For each such non-D0 field \(3-2b\le d+(3/2)f+m\). The \(PPP\) fields are precisely D0 and are not included in the loss. Their own unmatched private root spends two private flags, losing at most four usable orientations. These reserves are disjoint from the non-D0 odd-root ones and the usual two double-mate flags per \(Q_0\). Therefore
\[
u\ge3J_0-D-\tfrac32F-M-2V_s+4Q_0 .
\]

## The K-good edge price

Every saturated true 236 \(g\) has three isolated positive matching edges and one positive isolate \(q\). For \(P\) its positive shore, the fold \(w=D_P-2g\) has charge three and norm 39 and \(w(q)=1\). If a matching edge had a zero cap \(x\), then \(w(x)=-d_P(x)\le-2\). A value at most −3 exhausts defect 6 before counting \(q=1\); thus \(w(x)=-2\), \(d_P(x)=2\), so \(x\) misses \(q\). The station row is \(Aw(x)=2\), but the remaining defect permits at most two \(+1\) sites and no positive double. Both positive sites must therefore meet \(x\), a contradiction. Thus each saturated \(g\) contributes three genuine negatively capped isolated-edge flags.

A single-path usable oriented 028 supplies at least two negatively capped isolated-edge flags that reverse to *nonsaturated* genuine 236s: with four positive edges its two private pairs must both be nonsaturated since the opposite side has no fifth edge; with five edges the standalone fifth edge has a negative cap at the opposite root center, retaining the two isolated opposite leaves, and at most one private pair can be saturated. Each reflected 236 and its marked edge retrieve the original orientation, so these marked flags are distinct, including across signs, and disjoint from the saturated flags. There are at least \(2u-p_{\rm all}\) such orientations.

The [baseline \(K\) rebate in §4 of the ledger](../2026-12-21-last-six-H0-101856/native137-complete-double-ledger.md#4-the-same-direct-false236-k-rebates-in-both-uses) excludes \(2P+F+4M+3E+G\) disjoint marked flags on false 236s. A true 236 with a whole positive three-path has negatively capped edges on that path: if the cap of edge \(xy\) were zero, \(D_{\{x,y\}}-g\) would be neutral native 028 of norm 28 with two negative doubles, at the cap and at the other positive leaf, contrary to the raw-028 classification. Neither cap can be positive. Such a field thus gives two additional genuine \(K\)-flags which are not isolated and cannot pay any of the earlier marks; they are disjoint from the false 236s. For \(Z\) the true 236 whole-path population the complete bound is
\[
3s+4u-2p_{\rm all}\le K-2P-F-4M-3E-G-2Z.
\]
In addition \(2s\ge3S-n+Z\): saturated fields have one isolate, the \(Z\) fields have four, and other nonsaturated fields have at least three. Combining this with \(p_{\rm all}\le P+s_Q\), the parity price and \(V_s=W-Q_0+2s_Q-n\) gives the second exact linear row in the accompanying verifier. No fifth-edge *overrun*, one-sided mark, or extra \(G337\) estimate is used.
