# An injective unit-field image of every clean/double-hat 226 collision

Zhang, Yongxian

**Theorem.** Fix an SRG(99,14,1,2). Among genuine charge-two norm-26 fields on the same nonadjacent positive pair \(P\), let \(C\) have both common hats zero and let \(T\) have both negative. The map
\[
(C,T)\longmapsto g=C+T-D_P,\qquad D_P=\sum_{p\in P}(3I-A_G)e_p
\]
is injective on **all such graph-wide pairs**, even when \(P\) is not supplied with the image. If their one-sided negative exchange is \(r\), the image is a genuine charge-two field of norm \(66-2r\), with independent positive shore. Here \(12\le r\le16\), so the possible image shells are 242, 240, 238, 236 and 234. Neither rank nor shell absences nor a condition on negative triangles is required. This is an image and population theorem, not a claim that all of these images occur.

## The sign profile

Use \(H\) for the other diagonal of the square, \(M\) for its four edge caps, \(A=A_p\cup A_q\) for the two private \(P\) wings, \(B=B_h\cup B_z\) for those of \(H\), and \(D\) for the 51 vertices missing all square corners.

The [clean-square and double-hat profiles](2026-12-21-226-zero-hats-unique.md) give \(C=0\) on \(D\), with an eight-site zero set \(X\) in \(A\), four per wing, and an eight-site negative set \(Y\) in \(B\), four per wing. All four caps are negative in both fields. The sites \(X,Y\) are independent and each \(X\)-site has precisely one neighbor in each \(Y\) wing and no other B neighbor; the reverse statement holds at \(Y\). In particular every \(C\)-negative A site misses Y, since Y is isolated in the \(C\)-negative shore. Every \(C\)-negative A site has degree three to \(A\cup M\), one of those neighbors negative, hence exactly two X-neighbors. \(T\) has four negative A sites per wing, ten isolated dark negatives \(L\), both hats negative, and no B negatives. For the last profile see also [the double-hat theorem](2026-12-21-226-two-negative-hats-unique/README.md).

Set \(S=X\cap N^-(T)\), \(X_0=X\setminus S\), and \(J=(A\setminus X)\cap N^-(T)\), and write \(t=|S|\). Then \(r=12+t\) by the two hats, ten dark sites, and the \(S\)-sites newly negative in \(T\). For clarity, the analytic bound \(t\le4\) is as follows. A T-zero private A vertex \(x\) has five negative neighbors. It cannot see five L vertices: those vertices would pair \(x\) with five distinct other zero seats in its six-site zero wing, but its link mate would itself be zero and unavailable (the edge to that mate already has the positive corner as cap). Hence the dark degree at such a site is at most four. Since X misses the caps by the [clean diagonal switch](2026-12-21-226-clean-double-hat-balanced.md), and A misses both hats, each such x in X₀ must consequently see at least one J. A \(J\)-site has two X neighbors, and each \(S\)-site needs exactly one \(J\)-neighbor as its unique negative neighbor. Thus \(16-3t=2|J|-|S|\ge8-t\), giving \(t\le4\).

On graph coordinates \(g\) is a signed-unit field, with exactly
\[
P_g=H\cup X_0,\qquad N_g=P\cup M\cup J\cup Y\cup L .
\]
This follows from the station sum \(D_P\), which is 3 on \(P\), \(-2\) on \(H\), \(-1\) on \(M\cup A\), and zero on \(B\cup D\). The positive shore is independent. The charge and norm follow from the station identity: \(\|C+T\|^2=104-2r,\ \|D_P\|^2=50,\ (C+T)\cdot D_P=44\).

## Unmarked inverse

For a negative site of a true charge-two field, its negative degree equals its positive degree. In \(g\), each old cap in \(M\) is therefore a negative leaf: it sees just its \(H\) endpoint among \(H\cup X_0\), and its sole negative neighbor is its \(P\) endpoint. Each old root in \(P\) has these two distinct negative-leaf neighbors. The degrees of the two old \(P\) sites in the negative graph sum to \(12-t\), since their positive contacts are the two \(H\) points and all \(X_0\) split by P wing. Each old P degree is at least two. A \(J\)-site has degree at most two (its g-positive contacts are among its two X neighbors) and sees its old P root, which is not a negative leaf. Each Y-site has degree at most three, and all its negative neighbors belong to \(L\): it misses old P by privacy, misses M and J because it is isolated in the \(C\)-negative shore, and misses Y by independence. Conversely all negative neighbors of an L-site are Y, as L is isolated in the T-negative shore and misses old \(P\).

Suppose another decomposition into a clean/T pair exists, on some new pair \(P'\). It has the same \(r\) and \(t\) by the image norm. Its two roots must be negative sites of \(g\), each with at least two negative-leaf neighbors furnished by its new caps. They cannot be old \(M\) (degree one), or old \(J\) (degree at most two with one neighbor not a leaf). They cannot be old \(L\): every positive new hat adjacent to a proposed \(L\) root would be in \(X_0\) because old \(L\) misses old \(H\). The cap of this new root–hat edge would have to be a negative leaf of \(g\), hence in old \(Y\); but a Y point adjacent to \(X_0\) already sees both that site and its private \(H\) root as positives, so has negative degree at least two. Thus \(P'\subseteq P\cup Y\).

At least one proposed root \(p\) is in old \(P\), since the two root degrees must sum to \(12-t\ge8\) while two Y sites have sum at most six. If the other proposed root is \(y\in Y\), their common g-positive neighbors must include old \(y\)'s private \(H\) corner \(h\): \(y\) sees at most one \(X_0\) site on \(p\)'s wing, which are all the other g-positives adjacent to \(p\). Then the new square cap of \(y h\) would be a negative neighbor of \(y\) in \(g\), hence in old \(L\), but no old L touches h. This contradiction gives \(P'=P\).

Once \(P\) is known, its opposite hats and all physical zones are known, and \(C+T=g+D_P\) recovers \(Y\) on B and \(L\) on D. In A, the clean-zero sites \(X\) are exactly the sites with a neighbor in \(Y\): every X has its two specified Y neighbors and all C-negative A sites miss Y. These data determine \(C\), then \(T\). This proves injection for each shell and across the whole graph.
