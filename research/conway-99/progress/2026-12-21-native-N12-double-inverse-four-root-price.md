# Four-root prices for actual double inverses of the native N12 map

Zhang, Yongxian

Fix two **actual original-native** 22-cocliques \(C,D\) meeting in eight, and fix two marked sites in each of \(S=C\setminus D\), \(R=D\setminus C\). Use the [two-inverse N12 theorem](2026-12-21-native-hoffman-337-to-135-fives.md): a unit135 with these two inverse cocliques has precisely the eight common sites \(I=C\cap D\) and the marked four sites \(F\subset S\cup R\) as its positive set. Its negative set of size 23 lies in the 63-site exterior \(O\). Work under no026 so the cross graph on the four marks is a matching. Write \(e=0,1,2\) for its edge count; write \(k=k_S+k_R\) for the sum of the two common-neighbor counts of the **two same-private-shore marked sites**, counting neighbors only in the opposite private shore. Each \(k_S,k_R\) is 0, 1 or 2. Counts below fix the two unordered marked two-sets, not just the marked cocliques.

## Residual radius and rank

Let \(W=S\cup R\) and \(A_W\) be its adjacency matrix. Because each outsider sees four of a Hoffman coclique and every member of \(S\) or \(R\) misses \(I\), the induced \(W\) is \(4\)-regular bipartite, and \(I\) is isolated in \(C\cup D\). Interlacing with the whole graph rules out more than one 4-regular component and puts every eigenvalue of \(A_W\) other than its simple \(4,-4\) in \([-3,3]\). The stated range follows for the bottom end by bipartite symmetry.

In the real \(-4\) eigenspace let \(P_E\) be orthogonal projection and let \(E_U\) be the span of \(P_Ee_i\) for \(i\in U=C\cup D\). The Gram of these site axes is \( (3I-A_U+J/9)/7\). Splitting off the seven zero-sum directions on \(I\) and the private-shore constant difference gives eigenvalues \(3/7\) and \(1\), respectively. The block on normalized constants of \(I\) and \(W\), in the Gram **before** division by 7, is
\[
 \begin{pmatrix}35/9&\sqrt{224}/9\\ \sqrt{224}/9&19/9\end{pmatrix},
 \qquad \det=49/9.
\]
Thus the only rank loss can come from private-shore zero-sum directions with \(A_W\)-eigenvalue 3. If \(M\) is the 14-by-14 cross adjacency, \(MM^t\) has diagonal 4, off-diagonal in \(\{0,1,2\}\) and total off-diagonal mass \(168\). Hence \(\sum_j\sigma_j(M)^4\le224+336=560\). Four singular values 3 together with the singular value 4 would already take \(580\); there are at most three losses. Consequently \(\dim E_U\ge33\), and the orthogonal residual space embeds in **dimension 11** (it need not have dimension exactly 11).

For any image \(f\), the centered \(x=f+\mathbf1/9\) has squared norm \(304/9\). Its fixed \(U\)-restriction is \(10/9\) on \(I\) and on the four marks, \(1/9\) on other private sites. Its mean on \(W\) is \(16/63\). The inverse constant-block coefficients **before** applying the Gram division are \(2/7\) on \(I\), zero on \(W\), because
\(35(2/7)=10\) and \(8(2/7)=16/7\). Thus that part of the projection contributes \(160/9\), leaving 16 before the nonconstant contribution. On \(W\) the nonconstant restriction is \(y=1_F-\mathbf1_W/7\) with \(\|y\|^2=24/7\). Put \(B_0=3I-A_W\) on the subspace of zero sum in each private shore. The contribution is \(7y^t B_0^+y\), where \(+\) denotes the Moore–Penrose inverse. Crucially \(y\in\operatorname{range}(B_0)\): the actual field restriction pairs to zero against every Gram null relation of the site axes. No eigenvalue zero contributes to the following moment calculation.

We have \(y^t A_W y=2e-16/7\) and \(\|A_W y\|^2=48/7+2k\), by summing the neighbor multiplicities of the two marked sites separately in each direction. Hence the spectral probability weights of \(y/\|y\|\) on eigenvalues \(\lambda\in(0,6]\) of \(B_0\) have moments
\[
 \mu=(44-7e)/12,\qquad \nu=15-7e/2+7k/12 .
\]
Let \(a=(6\mu-\nu)/(6-\mu)=(12-k)/(4+e)\). For \(0<t\le6\),
\[
 {1\over t}-{t^2-(6+2a)t+(a^2+12a)\over6a^2}
 ={(t-a)^2(6-t)\over6a^2t}\ \ge0.
\]
Averaging gives \(\mathbb E\lambda^{-1}\ge(a+6-\mu)/(6a)\). Therefore the common squared radius of the residual vectors is at most
\[
 \rho(e,k)=12-\frac{7(4+e)^2}{3(12-k)} .
\]

## Prices, with and without the last-six missing types

Two actual distinct \(f\)'s with these fixed labels differ by a nonzero neutral field supported in \(O\), so their squared distance is at least 16. A norm-14 field would be Fano, and a true Fano has one point of each shore in a native Hoffman coclique by the [original Fano–coclique table](2026-12-21-222-fano-gram-populations.md): take a maximal extension admitting the Fano, in which a native \(C\) is always eligible and is not an endpoint. Thus a Fano cannot miss \(C\). For \(m\) residual vectors with minimum squared distance \(D_0\) and common squared radius at most \(\rho<D_0/2\), the identity
\(\sum_{i<j}\|x_i-x_j\|^2=m\sum_i\|x_i\|^2-\|\sum_i x_i\|^2\)
gives \(m\le D_0/(D_0-2\rho)\).

