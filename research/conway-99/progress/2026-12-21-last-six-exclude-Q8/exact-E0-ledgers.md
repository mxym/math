# Exact E=0 ledgers for the good 028/236 edges, isolated sites, and 339 zero triangles

Zhang, Yongxian

Scope: terminal rank-38 six-type face, \(H=0,E=0\), arbitrary negative-triangle counts. \(T\) counts actual nonstation native unit123s; with \(E=0\) every such positive set of six is independent and its negative set of seventeen has precisely one edge. As in the existing ledger, \(S\) counts genuine directed native236s, \(n\) their positive-isolate flags, and \(Z\) those with a whole positive P3. The genuine 236 positive graph is either a matching and isolates, or one P3 and four isolates. \(R\) counts raw native028 positive-single edges and \(R_u\) its true-unit restriction. \(K\) counts actual raw native236 (++−1) triangle flags with the positive edge unordered, and \(X\) raw native339 (+00) flags with the positive marked site. \(P,F,D,M,J_0,J_1,Q_0,Q_{\rm adj},G\) retain the published meanings. Put \(F_Q\) for the actual failed shared-zero path marks from \(Q_0\); each \(Q_0\) has at most one shared zero and \(F_Q\le\min(Q_0,G)\).

## Removing the false 028 edges exactly

When \(E=0\), all false native028s have one double and are, up to the sign with that double positive, \(f=d_p-h\) for a true123 \(h\) and one of its six positive sites \(p\). These are all distinct and read back \(p\) from the unique \(+2\), then \(h\); the two signs are disjoint. The positive singleton shore is the eleven old negative sites missing \(p\); the other singleton shore is the five remaining old positives and the eight old zero neighbors of \(p\). The latter counts follow from the isolated-positive row: \(p\) has six old negative and eight old zero neighbors.

The sole old negative edge \(xy\) has two ends each seeing three old positives. Their union has size six except when its cap is positive, in which case its size is five. Thus the sum over \(p\) of the first singleton shore's internal edges is exactly one when the old negative edge has a positive cap and otherwise zero. On the other singleton shore, the edges among old zero neighbors of \(p\) are precisely the zero-zero pairs in its neighbor matching. With six negatives and eight zeros this is \(1+c_p\), where \(c_p=1\) if and only if \(p\) caps the old negative edge. The old positives are independent. A mixed old positive/old zero edge occurs once at each endpoint of one of the nine two-positive zero witnesses of \(h\), so there are exactly eighteen such edges over all \(p\). No zero sees three old positives by the [established two-positive witness bound](../2026-12-21-last-six-H1-Q1-no-T2/native123-nine-slots.md).

A true123 negative edge has cap either positive or zero. Adding its two stations gives a native339 with the endpoints positive; a negative cap would create a negative triple exceeding the defect. A positive cap gives genuine \(J_1\), a zero cap \(Q_{\rm adj}\), and their unique positive edge reverses the transform. Thus the aggregate number of positively capped old negative edges is exactly \(J_1\). Across both orientations of the nonunit 028s their raw positive-single edges sum to \(24T+2J_1\). Therefore
\[
R_u=R-24T-2J_1 .
\]

## The genuine isolated-good correspondence and the exact X stock

If \(e\) is a true028 isolated positive edge with negative cap, then \(g=D_e-f\) is a true236 with the same isolated positive edge and negative cap. Conversely \(f=D_e-g\) recovers a true028 from a genuine236 with such an edge. Indeed the cap is the unique outside two-touch and remains negative; another old positive is not adjacent to the marked endpoints, and all remaining entries stay in \(\{-1,0,1\}\). The marked endpoints are positive in each inverse from the appropriate charge and station row. All the marked edge counts below count this involutive correspondence once in each shell.

The true028 isolated positive edges with **zero** cap correspond exactly to raw339 (+00) triangles with isolated positive \(p\) and both zero neighbors private to \(p\). The reflection is \(h=D_{\{p,y,z\}}-f\) when \(p\) is the 028 zero cap, \(y,z\) the edge endpoints. The cap becomes an isolated positive; the endpoints are zeros and cannot see another positive of \(h\): a positive outside the triangle would have to be an old negative missing all three marks. Conversely reflecting such a private zero-link triangle at the isolated positive gives the true028 edge and zero cap. Each outside vertex touches at most one marked triangle vertex, so all entries remain signed units, except that a \(Q_0\) negative double is adjacent to \(p\) and becomes positive single; it misses \(y,z\) by the same no-two-touch property. The zero cap and edge uniquely recover the old marked triangle. Literal 339 triangle stations have no isolated positive; the raw positive-double Hoffman family is empty at \(H=0\).

It remains to subtract from all \(X\) (+00) flags the ones at a nonisolated positive and the ones involving a shared zero. Define \(X_{\rm ni}\) to be the actual first block. At the adjacent positive endpoints of \(J_1\) there are at most two zero neighbors per root, and at a \(Q_{\rm adj}\) endpoint at most three, by their site rows; hence at most one zero-zero link edge per endpoint. Thus \(0\le X_{\rm ni}\le2(J_1+Q_{\rm adj})=2T\). At an isolated root of \(J_1\) there is no shared zero with another positive: reversing its unique positive edge \(uv\) gives an independent-positive true123; a shared zero seeing \(u\) and the isolate \(q\) would become an old positive adjacent to \(q\). It cannot touch both \(u,v\), because the unique cap of their edge is negative. Thus \(G\) is exactly the total of shared-zero marks on \(Q_0\).

