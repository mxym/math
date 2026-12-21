# The direct e4 one-sided price extends to all T and E

The four-edge geometric proof is independent of \(T,E\) up to its final inventory paragraph. In particular the mixed zero-cap output \(w=f+D_{\{x\}\cup E_j}\) has **isolated** positive root \(x\), a second marked positive on the undeleted end of \(V_j\), and an independent positive shore: the other end of \(V_j\) was touched by \(x\), the block \(V_k\) is touched by \(E_j\), and two vertices of the original positive path were touched by \(E_j\). Thus no \(J_1\) or adjacent-positive false \(Q_{\rm adj}\) can occur. The only outputs are \(J_0,Q_0\), in the original zero class and with \(H=0\) as before.

In a \(J_0\) output the root \(x\) has exactly one shared zero, the touched \(V_j\) end. Its four zero neighbors are the two paired private ends of \(E_j\) and its two old \(f\)-positive neighbors now at zero. By the same old-component analysis at most one old \(f\)-positive neighbor can share any surviving old \(f\)-positive, and the paired \(E_j\) vertices are private. Hence the other positive pair at \(x\) is a \(D\) pair regardless of \(F,M\) elsewhere. Also the shared path is productive: the cap of its \(x\)-edge cannot be zero since the only zero-zero link is the pair \(E_j\); the other edge is the old \(V_j\) edge, with its cap \(z_j\) old \(f\)-negative. A true output forces \(z_j\) to remain negative single. So its two pair labels at \(x\) are exactly P and D, and \(x\) pays at least one odd private-negative-mate incidence used in the existing parity ledger. There is at most one such marked edge at this root, and at most \(2D\) marked \(J_0\) payments altogether.

In a \(Q_0\) output the same surviving \(V_j\) end exhibits a shared zero at \(x\). Its negative double is an exterior old negative adjacent to \(x\): every exterior vertex sees at most one vertex of the marked triangle, and the negative double sees both \(Q_0\) positives. Therefore \(x\) has exactly three old negative neighbors in \(f\), the two endpoints of \(E_j\) and this double pivot; its old positive neighbors also number three. The latter give its three remaining new zero neighbors. They are in different old positive connected components (at most one in each \(V\)-edge by its unique cap, and at most one in the old P3 because \(E_j\) already sees two, and there cannot be two contacts to the marked triangle). So they are mutually nonadjacent. The link at \(x\) contains only one zero-zero pair, namely \(E_j\). Thus each \(Q_0\) with a shared zero can pay at most two mixed markers (one per positive root), and fields without this share pay none. This price uses actual \(s_Q\), not \(G=s_Q+s_1\).

The half-exception count is therefore at most \(D+s_Q\) with no \(T=0\) premise. Keeping the original marked true236 flag debit yields the independent general bounds
\[
 n-S-3Z\ge P_1+u-D-s_Q,\qquad
 R_{\rm good}\ge3s+P_1+u-D-s_Q.
\]
The count \(3Z\) is deliberately excluded from payment, since the true positive P3 alternative has no extra isolated positive edge.

## Joint parity prices

The proved non-D0 source profiles \(DDD,DDP,DDF,DPP,DFP,DDM\) have at least \(0,2,1,2,1,0\) roots whose shared-negative-mate counts are odd. Each such root pays one \(V_s\) incidence outside the D0 private groups. By the P/D labels just proved, at most \(0,2,0,2,1,0\) roots, respectively, can pay one mixed zero-cap exceptional **mark**; two markers pay just one exceptional orientation. Combining costs on the same physical source, and reserving the two \(V_s\) flags of every \(Q_0\) as usual, gives
\[
\begin{aligned}
P_1+u-\mathrm{exceptions}
 &\ge 5J_0-2D-\tfrac32 F-M-2V_s+4Q_0-s_Q,\\
P_1+u-\mathrm{exceptions}
 &\ge 6J_0-2D-\tfrac32 F-2M-3V_s+6Q_0-s_Q,\\
P_1+u-\mathrm{exceptions}
 &\ge 2J_0-2D-\tfrac12 V_s+Q_0-s_Q.
\end{aligned}
\]
For the first line use \(P_1+u\ge5J_{\mathrm{D0}}-2V_{\mathrm{D0}}\), add the per-field cost \(5-2b_{\rm odd}+(\#\mathrm{marks})/2\), and bound it by \(2D+\tfrac32 F+M\) on each listed type. For the second do the same with \(6J_{\mathrm{D0}}-3V_{\mathrm{D0}}\), cost \(6-3b_{\rm odd}+(\#\mathrm{marks})/2\), bounded by \(2D+\tfrac32 F+2M\). For the third use \(P_1+u\ge2J_{\mathrm{D0}}-\tfrac12 V_{\mathrm{D0}}\): on an unordered D0 pair with \(b\) unmatched root groups, \(P_1+u\ge4-b\), from the two three-index missing masks (with two missing groups there are at least two one-sided orientations, with three missing at least one; the other cases are immediate). Its non-D0 cost \(2-b_{\rm odd}/2+(\#\mathrm{marks})/2\) is at most \(2D\). All comparisons are on actual marks before substitution into exact n and \(R_{\rm good}\). None additionally spends the private flag already used by that root's odd-parity count.


A fourth affine profile comparison is
\[
P_1+u-\mathrm{exceptions}
 \ge \tfrac92 J_0-\tfrac32(D+F+M)-2V_s+4Q_0-s_Q.
\]
Use the same first comparison \(5-2b_{\rm odd}+\#\mathrm{marks}/2\), but bound it profilewise by \(1/2+\tfrac32(D+F+M)\) rather than \(2D+\tfrac32F+M\). The costs in order \(DDD,DDP,DDF,DPP,DFP,DDM\) are at most \(5,2,3,2,7/2,5\), respectively, and all obey this new affine upper price. Replacing the per-non-D0 \(1/2\) by \(J_0/2\) proves the displayed line. This is sharper for D-heavy inventories; it is not the same as asserting that every field has \(D\ge1\).

