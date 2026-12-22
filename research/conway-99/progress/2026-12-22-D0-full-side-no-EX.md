# A fully paired side has no unpaid one-sided direction

Zhang, Yongxian

Use the terminal-six [full private deck](2026-12-22-terminal-six-double-private-deck/README.md)
and the established [e4 exterior audit](2026-12-21-last-six-Q-at-most-six/e4-exterior-audit.md).
This strengthens the [two-flag m5 proof](2026-12-22-D0-m5-at-most-one-EX.md).
The conclusion is one additional paid flag on every formerly unpaid
one-sided direction with a fully paired side, independent of a
particular numerical certificate.

The alternating \(D_0\) six-cycle is \(C=\{p_0,p_1,p_2,z_0,z_1,z_2\}\) with \(p_i\sim z_j\) precisely when \(i\ne j\), \(p\) positive in \(h\) and \(z\) positive in \(h'\). Private \(U_i,V_i\) are the two exterior sites touching only \(p_i,z_i\) on \(C\), respectively, which are zero in \(h,h'\). On omission \(i\), set \(f_i=D_{\{p_j,z_i,p_k\}}-h\) for \(\{i,j,k\}=\{0,1,2\}\). Its two rooted whole paths are \(p_j-z_i-p_k\) (positive) and \(z_j-p_i-z_k\) (negative). Its marked positive private edges \(V_j,V_k\) are isolated good edges.

Consider a one-sided line in this orientation. The diagonal block V_i–U_i is a perfect matching by the earlier e4 audit, even for an unpaired U_i. Their shore edge counts are four or five. At five, its fifth positive edge lies in its seven-set; it is good and on reversal both old opposite root leaves survive isolated, so the reverse is nonsaturated. At four, if either private reverse is nonsaturated it supplies a flag. If both saturate, the prior e4 exterior proof gives a unique exterior edge \(E_j\) anticomplete to \(V_j\) and likewise \(E_k\); the two are disjoint isolated opposite edges. An opposite good edge among these is a nonsaturated reverse. The only unpaid case, denoted \(EX_i\), requires both edges mixed with old \(f_i\)-zero caps: \(E_j\) then joins one \(U_k\) site to the negative seven-set. That seven-set consists of four single contacts at \(z_i\), the exterior triangle caps on \(p_jz_i,p_kz_i\), and the exterior common neighbor \(w\) of \(p_j,p_k\) besides \(z_i\). Only \(w\) misses \(z_i\).


Let \(V\) now mean the union of the six \(V\)-sites. The three \(V\) edges are mutually anticomplete: two different ones appear isolated on the third line. Set \(A=\sum f_a=D_{\{p_0,p_1,p_2\}}+h'-2h\), of charge 0 and norm 84. For the norm, the three-station sum has norm 81, its pairings with \(h,h'\) are 39 and 18, \(h^2=(h')^2=39\), and \(h\cdot h'=18\) from \(h+h'=D_C\). \(A\) equals 2 at the \(V\)-sites and \(-2\) at the \(U\)-sites. Since \(D_V^2=156\) and \(A\cdot D_V=84\),
\[
                        F=A-D_V-1
\]
has charge 3 and norm \(84+156-168+99-132=39\). Each \(V\)-site is \(-1\) in \(F\); at a \(U\)-site the value is \(d_V-3\). The diagonal block makes \(d_V\ge1\). If \(d_V=1\), an \(F\)-negative double would neighbor its diagonal \(F\)-negative single, impossible: at charge 3 norm 39 the double permits at most two positive singles and no positive double by defect six, and its required neighbor sum is 2. Thus every \(U\)-site has \(d_V\ge2\).

In a putative EX line i, choose the mixed edge E_j=uy, with u in U_k and y in the opposite seven-set. Its diagonal V_k contact is unique and it misses V_j. The proved lower bound d_V(u)≥2 therefore forces a V_i contact. The two sites u,z_i already have common neighbors p_k and that V_i point, so y cannot touch z_i. The only remaining seven-set site is the exterior other common neighbor w of p_j,p_k. But u and w both see p_k, making p_k the cap of uw. This cap is positive in f_i, not zero, a contradiction. Thus **no such EX can occur**, using only that all three V groups are paired.

For disjointness, a selected physical flag is the pair \((g,E)\), and recovers the chosen sign of the old 028 as \(D_E-g\). Its unordered sign-pair has the framing \(D_0\) line uniquely if one of its signs is one-sided here: that sign, even if the selected flag was in the opposite sign, has exactly one whole positive path because two isolated positive private edges already use two of the at most five edges. Its rooted path recovers the original \(h\) by the station subtraction, and \(h\) recovers \(h'\) by the unique \(D_0\) involution. No other deck line, including previously paid crossed or usable lines, can share this sign-pair. Thus all the new marked flags are disjoint from the old full-deck bill; an actual unmarked field \(g\) may repeat with different good marked edges, exactly as permitted by the stock.

## Updated bill

For m5=(3,3,0), one side has all three private pairs and the other
has none. All three directions are one-sided: each now pays one
distinct marked flag. For m2=(2,3,0), the two sides have three and one
paired private groups. (The possible two-plus-two masks have a
different one-sided/usable profile.) The two directions not
omitting the singleton already pay two each by the crossed rule.
The direction omitting it has an unpaired opposite side and
previously paid zero. The argument above gives one newly paid flag.
It cannot overlap a payment on another sign-pair.

Thus replace the published full-deck bill Π by **Π + m2 + 3m5**.
The coefficient vector is (12,8,5,4,6,3,2,0,0,0,0).
If using the preceding improved bill Π+2m5, add only m2+m5.
This is a physical marked-stock inequality, not by itself a new
numerical endpoint.
