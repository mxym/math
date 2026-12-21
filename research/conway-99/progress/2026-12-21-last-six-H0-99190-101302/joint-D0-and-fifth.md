# Additional H0 ingredients: joint parity, disjoint fifth reversals, and one-sided slack

Zhang, Yongxian

Use the same terminal rank-38 six-type scope and notation as the published H=1 closure. The [D0 hand lemma](../2026-12-21-last-six-no-native-Hoffman/no-double-D0.md) rules out a secondary D0 path on any usable orientation: one such path would have a forced D0 companion on the opposite sign, necessarily the other secondary path. This is not merely an exclusion when two unrelated extra paths are known. The primary pair already occupies both of its corresponding paths. Thus every usable but nonsingle orientation marks one distinct non-D0 secondary path. Write \(u=P_{\rm use}\), and let \(b_*\) be the actual number of whole positive paths without D0 source. Then the number \(a_*\) of single-path usable orientations satisfies \(a_*\ge u-b_*\). The weaker bound \((u-b_*)/2\) is also retained where wanted.

## Joint non-D0 parity bookkeeping

The physical \(V_s\) stock consists of private zero neighbors of isolated positive roots with negative link mate. At a J0 root their shared counterparts have even total negative-mate degree once any private flags are included. A P pair pays one shared negative-mate incidence at both ends, an F pair at exactly one end, and an M pair at both ends twice. A root with odd shared degree must pay one distinct private flag. Let \(b\) be the least number of those odd roots, over the possibilities for which endpoint of each F pair pays. For the nine non-D0 profiles the table is:

| Three pair types | \(b\) | Productive paths \(p\) | \(3-2b+p\) |
|---|---:|---:|---:|
| DDD | 0 | 0 | 3 |
| DDP | 2 | 1 | 0 |
| DDF | 1 | 0 | 1 |
| DPP | 2 | 2 | 1 |
| DFP | 1 | 1 | 2 |
| DFF | 0 | 0 | 3 |
| FPP | 1 | 2 | 3 |
| FFP | 0 | 1 | 4 |
| FFF | 1 | 0 | 1 |
| MDD | 0 | 0 | 3 |

The M row uses the established exact M,D,D field type. Each combined price in the last column is at most \(d+3f+m\) for its actual local D,F,M counts. Since an unpaired private group at a D0 root pays two \(V_s\) sites and spoils at most four oriented usable marks, the direct (not marginally doubled) budget is
\[
u-b_*\ge L:=3J_0-D-3F-M-2V_s+4Q_0-s_Q .
\]
Here the two negative-double mates of each \(Q_0\) are outside D0, and its possible productive path is safely priced by \(s_Q\). The separate older lower bounds for \(u\) and upper bounds for \(b_*\) remain valid. In particular the proof can also use \(u-b_*\ge3J_0-3D-\frac72F+3M-2V_s+4Q_0-s_Q\), or its parity-free counterpart.

## Disjoint private and fifth-edge reversals

Take a single-path usable orientation. With four positive edges both private marked K2 edges are nonsaturated true236 reversals (no fifth opposing edge). With five edges at least one private edge is nonsaturated; the fifth edge, lying outside both marked private pairs and the primary path, is isolated and its reverse is also nonsaturated. Its physical cap is the opposing root center, and its anti-five set contains both opposing root leaves as isolates. Every edge on either shore of a usable orientation has an opposite nonzero cap: the root paths and any second whole P3 do by true path transport, the two private edges do by their known cap labels, and an isolated fifth edge in the seven-set does by the opposing center cap.

