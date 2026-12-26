# A marked 236 inverse forces clean original 028 lines with at most two matching edges per shore

Zhang, Yongxian

On the entire rank-38 fourth face without genuine 125 (neither 018 nor 026, includes +230 and +228,+230), **at least 28 distinct original 028 lines are clean and both of their shores are matchings with at most two edges each**. At least **105** are clean and matching with at most three edges each. The 28 are included in the 105; neither e=0 nor elimination of either support is claimed.

Use the stocks of the [original 221-column clean-line proof](https://github.com/mxym/math/commit/78ac71d42fcb5d3c0c6de9a7590572d16cb4d9b4): U true unoriented original 028 lines, N=C123−99 true original 123s, I true original 339s with independent positive shore, Q0=8316a3084 original single-double 339s whose two positives are nonadjacent. The [full six-cycle return](https://github.com/mxym/math/commit/d55826b68d926f5cb17cc0d91c68b659edb6ba16) bounds the number of different nonmatching lines by V=2I+Q0. At most C(N,2)≤5N lines are unclean. For an original 028 line, e is the number of edges on *each* shore, so it accounts for 2e real edges.

Orient a matching line w with a chosen edge ab positive, and let z be the edge's unique graph-triangle cap. It cannot be positive; zero caps over all such edges number at most ZA=693a3715. Suppose z is negative. Write F=d_a+d_b−w. Its charge is two and its squared norm is 36+28−28=36. It takes value +1 on a,b; it is unit everywhere. Indeed, z gives −2−(−1)=−1. Any other neighbor of a or b is not a positive of w (the positive shore is a matching), so does not create a defect. Elsewhere F=−w except at a,b. Thus F's seven positives are exactly a,b and the five negatives of w outside the two closed edge neighborhoods. Each old positive endpoint has five negative neighbors and exactly one of these is common (z), so exactly 14−9=5 remain. The edge ab is isolated in F's positive shore and the other five points, coming from the matching negative shore of w, also induce a matching. For fixed F and marked edge ab the original signed w=d_a+d_b−F is unique. Therefore the total number of negative-cap edge receipts from **all matching** w is at most the total number of edges in the positive shores of the genuine original 236s with matching positive shore. One does not bound all 028 edges by this particular count.

If such an F has m positive edges, 1≤m≤3. Of the 35 triples on its seven positive sites, exactly 5m contain an edge: the distinct matched edges cannot occur in the same triple. Thus m≤(3/20)(35−5m), with equality at m=3. Summing over these F and enlarging the right side to all original raw 236s (whether or not unit, and including positive shores other than matchings) yields at most (3/20)T such receipts, where T=98406a910 counts **real independent positive-unit triples** in original raw 236 fields. The canonical row for this physical marking is [T0,C,(−7,91,2,2,2)]. There are 98,406 actual independent unlabelled triples in the graph; the three identical marks +1 introduce no orientation factor.

For c=6 or 8 set X_c=#clean matching lines with e<c/2. From the matching-only stock,
    
    cX_c ≥ a = c(U−5N−V) − ZA − (3/20)T.

Independently the full raw 028 cap stock XA+ZA, where XA=693a3660, bounds all actual same-shore edge receipts. Each nonmatching line still has at least four such edges. As in the prior clean-line proof,

    cX_c ≥ b = c(U−5N) − XA − ZA − (c−4)V.

Take the convex lower bound λa+(1−λ)b. For c=6 and λ=5/6 the exact rational remainder exceeds 162; for c=8 and λ=3/4 it exceeds 833. Integer ceilings after division by c give the asserted 28 and 105. These prices use only previously published original input rows plus Q0ledger, not the exploratory new higher-shell charts. No scope assumes missing 228.

## Independent verification

Place certificates.b64.json alongside verify.py. The five arguments below are identical to the previous low-edge checker, including the earlier independently hash-pinned H0 verifier and certificates. It first tests that older package's four prices and then checks these two exact identities on every one of the 221 coordinates with no angular remainder. Counts of nonnegative and signed rows are respectively 42+57 and 43+54.
    
    python -IB verify.py rank38-four-families.zip PARENT_221_VERIFY.py replay.tar.gz joint.b64 PATH_TO_H0_PACKAGE
