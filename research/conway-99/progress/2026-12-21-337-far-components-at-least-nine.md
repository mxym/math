# Exact cross-wing slot identity for a 337 without 026

Zhang, Yongxian

Let \(b\) be a true unit \(337\) on a hypothetical \(\operatorname{srg}(99,14,1,2)\), with positive roots \(p,q\). Assume there is no true unit \(026\). The result also holds in one fixed extension if all marks and the absence apply there. No hypothesis on the number of negative triangles is made; in particular the entire argument includes the case with no negative triangles.

The roots are nonadjacent, and neither of their two common neighbors can be zero by the [unit 026–337 transfers](2026-12-20-unit-26-37-transport.md). Thus both common neighbors are negative; denote their set by \(H\). Set \(X_p=N(p)\cap b^{-1}(-1)\setminus H\) and similarly \(X_q\), and let \(Z_p,Z_q\) be the four zero neighbors of each root. Each root has ten negative neighbors by the field equation \(Ab=-4b-6\mathbf1\), so \(|X_p|=|X_q|=8\) and \(Z_p,Z_q\) are disjoint. The remaining seventeen negative sites form \(F\). The [short far-path theorem](2026-12-20-337-short-paths.md) says \(F\) is a forest of paths of order at most four. Let \(c\) be its component count, including isolates. The bare slot identity below recovers \(c\ge9\) on its own. The [earlier paired-forest theorem](2026-12-20-conway-337-colored-paths/README.md) already gives the stronger bound \(c\ge10\), so the novelty here is the exact identity retaining the physical slot slack, not the lower bound.

Write \(K=H\sqcup X_p\sqcup X_q\), \(a_p=e(H,X_p)\), \(a_q=e(H,X_q)\), and \(a=a_p+a_q\). Let \(u\) be the number of hats in \(H\) having no neighbor in \(K\). The two hats themselves are nonadjacent: otherwise they would have the two common neighbors \(p,q\) on an edge. The negative degree of a site with \(d\) positive neighbors is \(2+d\), so each far negative has exactly two negative neighbors, each hat has four, and the whole negative graph has 45 edges. Since \(e(F)=17-c\), there are \(2c\) edges from \(F\) to \(K\), and \(e(K)=28-c\).

**Cross-wing bookkeeping.** No triangle has a positive root and two zero vertices, by the same unit transfer. In \(N(p)\), which consists of seven matched pairs, the four zeros therefore occupy four mixed pairs; the other three pairs consist of negatives. The analogous three edges at \(q\) are distinct from those at \(p\), since a repeated edge would require two common neighbors. Together these six edges exhaust all edges of \(K\) other than \(X_p\)–\(X_q\): any non-cross pair of vertices in \(K\) lies together in one of the two root links. Thus \(e(X_p,X_q)=22-c\).

Each vertex of \(X_q\) is nonadjacent to \(p\), so its two common neighbors with \(p\) lie in \(X_p\), \(H\) or \(Z_p\). It follows that \(e(X_q,Z_p)=16-(22-c)-a_q=c-6-a_q\). In the \(p\)-link each hat has a mate in \(X_p\) or \(Z_p\), so \(e(H,Z_p)=2-a_p\). Finally each \(z\in Z_p\) is nonadjacent to \(q\) and has two common neighbors with \(q\) in \(X_q,H,Z_q\). This gives
\[
 e(Z_p,Z_q)=8-(c-6-a_q)-(2-a_p)=12-c+a .
\]
Hence the total number of common-neighbor slots of the 16 pairs \(Z_p\times Z_q\) is \(32-e(Z_p,Z_q)=20+c-a\).