For the ranges \(e=0,\ k=0,1,2,3\), one can also use the unit-sphere upper inner product \(s=1-8/\rho\), respectively \(1/10,5/71,1/31,-1/53\). Embed the residual space in \(\mathbb R^{11}\), and take \(b=(1+s)/(1+11s)\). The cubic \((z+b)^2(z-s)\) is nonpositive for off-diagonal inner products. Its diagonal value is \((1+b)^2(1-s)\). The normalized-by-leading-coefficient Gegenbauer relations used here are: \(\sum_{ij}z_{ij}\ge0\), \(\sum z_{ij}^2\ge m^2/11\), and \(\sum (z_{ij}^3-3z_{ij}/13)\ge0\), the last from the trace-free symmetric cubic tensors. The coefficient \(2b-s\) of the quadratic term is positive, and the resulting linear coefficient \(b^2-2bs+3/13\) is positive for all four displayed \(s\). Thus the cubic sum is at least \(m^2[(2b-s)/11-sb^2]\), a positive multiple of \(m^2\); comparing to the diagonal gives
\[
 m\le \frac{11(1-s)(2+12s)}{1-11s^2}.
\]
The cases not covered by these four \(s\)'s use only the elementary sphere inequality. With \(k=0,1,2,3,4\) in columns, the general no026 prices are
\[
 \begin{array}{c|ccccc}
 e=0&35&30&25&19&12\\ e=1&9&6&4&3&2\\ e=2&2&2&1&1&1 .
 \end{array}
\]
Consequently the total number of double-inverse images with \(e=2\) for fixed \(C,D\), but arbitrary four marks, is at most **1,736**. Indeed if \(n_c\) counts same-private-shore two-sets with \(c\) common opposite-private neighbors, then \(n_0=7+n_2\), \(n_1=84-2n_2\) from the 91 pairs and 84 common witnesses. The other shore's exact \(e=2\) placements number \((4-c)^2\): one mark in each exclusive opposite neighborhood. When \(c=2\) they each have unique image and otherwise at most two, so the total is at most \(32n_0+18n_1+4n_2=1736\).

On the rank-38 last-six face, strengthen the minimum squared distance to 20: the associated \(337=f-1_C\) fields share their positive pair, norm-16 exchange is distance eight and forces the absent 230, while norm 18 is absent. The elementary price then suffices except for the special diameter equality discussed next. The stronger table is
\[
 \begin{array}{c|ccccc}
 e=0&9&7&5&4&3\\ e=1&3&3&2&2&1\\ e=2&1&1&1&1&1 .
 \end{array}
\]

## The only remaining diameter equality is impossible

For \(e=2,k=0\) the bound is \(\rho=5\); if two images survived on the last-six face, their distance would equal 20 and their residuals would have to be opposite radius-\(\sqrt5\) points. All spectral bounds would then be equalities, so \(y\) is spectrally supported on \(2,6\), and \(B_0^+y=(5I+A_W)y/12\). At an outside site \(v\in O\) let
\[
 h=d_I(v),\quad \ell=d_F(v),\quad
 \tau=\sum_{w\sim v,\ w\in W} d_{F,W}(w).
\]
Every such \(v\) sees \(4-h\) in each private shore and \(d_W=8-2h\). Substitute the constant inverse \(2/7\) on \(I\) and the displayed nonconstant inverse on \(W\) into the original projection row. Its value at \(v\) is
\[
 16/63-2h/7-(5\ell+\tau-(9/7)(8-2h))/12
 =10/9-h/2-(5\ell+\tau)/12 .
\]
Since antipodal residuals imply \(x_f+x_{f'}=2P_U x_f\) and both outside field values are integral, this forces \(\tau-\ell\equiv0\bmod6\).

When \(k=0\), private neighbor sets of the two marked sites on each shore are disjoint, so \(d_{F,W}\) is 0 or 1. It equals 1 at all four marks (they form a perfect matching). Off the marks it equals 1 at six sites on each shore, since each pair has eight distinct opposite neighbors of which two are marked. Thus \(0\le\tau-\ell\le8-2h-\ell\). Every private site has ten exterior neighbors, so \(\sum_O\tau=16\cdot10=160\), \(\sum_O\ell=4\cdot10=40\); exactly 20 exterior sites give \(\tau-\ell=6\), all with \(h\le1\). If \(n_j\) counts heights \(j\) on \(O\), then \(\sum h=112,\ \sum\binom h2=56\), so \(n_0+n_3+3n_4=7,\ n_1=3n_3+8n_4\). The condition \(n_0+n_1\ge20\) allows only \((n_0,n_3,n_4)=(0,7,0)\) or \((0,4,1)\). Thus the 20 special sites all have \(h=1,\ell=0\). Each has three neighbors in **each** of the six unmarked \(d_{F,W}=1\) sites on its corresponding private shore. On either such six-set this uses \(20\binom32=60\) common-neighbor witnesses, above \(2\binom62=30\). This rules out equality and proves uniqueness in the last entry case \(e=2,k=0\).

In the last-six face the \(e=2\) total for fixed \(C,D\) is therefore at most \(868+2n_2\le952\). For completeness, \(e=0\) choices for a first-shore pair of codegree \(c\) are \(\binom{6+c}{2}\), and \(e=1\) choices are \((8-2c)(6+c)\) (one exclusive neighbor and one miss of both marks). Using only \(k\ge c\) and the last-six table, the corresponding aggregate prices are \(13293-19n_2\) and \(11592-44n_2\). The three cases sum to at most \(25753-61n_2\) for fixed actual \(C,D\). These are prices on actual double-inverse fields, not on all of \(U135\) or on a varying collection of coclique pairs.
