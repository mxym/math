# Common-star 337 transport, with prices in exchanges 18 through 21

Zhang, Yongxian

Assume a putative SRG(99,14,1,2) has no true 018, 024, 026, 121, 228 or 230. Let two distinct genuine 337 fields \(b,b'\) have the same nonadjacent positive pair \(P=\{p,q\}\) and agree on the closed star of \(p\). Write \(r\) for their one-sided negative exchange. Transport the unordered pair (with \(p\) marked when desired) to
\[
 g=b+b'-D_P,\qquad D_P=(3I-A)(e_p+e_q).
\]
There is no rank or negative-triangle assumption.

By absence of 026 the two common hats \(H=N(p)\cap N(q)\) are negative. On either private wing (neighbors of its root missing the other root) each field has four zeros and eight negatives, with all four zeros independent. The far layer has 17 negatives in each field. Let \(t\) be the overlap of the two private zero fours at \(q\), and \(u\) the overlap of the two far negative seventeens. Then \(r=21-t-u\), and the charge-four output has squared norm \(94-2r\). Its entries are exactly:

* \(-1\) on \(P\), zero on \(H\);
* on the \(p\)-private wing, \(+1\) on its common zero four and \(-1\) on its common negative eight;
* on the \(q\)-private wing, \(+1\) on its \(t\) common zeros, \(-1\) on its \(4+t\) common negatives and zero on the remaining positions;
* on the far layer, \(-2\) on the \(u\) common negatives, \(-1\) on the \(34-2u\) moving points and zero elsewhere.

In particular \(g\) has \(4+t\) positive sites and \(u\) negative doubles, so \(t,u\) are recovered without a marked root. Site \(p\) is a \(-1\) vertex with exactly four positive, two zero and eight \(-1\) neighbors. These are necessary conditions on any candidate \(p\), not an assertion that every such candidate is a preimage. Given \(p\), its two zero neighbors give \(H\); their other common neighbor gives \(q\). Thus \(g+D_P\) recovers the two-field sum, including the common entries and the \(2r\) moving positions \(D\), on each of which one field is negative and the other zero.

For two different unordered decompositions with the same marked \(p\), let \(s\) be the one-sided exchange between chosen representatives. Then \(s\) and \(r-s\) are both exchanges of distinct same-positive 337s. The neutral floor gives at least seven; seven and eight give true 121 and 230 by the [common-pair midpoint theorem](2026-12-20-conway-337-common-pair-midpoint/README.md), and nine, twelve and thirteen directly give true 018, 024, and 026. In particular both exchanges are at least ten. For \(r\le19\) there is thus at most one decomposition once \(p\) is known.

There are at most \(1+\binom t2\) candidate roots for \(t\le3\). Relative to the actual \(p\), every alternative has at most two of its four positive neighbors from the old \(p\)-private positive four, by codegree. It therefore uses at least two of the \(t\) other positives, all neighbors of \(q\). Since \(q\) sees only \(t\le3\) positives it is not itself a candidate. Each pair among those \(t\) positives can be used by at most one alternative root since the pair already has \(q\) as a common neighbor. In particular the bound is **two**, not three, in the six-positive \(r=19,t=2\) case. If \(t=4\), both stars agree; each candidate other than \(p,q\) uses exactly two positives from each wing. There are at most six such candidates (one per pair on either wing), so at most eight rooted preimages and at most four unordered preimages.

For \(r=20,21\) the candidate \(p\) is unique since there are at most five positive sites. As in the [four-bit endpoint price](2026-12-21-452-endpoint-price-three.md), the decomposition signs on \(D\) have the property that every edge is same-shore in at most one decomposition: for any two sign vectors the half-sum and half-difference are true 020 or 022, whose shores are independent by no228 and no230. To see exactly why the \(r=20\) case has the same price three, compare just four hypothetical decompositions. In that case both complementary exchanges must be 10, so all three ingredients in the four-bit proof are unchanged except that opposite-code sizes sum to \(40/2=20\), and all off-diagonal inner products of sign vectors are zero rather than \(\pm2\). The code-balance equation and same-code codegree inequality are unchanged. The \(u_{\rm color}=0\) case is ruled out by connectedness of signed-unit support; cases \(u_{\rm color}=1,3,4\) are contradictions with this smaller budget by the same arguments. In the remaining \(u_{\rm color}=2\) case the eight pair sizes are seven copies of two and one copy of **six** (the common baseline is 16 and the excess is four). This gives sign-vector inner products of absolute value eight, contrary to zero. The \(r=21\) case is exactly the existing four-bit proof. Thus both prices are at most three, and no unordered pair at either distance agrees at both stars.

Writing \(G_{4,t_g}^{(a,b)}\) for the graph-wide number of physical outputs of charge four, squared norm \(t_g\), with \(a\) positive singles and \(b\) negative doubles in this coordinate profile (zero positive doubles and no larger magnitudes), the following transfer bounds are immediate. They are population upper prices, not assertions that every such output is an image.
\[
\begin{aligned}
 E_{21}&\le 3G_{4,52}^{(4,0)},\\
 E_{20}&\le 3\bigl(G_{4,54}^{(5,0)}+G_{4,54}^{(4,1)}\bigr),\\
 E_{19}&\le 2G_{4,56}^{(6,0)}+G_{4,56}^{(5,1)}+G_{4,56}^{(4,2)},\\
 E_{18}&\le 4G_{4,58}^{(7,0)}+2G_{4,58}^{(6,1)}+G_{4,58}^{(5,2)}+G_{4,58}^{(4,3)}.
\end{aligned}
\]
Here \(E_r\) counts unordered common-positive pairs of 337 fields agreeing on at least one of their positive closed stars and exchanging \(r\) sites. For these four distances the agreed root is unique (if both stars agreed then \(t=4\) and \(r\le17\)). These bounds neither constrain all same-positive pairs nor assume these raw high-shell populations are already present in a station chart.