A marked private nonsaturated reverse has positive graph 2K2 and three isolates, with mark \(B\), and the other K2 edge \(A\) is the surviving adjacent pair of the opposing rooted path. Write \(z\) for the negative cap of \(B\) in this output. In the old opposite rooted path \(z\) was the omitted leaf, so \(z\) sees exactly one endpoint of \(A\). If the same output were charged at \(A\) from any usable orientation, then its inverse \(f_A=D_A-g\) would make \(B\) a negative edge with zero cap \(z\). That contradicts the just proved opposite-cap condition for every edge of any usable orientation. The marked private reversal therefore consumes two isolate deficits and cannot collide even with a distinct fifth-edge hit. In the four-edge case this holds for both private marks. Fifth-only reversals into any other output use at most its isolate deficit: each marked edge is read uniquely, and a nonsaturated true236 with \(i\) positive isolates has at most \(i-1\) eligible isolated positive edges. Whole positive P3 outputs, counted by \(Z\), cannot pay any of these hits and instead supply their guaranteed three deficits. In total
\[
n-S-3Z\ge3a_*\ge3L .
\]
The old latent equality \(V_s=W-Q_0+2s_Q-n\) gives precisely \(6W-18Q_0+15s_Q-5n-S-9J_0+3D+9F+3M-3Z\ge0\). Replacing the last factor 3 by \(3/2\) gives the weaker joint inequality on the same physical inventories. The marked-good \(K\) budget from the H1 proof similarly gives
\[
3s+2a_*\le K-2P-F-4M-3E-G-2Z,
\]
and uses the strong \(a_*\ge L\) or the weaker \(a_*\ge L/2\). Here \(3s\) is exact because every saturated true236 cap is negative; each usable single-path shore has at least two marked nonsaturated good reverses; those marks and the saturated stock are all disjoint. Using \(s\ge(3S-n+Z)/2\) gives the checker rows. For the present unconditional H0 certificate we set \(Z=0\) as a lower bound, not as a declared absence of true paths.

## One-sided slack

Call an oriented D0 mark one-sided if its two chosen positive private groups are matched, whether or not its opposite groups are matched; write \(P_1\) for this count. As in the usable uniqueness proof, two one-sided marks on one oriented field would have to share the cap of the only possible leftover isolated edge in two disjoint opposite rooted P3s, impossible. Each failed private root spoils at most two oriented one-sided marks. The same odd-root table gives \(P_1\ge3J_0-D-2F-M-V_s+2Q_0\). At least \(2P_1-p_{\rm all}\) orientations are both one-sided and single-path. With five edges, each yields the true nonsaturated fifth edge with the negative cap at the opposite center; with four it pays one missing edge from \(5I-R_u\). In the five-edge case only the marked reverse is charged; that mark uniquely reads its orientation, and a nonsaturated 236 can pay at most \(n_g-1\) such marks, disjoint from the \(Z\) whole-P3 outputs. Hence
\[
2P_1-p_{\rm all}\le5I-R_u+n-S-3Z.
\]
In the checker use \(R_u\ge R-26T+6E\), \(p_{\rm all}\le P+s_Q\), and \(Z\ge0\). This is *not* a claim of four-edge one-sided saturation exclusion.

## Every failed positive pair needs a D pair in its J0 source

A true123 zero site with \(d\) positive neighbors has \(d+2\) negative neighbors by its site row. Each such negative neighbor sees at least two positives; on the other hand common-neighbor quotas give at most \(d+2(6-d)=12-d\) incidences from all six positives into the negative neighbors of the zero site. Hence \(2(d+2)\le12-d\) and \(d\le2\).

For a J0 field \(h\) subtract the stations of its three independent positives \(P_h\), giving a neutral native norm-42 vector \(y\) with \(-2\) at these roots. A common zero of all three would be \(+3\) at \(x\); then \(d_x-y\) is native charge one norm 23, with the old three positive sites \(+1\), and zero at \(x\). It is not literal and hence is a true123, contrary to the zero-site bound just proved. Also two distinct old zeros shared by positive pairs cannot be adjacent: they are \(+2\) in \(y\), and subtracting both adjacent stations would give charge \(-2\), norm 22 and therefore only nonnegative unit entries. That requires both stations adjacent to each of the old three \(-2\) sites, impossible by the adjacent common-neighbor bound.

If all three J0 pairs have a shared zero, they thus give an induced alternating C6 with precisely two touches per shared zero. Its reflected \(h'=D_C-h\) has charge three and norm 39 and has all three old shared zeros positive. This exhausts the defect budget, forcing signed unit entries. A failed shared-zero arm would have an old zero cap at one of its path edges; that cap lies outside the induced C6 and sees at least two of its sites, making \(h'\le-2\) at the cap. Contradiction. A non-M source with F therefore has a D and at most two F flags, while any M source already spends exactly two D and no F. The resulting global inequality is \(F\le2D-4M\).
