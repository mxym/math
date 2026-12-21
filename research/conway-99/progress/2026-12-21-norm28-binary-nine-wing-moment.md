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

## The twenty height-two sites when \(s=6\)

Let \(K=\{w:b(w)=2\}\) and \(D=\{w:b(w)=0\}\), where both sets are outside \(X\cup Y\). The set \(K\) consists of twelve members of \(B\) and eight of \(V\). The set \(D\) consists of the unused \(E\) site and the four unused \(H\) sites. Define \(t=\mathbf 1_K-\mathbf 1_D\), zero on \(X\cup Y\).

The exact neighborhood identities are
$
A1_Y=3(1+t)+1_X−1_Y,\quad A1_X=3(1−1_X+1_H−1_E),
\quad A t=1+1_X+4\,1_Y−1_H+1_E.
$
At a Y site the first identity says two matched Y links; at an X site it says four, and outside this is just 3b. The last identity follows by applying A to the first, using A²1_Y=12·1_Y−A1_Y+48·1 and A1=14·1.

Consequently each y in Y sees exactly five K points: at y its K degree less its D degree is five, and D misses Y (b=0 there). Conversely each K point sees two points of each Y_i, hence six Y sites. Every point of B outside Y, including all twelve members of K∩B, has exactly one K neighbor: it misses E,H. If a is the indicator that the two H sites with positive b are adjacent, then
$e(D)=2+a,\quad e(K,D)=2e(D)+2,\quad e(K)=11+e(D)=13+a.$
Indeed H is 2-regular with six edges, deleting two vertices leaves 2+a, and E and H are mutually anticomplete. Sum At over D: its right side sums to two (the unused E gives two, the four H give zero). Summing over K gives twenty. These are the two edge formulas. Writing K_B=K∩B and K_V=K∩V then gives
$2e(K_B)+e(K_B,K_V)=12,\qquad e(K_V)=1+a+e(K_B).$

For clarity, each V vertex has *one* V neighbor in each of the three physical E wings: in its own wing this is its mate inside the neighborhood of its E root, and for another E root the two common neighbors are its old E contact and one site in that other wing. Every site missing E has two neighbors in every E wing. These restrictions may be used jointly with, not independently instead of, the three Y--Y matches.

## The exterior defect budget for all wing populations

Write \(t=s/3\), and let \(D_{\rm ord}\) be the number of sites in \((V\cup B)\setminus Y\) with \(b=0\) or \(3\). Each such ordinary exterior site has three neighbors in \(X\) and \(3b\) in \(Y\), so \(0\le b\le3\). Since \(\binom b2=b-1+[b\in\{0,3\}]\) in that range, the two ordinary cell first moments give \(\sum_{\rm ord}(b-1)=24-2t\). The total second-moment budget is \(20\), giving
\[
 D_{\rm ord}+\sum_{w\in E\cup H}\binom{b(w)}2 = 2t-4.
\]
This is rank-free in both \(H\) decks. Since \(Y\) has size 24, the only value above \(s=21\) to check is \(t=8\). The \(B\setminus Y\) sites use at least 12 pair witnesses; the three \(E\) sites at sum eight use at least seven; and the six \(H\) sites at sum eight use at least two. This exceeds 20. Therefore \(s\in\{6,9,12,15,18,21\}\). At \(s=21\) the same convexity bounds on \(E\) and \(H\) give \(D_{\rm ord}\le4\). The 15 sites in \(V\setminus Y\) have total \(b=13\), so at least two are at height zero and at most two other ordinary exceptions are possible.

These are necessary occupation and placement constraints on the norm-28 collision case, not a physical completion or an exclusion of the incidence catalog.
