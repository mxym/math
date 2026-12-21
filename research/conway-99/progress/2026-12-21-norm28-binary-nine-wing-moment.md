# At least six triangle-wing sites in the exceptional norm-28 configuration

Zhang, Yongxian

Use the [three-half collision structure](2026-12-21-independent-neutral-shore-transform-injective.md) and its [binary-nine decomposition](2026-12-21-neutral-shore-norm28-binary-nine-reduction.md). The independent 18-site set is split into three six-sets \(X_i\), each joined to its own independent eight-set \(Y_i\) by a \((4,3)\) graph; each two \(Y_i\) are joined by a perfect matching. The graph is partitioned by \(X\), the triangle \(E\), the six high sites \(H\), the 36 triangle-wing sites \(V\), and the 36 far sites \(B\), with \(Y\subset V\cup B\). The [binary-nine quotient](../unpublished-neighbor-sieve/binary-nine-support.md) gives each \(B\) site five \(B\) neighbors and each \(V\) site six \(B\) neighbors. Each \(V\) site has one \(E\) and one \(H\) neighbor. No rank or shell absence is imposed.

Put \(s=|Y\cap V|\). For \(w\notin X\cup Y\) let \(b(w)=|N(w)\cap Y_i|\), independent of \(i\) by the collision equations. Each \(Y_i\) site has three \(X_i\) neighbors and one in each other \(Y_j\), giving \(\sum_w b(w)=72\). Counting the common neighbors of pairs in a fixed independent \(Y_i\) gives \(2\binom82=56\); the six \(X_i\) sites use \(6\binom42=36\) witnesses, and the other \(Y\) sites use none because each cross-\(Y\) link is a matching. Hence \(\sum_w\binom{b(w)}2=20\). The \(E\) and \(H\) incidences give \(\sum_E b=\sum_H b=s/3\): each \(Y_i\) has the same number of wing sites, each contributing exactly one contact to each of \(E,H\). In particular \(3\mid s\).

Write \(n=24-s\) and \(p=e(Y\cap B,Y\cap V)\). The 2-regular graph on \(Y\) gives \(2e(Y\cap B)=2n-p\). There are \(3n+p\) edges from \(Y\cap B\) to \(B\setminus Y\), and \(6s-p\) from \(Y\cap V\) to \(B\setminus Y\). Consequently
\[
 \sum_{B\setminus Y}b=24+s,\qquad
 \sum_{V\setminus Y}b=48-5s/3.
\]
Applying \(\binom b2\ge b-1\) to these cells of sizes \(12+s\), \(36-s\) yields \(20\ge12+(12-2s/3)\). Thus **at least six sites of \(Y\) are in the physical triangle wings**.

## Equality at six wing sites

When \(s=6\), both cell bounds are equalities: on \(B\setminus Y\) the \(b=1,2\) populations are 6 and 12; on \(V\setminus Y\) they are 22 and 8. The other \(b\)-values are excluded there by equality in the binomial bound. In \(E\) and in \(H\) exactly two sites have \(b=1\) and all others have \(b=0\), by their first moments and the remaining second moment zero. Each \(Y_i\) uses one wing point of each of the two \(E\) labels and one under each of the two \(H\) labels. Thus the six sites lie in a single \(2\times2\) rectangle of labels, and each \(Y_i\) uses a diagonal. The two labels in an \(E\)-\(H\) pair are nonadjacent, so a cell has exactly two possible physical sites. The three groups cannot all use the same diagonal: the cell multiplicities are \(2,1,1,2\) up to swaps. Sites in one label cell cannot be adjacent, since they already have both labels as common neighbors.

Let \(U_E\) and \(U_H\) be the two occupied labels in \(E\) and \(H\). On the wing at \(e\in E\), the number of \(b=2\) non-\(Y\) sites is \(2+[e\in U_E]\). Indeed apply \(A^2=12I-A+2J\) to the indicator of \(Y_i\) at \(e\). The required neighbor sum is \(16-b(e)\); the other triangle sites supply \(2-b(e)\), the \(Y\) neighbors supply \(2b(e)\), and the remaining \(12-3b(e)\) wing neighbors have \(b=1,2\). At \(h\in H\) its two neighbors in \(X_i\) supply eight, its neighbors in \(H\) supply \(|N_H(h)\cap U_H|\), and the \(Y\) neighbors supply \(2b(h)\). Among its \(6-3b(h)\) non-\(Y\) wing neighbors, exactly \(2-|N_H(h)\cap U_H|\) have \(b=2\).

These are necessary occupation and placement constraints on the norm-28 collision case, not a physical completion or an exclusion of the incidence catalog.
