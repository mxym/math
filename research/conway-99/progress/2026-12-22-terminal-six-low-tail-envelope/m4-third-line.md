# An extra nonsaturated flag from the unequal-missing profile (2,2,0)

Use the terminal six-type face and the usual D0 cyclic pair. The profile (b,p1,u)=(2,2,0) means each private deck has one unmatched group, and their indices differ. The third line omits the remaining index. Orient it so the paired positive private edge is V1 and the paired negative private edge is U2. The original paths are \(p_1-z_0-p_2\) and \(z_1-p_0-z_2\). The V/U cross-block proof for a paired private group (perfect diagonal, nonempty off-diagonal) in the e4 exterior paper does not require its opposite private group to be paired; it applies to this line as written.

## Any paired private edge is isolated

A pointwise argument shows that **any paired private edge** in a D0 line is isolated, whether or not another private edge is present (component line). In the above indices take v in V1 and write m(t)=1 when f(t)=−1. At t outside the old six-cycle,
\[
 (A_{tp_2}+A_{tz_0}-m(t))(A_{tv}-A_{tp_1})\ge0.
\]
To see it, put d(t)=A_{tp_1}+A_{tp_2}+A_{tz_0}. When f(t)=−1, \(d(t)\in\{1,2\}\); when f(t)=0, \(d(t)\in\{0,1\}\); when f(t)=+1, \(d(t)=0\), both by the D0 formula and the fact that all positives of h are on the old cycle. If \(A_{tp_1}=1\), the first factor is nonpositive and so is the second; if \(A_{tp_1}=0\), both are nonnegative. The sum over all graph sites, by common-neighbor counts, is
\[
 (2+2-2-1)-d_N(v)+d_N(p_1)=2-d_P(v).
\]
Here d_N(p1)=5 and \(d_N(v)=4+d_P(v)\) by \(Af=-4f\). In the marked six-cycle the only nonzero terms occur at \(z_2,z_0\), with contributions +1 and −1, so this is also the nonnegative exterior sum. Each of the two U1 points has contribution \(1-A_{tv}\). If V1 is attached, its endpoint v that is the center of the whole P3 has degree2, making the total zero. It must see both U1 points. The other V1 endpoint has degree1, making the sum1, and must see at least one U1 point. These adjacent V1 endpoints then have a second common neighbor besides their known cap z1, contradicting lambda=1. This is symmetric for U2. Therefore both edges are indeed isolated, and the previously established extra nonsaturated payment applies.

## The third line pays one actual nonsaturated flag

For completeness the components of either sign shore of a true 028 are isolated vertices, edges, or whole paths on three vertices. In a positive triangle S the station reflection D_S−f would have charge three and cost 28+39−42=25<33. For a positive four-set S with e internal edges the reflection has charge four and cost 28+116−14e−56=88−14e. An induced four-cycle gives cost 32<44; an induced four-vertex path or claw gives cost 46 but at least two positive singles, using at least four units of defect instead of the available two. Any triangle-free connected component of order at least four contains one of those three induced shapes (degree at least three gives a claw, and otherwise it is a path or cycle). Apply the same argument to −f for the other shore.

Either one of those private edges already reverses to a true nonsaturated 236, or both reversals are saturated. In the latter case reflect via U2, whose physical cap is the positive p2. Of the old positive 028 points missing U2, the opposite root edge \(p_1-z_0\) survives intact (both sites miss both ends of U2). The saturated positive shore requires one more old positive anticomplete edge E outside the root P3. It avoids the group V2 by the perfect diagonal. It cannot meet the isolated private edge V1 in exactly one site, and cannot equal V1 by the nonempty cross-block. Thus E lies wholly in the seven-set of the plus sign, outside that sign's root and private groups.

Within this seven-set, any edge joins two single touches at p0, hence has physical cap p0; the other three types of seven-set points neither form nor attach such an edge, by the already verified exterior lemma. E cannot attach to the positive root P3 or the isolated V1. It could only attach to V2, say producing a positive P3 \(a-x-y\) with \(E=xy\) and \(a\in V_2\). Then \(D_{\{a,x,y\}}-f\) has charge3 and norm39; its two path leaves are +1. The untouched negative root leaf z1 survives +1 (a only hits z2 on the old cycle, x and y only hit p0), and one U2 endpoint survives +1 by the perfect diagonal from a to U2 and E anticomplete to U2. Four positive singles exceed the defect six. This rules out the last attachment, so E is isolated. Reflecting the good edge E gives a true nonsaturated 236: its cap p0 removes the opposite root center while both negative leaves z1,z2 survive as isolated positives. The normalized norm formulas and the true-unit isolated-good reflection lemma are unchanged from the e4 exterior price.

## No overlap with existing marks

An oriented f/−f pair receives at most one individual m4 third-line witness. If two distinct old PPP companion pairs produced it, the marked whole positive paths would be different, because a fixed marked path recovers its original native339 by the station reflection; their negative companion paths would likewise be different. The two disjoint whole P3s use four edges on each side. There is at most one isolated edge on either side, so the two witnesses' required positive private edges would have to be the same edge. But that edge would have its unique triangle cap in two disjoint opposite root P3s, which is impossible. If an oriented pair instead supports a one-sided mark, for the same root it would be the same reflected field and companion, which cannot be a third line of m4. For a different root it requires two whole P3s plus the two now-known isolated private edges, hence at least six edges on that sign, impossible. Thus the new inverse payment does not coincide with any preexisting rho, usable or one-sided payment on either sign. In each genuine236 it remains a marked-edge payment, not a claim about distinct unmarked fields.

Consequently on the whole terminal face we may add the actual \(m_4\) count, where \(m_4\) is the fifth profile (indices 0–10) of the standard mask table and signifies (2,2,0), on the demanded side of both the combined rho+usable inequalities:
\[
 n-S-3Z\ge \sum_i\max(0,6-2b_i)m_i + u + m_4, \quad
 R_{\rm good}\ge3s+\sum_i\max(0,6-2b_i)m_i + u + m_4.
\]
For the second inequality the marked nonsaturated edges avoid the saturated true236 flags as before. This does not assert simultaneous use with weighted private/fifth payments.
