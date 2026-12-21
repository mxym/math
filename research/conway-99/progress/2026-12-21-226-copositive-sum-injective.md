# Unique decomposition of any sum of two copositive genuine 226 fields

Zhang, Yongxian

Let \(u,v\) be two distinct signed-unit charge-two, squared-norm-26 fields on an SRG(99,14,1,2), with the same nonadjacent positive pair. Their raw sum \(g=u+v\) uniquely determines the unordered pair within this entire copositive class. No required shell absence, rank bound, or negative-triangle hypothesis is used. The theorem does not cover decompositions whose two inputs have different positive pairs.

The only positive coordinates of \(g\) are its two \(+2\)'s, so they read the common positive pair \(P\). Outside \(P\), each \(u,v\) is binary \(0,-1\). The four distinct edge caps of the physical square of \(P\) are negative in both fields, by the [full cap theorem](2026-12-21-226-single-hat-127-paths.md). Thus their one-sided negative exchange \(r\) is at most \(24-4=20\). Every distinct co-positive 226 pair has \(r\ge11\), by the [general 226 midpoint bound](2026-12-21-226-two-negative-hats-unique/README.md): the midpoint argument for the lower bound uses the common positive pair, not two negative hats.

Suppose a different copositive unordered pair \(u',v'\) had this same sum. Both positive labels \(P\) are recovered as above; every exterior 0 or \(-2\) fixes both input coordinates. At each of the \(2r\) exterior \(-1\)'s, \(u\) disagrees with exactly one of \(u',v'\), since one of them is 0 and the other is \(-1\). All four fields have 24 negatives, so ordinary Hamming distances outside \(P\) are twice the corresponding one-sided negative exchanges. Consequently
\[
 r(u,u')+r(u,v')=r(u,v)\le20.
\]
Both left terms are at least 11 for a genuinely different unordered decomposition, a contradiction.

In particular the raw charge-four inventory price is one per eligible physical sum, in each norm \(104-2r\) for \(11\le r\le20\); it is **not** a bound for sums with different positive pairs, or an assertion that any of the named high raw inventories is small. This uniformly covers the former clean/double special case and also the two distinct single-hat cases. The adjusted output \(g-D_P\), where \(D_P=\sum_{x\in P}(3I-A)e_x\), has charge two and norm \(66-2r\); it is also injective **with \(P\) retained as part of its output key**, since one can add \(D_P\) to reconstruct \(g\).
