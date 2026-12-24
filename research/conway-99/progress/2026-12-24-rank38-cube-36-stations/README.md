# The 36 real cube stations: one remaining incidence pattern for 16³24, six for 16²20²

Zhang, Yongxian

Consider the [two genuine four-axis cube types](https://github.com/mxym/math/commit/8829c130ea8f99f9f076a44d0d2e622e60b7626a); all signed corners divided by two are actual 018 vectors. Let \(S\) be their 36 occupied physical stations, each carrying two different nonzero unit axes; all other 63 stations are zero on all four axes. The following restrictions concern actual incidence patterns, not a proof that any of them occurs. In particular neither of the two whole cube classes is claimed absent.

### A scalar identity for the complete graph

A vertex occupied by axes \(i,j\) cannot be adjacent to an occupied vertex unless they share an axis with *opposite* signs. Otherwise choose one sign for each global axis making both corner coordinates positive, contrary to the independent positive shore of that true 018. Given \(x\in S\), let \(\delta_x\) count its neighbors in the **same** unordered axis pair as \(x\) with both signs opposite, minus the number in that same pair with exactly one sign opposite. Write \(k_y=|N(y)\cap S|\). Then
\[
 k_x=8-\delta_x\quad (x\in S).
\]
Indeed average the four opposing neighbors of the active 018 at \(x\) over sign choices with \(x\) positive: a neighbor sharing exactly one axis is active and negative with probability \(1/2\); both signs opposite contributes 1, and exactly one opposite in the same pair contributes 0. Every genuine 018 has independent shores inducing a four-regular bipartite graph. This directly gives the identity, without assuming the selected cube has any automorphisms.

Let \(s=\sum_{x\in S}(\delta_x-1)\). Using \(A^2=12I-A+2J\) on \(1_S\), together with \(\sum k_y=504\), gives
\[
 \sum_{x\in S}(\delta_x-1)^2+\sum_{y\notin S}(k_y-4)^2=7s.
\]
Consequently the same-pair doubly opposite edge count minus the same-pair singly opposite edge count is at least 18. Equality holds exactly when every occupied vertex has seven neighbors inside and every outside vertex four. These are necessary conditions on all 36 stations, not extra independent supplies.

### Shared cells on a true 016

For any true 016 axis \(r\), use its two independent eight-point shores and the [previously determined C8 incidence matrix](https://github.com/mxym/math/commit/0b59871d5d296a5139207141b6ec693bf8ffa421). In the convention of the verifier the eight negative columns have positive-neighbor bitmasks
\[
 53,77,83,106,154,166,169,212 .
\]
Write \(M\) for this \(8\)-by-\(8\) matrix, so the \(16\) support vertices induce adjacency \(\left(\begin{smallmatrix}0&M\\M^\top&0\end{smallmatrix}\right)\). The off-diagonal entries of \(2I+2J-MM^\top\) are the same-positive-shore counts of common neighbors **outside** the 016: there are two common neighbors in the full graph and all common neighbors in its support lie in the other shore. The same formula holds with \(M\) transposed on the negative shore. Both deficits are ordinary 8-cycles. Every outside vertex has equally many neighbors on the two shores, and at most two on each: three same-shore neighbors would force a triangle in the deficit cycle.

For a companion cube axis \(u\) of norm \(b\in\{16,20,24\}\), record the two vectors \(v_P,v_N\in\{-1,0,1\}^8\) of its restrictions to the \(r\) shores. Orthogonality means their sums are equal. For a sign \(\sigma\), let \(Z\) be the set of shared points on either one \(r\)-shore at which \(u=\sigma\). At each \(x\in Z\), the number of exterior neighbors in the \(u\)-support must be
\[
 d_x=4+\sigma(A_{\operatorname{supp} r} v)_x .
\]
All such neighbors have \(u=-\sigma\): since \(r\) is absent there, the two occupied stations share exactly the single axis \(u\). The total *available* exterior stations with that sign is \(h=b/2-\#\{x\in\operatorname{supp}r:u(x)=-\sigma\}\). In particular
\[
 d_x\le h,\qquad \sum_{x\in Z} d_x\le
              \min\bigl(2h,\ h+e_{\rm deficit}(Z)\bigr).
\]
The second price counts the excess over one neighbor per exterior station: an exterior station hitting \(Z\) twice uses a real same-shore common-neighbor deficit; it cannot hit three times. For \(b=16\), also forbid all core edges between equal nonzero \(u\)-signs, since that shore is independent. In this case the opposite-sign property for exterior neighbors follows from the same independence even when \(r,u\) are not in any cube. Hence the \(16,16\) intersection bound below is valid for every distinct perpendicular pair of real 016s. For \(b=20,24\) we retain the four-cube assumption.

The standard-library JS verifier tests all 5,196,627 equal-balance signed pairs of vectors in \(3^8\times3^8\), including both signs, and both physical shores. The possible relaxed common support sizes are
\[
 016\text{ with }016:\ 0,2,4,6;\qquad
 016\text{ with }020\text{ or }024:\ 0,2,4,6,8 .
\]
These are upper admissibility lists. Counting either sign or either shore alone could incorrectly permit much larger intersections.

### Consequence for the two cube types

Let \(n_{ij}\) be the number of physical stations with axes \(i,j\). These numbers are even since the two axes are orthogonal and unit, and \(\sum_{j\ne i}n_{ij}=s_i\) where \((s_i)\) are the four squared norms. In the order \(01,02,03,12,13,23\), the unmarked \(16,16,16,24\) intersection patterns number seven up to permutations preserving the costs. **Only \((4,4,8,4,8,8)\) survives.** Thus every \(016,016\) pair within a genuine cube of this type meets in exactly four sites and every \(016,024\) pair in exactly eight. Among the 25 unmarked \(16,16,20,20\) patterns exactly six survive:
\[
 \begin{gathered}
 (0,8,8,8,8,4),\ (2,6,8,8,6,6),\ (4,4,8,8,4,8),\\
 (4,6,6,6,6,8),\ (6,2,8,8,2,10),\ (6,4,6,6,4,10).
 \end{gathered}
\]
This is a necessary scope reduction \(7+25\to 1+6\), not seven genuine graphs. Run **node verify.js** with no package or external input.

Independent JS replay reproduced all 5,196,627 equal-balance assignments, the three intersection lists and the 7→1, 25→6 orbit counts.