A P mark's shared zero has both link mates negative; a failed F mark has exactly one zero link mate, so produces precisely one unusable (+00) flag; the M shape has both link mates negative at each endpoint for each shared zero. For \(Q_0\) the same single-zero distinction applies: its unique negative double is the other common neighbor of the positives and cannot touch the shared zero (an adjacent pair with two common positive neighbors would violate \(\lambda=1\)). Reflecting the three-path cancels that double. Two zero edge caps would leave two negative doubles, impossible for the native 028 shell with \(E=0\), whose false fields each have just one double. Hence a failed \(Q_0\) path contributes exactly one nonprivate (+00) flag; the rest are productive. The no-DFF and M classification ensure no double count of shared zero triangles. These are disjoint from the nonisolated root flags. Thus the exact true cap-zero and path stocks are
\[
X_{\rm true}=X-F-F_Q-X_{\rm ni},\qquad p_{\rm all}=P+G-F_Q .
\]
Consequently \(R_{\rm good}=R_u-2p_{\rm all}-X_{\rm true}\) exactly, since the only positive edges of a true028 are isolated edges and the two edges in a whole P3, whose caps are negative by productive path transport. In T=0 these formulas simplify to \(p_{\rm all}=P+G,\ X_{\rm true}=X, R_u=R\).

## Two exact 236-side counts

The true236 (++−1) inventory equals \(R_{\rm good}+2Z\): the two P3 edges are negatively capped but not isolated. For if \(g\) has such a path, \(D_{\rm path}-g\) is charge one norm 23 with two positive leaves, hence genuine123; a zero cap in \(g\) would become a negative double, impossible. A positive cap would make a positive triangle, also impossible.

The remaining (++−1) flags occur in raw236s with a unique negative double, \(g=h-d_p\) with \(p\) an isolated positive of \(h\). The negative double reads \(p\) and \(g+d_p=h\). At \(E=0\) the other nonunit raw236s are either the literal adjacent-pair stations (no positive singles) or \(h_{123}+d_i\) for an old negative \(i\) (its old positive singles form an independent subset). A positive edge of \(g=h-d_p\) is either two old zero neighbors paired around \(p\) (then cap \(p\) now \(-2\), not counted), a shared zero neighbor and an old positive, or an old positive edge. The shared flags contribute respectively 2 for P, 1 for F, 4 for M, and \(2G-F_Q\) for \(Q_0\); these are the two possible choices of isolated positive pivot at the endpoints, retaining only the negative cap. A true old \(J_1\) contributes also its existing adjacent positive pair when its isolated positive is shifted: its cap misses the isolate, since in the reversed 123 both those sites were old positives in an independent shore. There are no remaining shared flags from J1 as checked above. Thus
\[
K=R_{\rm good}+2Z+2P+F+4M+2G-F_Q+J_1.
\]

For the second count, a genuine236 isolated positive edge has zero cap iff its reflection at the edge-plus-cap triangle gives a \(+00\) triangle of a true123 with isolated positive cap. Norm and charge of the latter are \(1,23\), and it has a positive single at the cap and so is not literal. Conversely start with the old true123 and any zero-zero link edge at a positive root. It gives the isolated positive edge and zero cap except when one of the two zeros is shared. Those exceptions are precisely the F or \(F_Q\) single failed-cap transports of the nine-slot ledger, with unique inverse; a link edge cannot contain two shared zeros by the overlapping-three-root charge-four norm-46 obstruction in that ledger. The total therefore is
\(C_0=6T+J_1-F-F_Q\),
because per true123 the old positive roots have altogether six zero-zero link edges, plus one iff its negative edge is capped positively. There are exactly \((7S-n-3Z)/2\) isolated positive edges on all genuine236s, since the three nonisolates of a P3 are not on isolated edges. Subtracting their zero caps gives
\[
2R_{\rm good}=7S-n-3Z-2C_0.
\]

Now use the exact nine-slot identity \(Z+F+F_Q+2M=9T\). The useful forms for replay are
\[
\begin{aligned}
Z&=9T-2M-F-F_Q,\\
R_{\rm good}&=K-18T-J_1-2(P+G)+F+3F_Q,\\
n&=7S+4(P+G)-3T+6M+3F-F_Q-2K,\\
K&=R-X-6T-J_1+X_{\rm ni}.
\end{aligned}
\]
Only \(F_Q\) needs an auxiliary scalar if using the first three formulas. On T=0 the simpler \(n=7S-2R+4(P+G)+2X\) follows directly by the two good-edge counts, even without constructing the raw236 exact K identity.

## Extra lower bound from paired D0 private masks

In a D0 pair with \(b\) unpaired private root groups, there are six usable oriented marks if \(b=0\), two if \(b=1\), and otherwise at least zero. Hence \(u_i+2b\ge4\) for every pair. Since an unpaired D0 root consumes exactly two private-negative-mate flags, this gives \(u+V_{D0}\ge2J_{D0}\). The non-D0 parity profiles give the fieldwise cost \(2-b_{\rm odd}\le(2D+F+2M)/3\). Using the two Q0 private flags as before yields
\[
u\ge2J_0-(2D+F+2M)/3-V_s+2Q_0.
\]
With every one-sided lift single by the [15-mark proof](../2026-12-21-last-six-one-sided-99207-100897/one-sided-no-second-path.md), \(n-S-3Z\ge3u\). This is the short lower price used by Q8; it requires no higher-dimensional occupation chart.
