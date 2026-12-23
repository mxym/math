# Two 024 witnesses per 999 flag: independent global inventory

Scope: the remaining 999 two-return model at 335, with axis exchange distances 11, 12, 12 and triple intersection six, no absence assumptions. Write \(Z\) for actual source flags (the two nondistinguished indices are unordered), and \(N_t\) for the number of true oriented neutral cost-\(t\) fields. Then
\[
Z\le \min(27N_{22},24N_{24}).
\]
Both are supply upper bounds. Neither asserts that the remaining model is impossible.

Fix \(U=C_0,V=C_1\); write \(S=U\setminus V, R=V\setminus U\). The previous reverse-hole theorem gives a four-by-five zero rectangle \(T_S\times T_R\) in the 12-by-12 incidence matrix as the traces of \(C_2\). There is at most one \(C_2\) per such oriented hole. Its eight exterior rows see the five hole columns in two or three, four of each. The other seven columns meeting the four hole rows are all hit: 16 edges in six or fewer columns would use at least 14 unordered row pairs there but only \(2\binom42=12\) are available. Thus the four-row set determines all five columns.

**Price per hole.** In the 999 exact cell table the root \(p_0\in S\setminus T_S\) belongs to the four rows with three neighbors in \(T_R\). Its single other neighbor on the old \(R\) shore is a private positive of \(a_2\). The root \(p_1\in R\setminus T_R\) sees precisely two vertices of \(T_S\); its other two neighbors on the old \(S\) shore are both private positives of \(a_2\). The pair \(p_0,p_1\) is nonadjacent, and neither of those last two \(S\)-sites can touch that \(R\)-site: the positive shore of true 018 is independent. These conditions are only necessary. Each surviving ordered root pair produces at most one actual source, by the known two-root inverse after the hole has fixed the three cocliques.

**Exhaustiveness.** Label the hole first. The four-by-seven arm is its seven nonzero four-bit column masks, sorted up to permuting its four rows. All four row degrees are four; mixed pairs have codegree at most two. This gives three representatives. On the opposite shore use the eight five-bit row masks, sorted up to permuting the five columns. Four have weight two and four have weight three; column degrees are four, and no pair of rows or columns has more than two common points. This gives eight representatives. Thus there are 24 arm combinations, not six or twelve. For each, fill all eight residual rows by seven-bit masks of the necessary weight to reach total degree four. Require every final column to have degree four, and test both-side codegrees against all previously filled rows and columns. This covers every physical matrix with a designated valid hole (not meant to count unlabelled matrices). In each completion, rescan *all* four-row subsets, not just the normalized hole, and sum the preceding price across every admissible hole in that one matrix.

In the three arm rows, the maxima of the total score at the eight opposite arms are respectively

    10 25 24 26 24 21 26 26
    40 16 36 30 40 36 48 48
    36 16 32 28 36 32 32 36

There are 2,646,738 normalized rooted matrices tested, and at most three admissible holes in any one matrix. The ceilings are counts of necessary tests, not counts of attained actual configurations. The standard-library Node checker also checks the exact histogram of one/two/three holes for each arm combination. Run `node verify.js` or `node verify.js i n` for shard \(0\le i<n\).

The ordered Hoffman-coclique difference theorem gives at most one \((U,V)\) for each physical oriented 024. Each actual flagged source buys one unit at both \(C_0-C_1\) and \(C_0-C_2\), which are different oriented directions. Thus \(2Z\le48N_{24}\). The other term, \(Z\le27N_{22}\), uses the earlier 022 inventory (not added to this estimate).