**Far contributors and exact slack.** For \(f\in F\), let \(p_f=d_{H\cup X_p}(f)\), \(q_f=d_{H\cup X_q}(f)\). Their zero counterparts are \(2-p_f,2-q_f\), by the two common neighbors of \(f\) with each root. Thus the number of \(Z_p\times Z_q\) slots used by \(f\) is \((2-p_f)(2-q_f)\). A far site cannot neighbor both hats, already sharing \(p,q\). Put
* \(s=\#\{f\in F:\text{ its two negative neighbors are one hat and one private near negative}\}\);
* \(t=\#\{f\in F:\text{ its two negative neighbors are in opposite private wings}\}\).

Both types are far-path isolates. As the hats have \(8-a\) neighbors in \(F\) counted over the two hats, we have
\[
 \sum_{f\in F}(p_f+q_f)=2c+8-a,\qquad
 \sum_{f\in F}p_fq_f=8-a+s+t .
\]
The second identity can be checked from the following exhaustive table; the two negative neighbors may include far sites.

| Negative neighbors relevant to the roots | \(p_f,q_f\), up to interchange of wings | Product |
|---|---:|---:|
| No hat, no private near neighbor | \((0,0)\) | 0 |
| No hat, one private near neighbor | \((1,0)\) | 0 |
| No hat, two private near neighbors in the same wing | \((2,0)\) | 0 |
| No hat, two private near neighbors in opposite wings | \((1,1)\) | 1 |
| One hat, second negative neighbor far | \((1,1)\) | 1 |
| One hat, second negative neighbor private near | \((2,1)\) | 2 |

Thus every hat incidence contributes one baseline, with one extra for either kind of marked isolate. Consequently \(F\) uses \(60-4c+a+s+t\) slots. A hat uses one additional slot exactly when its two root-link mates are both zeros, equivalently when it has no neighbor in \(K\). Let \(w\) count contributions to \(Z_p\times Z_q\) from all vertices outside \(F\cup H\). The exact identity becomes
\[
 \boxed{\quad 5c=40+2a+s+t+u+w.\quad}
\]

**Two distinct far isolates from a hat with no near negative neighbor.** Such a hat \(h\) has four distinct far negative neighbors. Its mate \(z_0\) in the \(p\)-link is zero and cannot share any far neighbor with \(h\), since the adjacent pair \((h,z_0)\) already shares \(p\). Each of the other three zeros of \(Z_p\) shares \(p\) with \(h\) and hence has at most one common neighbor with \(h\) in \(F\). Thus at least one of the four far neighbors of \(h\) has no \(Z_p\)-neighbor. Besides \(h\), its second common neighbor with \(p\) must then be another negative neighbor in \(H\cup X_p\), and it cannot be the other hat. This is a far isolate counted by \(s\). The same argument on the \(q\)-side yields an isolate with its other negative neighbor in \(X_q\). The two isolates are distinct since a far vertex has only two negative neighbors and \(X_p\cap X_q=\varnothing\). Isolates obtained from different hats are also distinct since no far vertex sees both hats. Thus **\(s\ge2u\)**.

For comparison, an internal far-path site has two neighbors in each of \(Z_p,Z_q\), and the two-subset on either side cannot repeat (the two zeros already share their positive root). Hence there are at most six internal sites. If \(i_0\) counts far isolates their exact number is \(17-2c+i_0\), since a path of order at least two has two endpoints. The slot inequality, unlike this separate six-site bound, already excludes both \(c=6\) and \(c=8\).

Now \(5c\ge40+2a+3u+t+w\). If \(a>0\) this immediately gives \(c\ge9\); if \(a=0\) then \(u=2\) gives the same conclusion. At equality \(c=9\) there are only the following possibilities:
\[
\begin{array}{c|c|l}
a&u&\text{further necessary conditions}\\ \hline
1&1&s=2,\ t=w=0;\\
2&0&s+t+w=1.
\end{array}
\]
In the second row both hats meet one private negative each, not necessarily in different wings. Both profiles at \(c=9\) are already excluded by the stronger cited paired-forest theorem; the identity can instead be used, with its nonnegative slack, at \(c\ge10\).

