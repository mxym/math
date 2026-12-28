# Repeated actual 337 rectangles: one whole-graph bank per pair of long/short axes

Zhang, Yongxian

Let \(b\) range over genuine 337s: two \(+1\)'s, thirty-five \(-1\)'s, remaining entries zero. A common-positive-root receipt of an unoriented neutral direction \(\delta\) at \(p\) is an unordered pair of these fields, both \(+1\) at the actual vertex \(p\), differing by \(\pm\delta\). Let \(m_{p,\delta}\) count these receipts. We use a literal integral graph field as an axis (up to sign), not its residue or just its squared length. A field pair with two common roots is counted separately at each named root.

**Theorem (all ranks, no absences).** Fix an actual axis \(\delta\) of squared length 44. Any two receipts at the same \(p\) in this direction yield a rectangle of four actual 337s and an actual orthogonal transverse axis \(\epsilon\) with \(\|\epsilon\|^2=2t,\ 7\le t\le10\). At any fixed \(p\) all the resulting transverse axes are different. Even over **all roots together**, for a fixed pair of unoriented physical axes \((\delta,\epsilon)\) the rectangle multiplicities are at most
\[
\begin{array}{c|rrrr}
 t&7&8&9&10\\ \hline
 \text{multiplicity}&19&6&2&2 .
\end{array}
\]
At \(t=10\) a second rectangle requires a real Fano; at \(t=9\) it requires a real Fano or 016. In particular, with \(F(\delta),D(\delta),N(\delta),L(\delta)\) the numbers of actual Fano, 016, 018, 020 lines perpendicular to \(\delta\), respectively,
\[
 \boxed{\displaystyle\sum_p {m_{p,\delta}\choose2}\ \le\
 19F(\delta)+6D(\delta)+2N(\delta)+2L(\delta).}
\]
Here and in the Turan bound below, the unfiltered values in the usual rank-38 original ledger are exactly
\[
 F=G_{014}/2,\qquad D=G_{016}/2,\qquad N=G_{018}/2,\qquad L=G_{020}/2.
\]
These are **all physical neutral** unoriented fields of their squared lengths (cf. the [standard all-physical D definition](../2026-12-24-E10-per016-twentyseven/README.md)); the four raw neutral shells are signed unit by the station shift below, and the two orientations of each line are counted by their respective raw G. There is no extra Hoffman, station or nonunit norm-16 category. A Hoffman 22-set as a charged field has charge two; it is not a separate neutral 016 line. The old two-dot-eight-partner bound is used only as a universal necessary upper bound; any newer face on which those contacts are absent satisfies it a fortiori.

The same bound summed over actual \(\delta\)'s is valid. One may instead use only lines shown to occur as sides, or replace the four counts by the corresponding global physical populations. No bound on the number of all norm-44 axes follows just from an upper bound on the native 044 shell. No rank or whole branch is excluded here.

## Rectangles at one positive root and then at different positive roots

Write \(r(u,v)=\|u-v\|^2/2=37-u\cdot v\) for two genuine fields. The full-space bound \(r\le41\) follows from the four possible opposite hits. At a shared positive site \(p\), both fields have at least ten negative neighbours there (the equation is \(Ab=-4b-6\mathbf1\)); they share at least six such negative sites. The common positive contributes one and the secondary positives can cause at most two opposite hits; hence \(r\le32\). With **two** common positives there are no opposite hits, and each of the two common positive roots supplies six shared negative neighbours. The stars overlap on at most two neighbours, so \(r\le37-2-(12-2)=25\).

Orient \(\delta\) once and write the receipts as \(b_i,c_i=b_i-\delta\). The sphere identity gives \(b_i\cdot\delta=\|\delta\|^2/2=22\). Thus \(\epsilon=b_i-b_j=c_i-c_j\) is perpendicular to \(\delta\), and \(r(b_i,c_j)=22+t\le32\). The integral nonzero neutral floor is 14, so \(7\le t\le10\). More generally a neutral field of norm at most 24 is signed unit: at a positive double or higher subtract \(d_x=(3I-A)e_x\), obtaining charge \(-1\) of norm at most \(24+23-28=19\), below its floor 21; negate for a negative double. Here \(d_x\cdot f=7f(x)\) for neutral \(f\). These are the standard [shell floors](../../unpublished-neighbor-sieve/short-shell-moments.md). The one-root pair inequality independently follows from the [unrestricted parallel-direction lemma](../2026-12-24-unrestricted-common-root-direction-once.md).

Set \(v=22+t\). Choose signs of both axes once and for all. A rectangle with these axes has unique centre \(y\), with four corners \(y\pm\delta/2\pm\epsilon/2\), all on the 337 sphere. Its centre is perpendicular to both axes. Opposite corners have half squared distance \(v\ge29\), hence the rectangle cannot share **two** positive roots. For two distinct rectangles with these same axes their centres differ by an integral nonzero neutral \(z\) (compare identically signed corners), perpendicular to both axes. Opposite corresponding corners of the translated rectangles have half squared distance \(v+u\), \(u=\|z\|^2/2\ge7\). If the shared positive root were the same, this would exceed 32. Thus there is at most one such rectangle per \(p\), proving also the claimed distinctness within each \(p,\delta\). In particular the global rectangles carry different roots \(p_i\). In all cases \(v+u\le41\), so \(u\le12\) and \(z\) is signed unit. At a positive root \(p_i\) both axes vanish. All corners of rectangle \(j\ne i\) must be zero there: a common plus would violate uniqueness of its own root, and a minus would give a double in \(z\). This *private positive* is essential.

## A common coordinate baseline for all rectangles on the same two axes

At each site the four corner values span an interval of width \(|\delta_x|+|\epsilon_x|\le2\). Write \(k\) for the number of double sites and \(a\) for the number where both axes have a singleton. These are the heavy sites of width two. Their centres are zero; they consume respectively two and one positive corner appearances per site. At a light site (width one), two corner values are one higher than the other two; the centre is \(-1/2\) or \(+1/2\). The rectangle's shared positive consumes four of its eight positive appearances, and there is no other common positive. If \(P_i\) denotes its set of positive-centred light sites, its size \(h\) is therefore fixed:
\[
 2k+a+2h=4,\qquad L=\#\{\text{light}\}=2v-4k-2a .
\]
Let \(C=-\frac12\mathbf1_{\rm light}\) and put \(Y_i=y_i-C=\mathbf1_{P_i}+\mathbf1_{p_i}-\mathbf1_{W_i}\), where \(W_i\) consists of inactive common negative sites. Every \(W_i\) avoids **all** private \(p_j\). The common sum \(-33\) and the two displayed equations give
\[
 |W_i|=34-L/2+h=38-v-h,\quad \|Y_i\|^2=39-v,\quad
 u_{ij}=39-v-|P_i\cap P_j|-|W_i\cap W_j|.
\]
In particular \(7\le u_{ij}\le39-v\), and the positive part of \(Y_i\) has only \(1+h\le3\) sites. No \(Y_i\) is asserted itself to be an eigenvector.

## High two layers

At \(v=32\) all distinct pairs have \(u=7\). Three would give two different Fano lines of absolute product seven (polarize their three side lengths), impossible by the [all-rank Fano angular table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). The second needs a Fano.

At \(v=31\) a triangle has side labels \(u\in\{7,8\}\). Labels \(777\) and \(778\) are excluded by respective Fano–Fano products 7 and 6. Labels \(788\) force product 7 between a Fano and an 016, exceeding their [all-rank bound 6](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). For \(888\) the three \(Y_i\) have disjoint supports by the intersection formula. The ordinary 016s \(Y_1-Y_2,Y_1-Y_3\) have inner product 8. Their common eight-site part, signed as in \(Y_1\), has at most three positive sites instead of the four required by the [dot-eight theorem](../2026-12-20-dot-eight-cube/README.md). All triangles are impossible.

## The norm-16 transverse direction

At \(v=30\) the available distinct-pair labels are \(7,8,9\). An edge of label 7 is a Fano. Two such edges cannot meet: the remaining distance \(d=7,8,9\) would make the product \(14-d=7,6,5\) between two distinct Fano lines (forbidden). The 8 edges are transitive: three labels \(8,8,7\) force Fano–016 product 7, and \(8,8,9\) force the [excluded ordinary 016 product seven](../2026-12-24-rank38-twin337-demand/README.md#physical-rows). Thus the 8-classes are cliques. They have size at most three: for four \(Y_i\) at mutual label 8, \(Y_1-Y_2\) has the four distinct signed \(+8\) partners \(Y_1-Y_j,Y_j-Y_2\), \(j=3,4\). Distinctness follows already from affine independence of four real equidistant points. An actual ordinary 016 has at most two such partners on its [unique C8 deck](../2026-12-21-rank38-337-collision9/README.md#how-many-pairs-can-a-difference-carry). Finally \(999\) is excluded by [ordinary 018 product nine](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d).

There are no seven vertices obeying these three rules (8-class cliques of size at most 3, 7 a matching, 9 triangle-free). Indeed if there are five different classes, one representative per class leaves a set of five whose 7 matching has an independent triple. With four classes any four representatives must carry a perfect 7 matching; once three representatives have been fixed their one unmatched point would have to be paired to *every* choice in the remaining class, so all classes are singletons. With three classes, if one has size three, every pair of representatives from the other two must itself be a 7 (otherwise pick one of the three not joined by 7 to either); then those other two are singletons. If every class has size at most two, the total is at most six. With at most two classes the total is also at most six. This proves the claimed bound on the number of *entire rectangles*.

## The Fano transverse direction

When \(v=29\), no centre difference can be a Fano: it would be perpendicular to the actual Fano axis \(\epsilon\), contrary to [no orthogonal Fanos at any rank](../2026-12-24-no-orthogonal-fano/README.md). Thus the common total intersection of \(P_i,W_i\) per pair is at most \(39-29-8=2\). For \(n\) rectangles there are \(K=99-L-k-a\) inactive sites and all \(W_i\) must lie among the \(K-n\) non-private sites there. For \(\beta(s,b)\) the minimal sum of binomial pairs for \(s\) objects divided among \(b\) bins (balanced bin sizes), necessarily
\[
 \beta(n(9-h),K-n)+\beta(nh,L)\ \le\ 2{n\choose2}.
\]
In the six possible \((k,a,h)\) signatures, the ceilings are respectively
\((0,0,2):19,\ (0,2,1):15,\ (0,4,0):12,\ (1,0,1):16,\ (1,2,0):13,\ (2,0,0):14\).
They are necessary upper bounds, not existence claims.

## Rank-38 optional one-root improvement and interpretation

In the [six-dimensional nondegenerate quotient at seven](../2026-12-20-rank38-337-seven-common-pair.md), let \(x_i\) represent \(b_i+\mathbf1/3\). The neutral vector \(\lambda\) from \(\delta\) has \(\lambda^2=44\), \(x_i\cdot\lambda=22\). Thus \(w_i=x_i-\lambda/2\) belongs to the nondegenerate five-dimensional orthogonal complement, with \(w_i^2=15\) and \(w_i\cdot w_j=15-t_{ij}\) modulo 7. Six receipts at a fixed \(p,\delta\) cannot have all \(t_{ij}=10\): their Gram is \(3I+5J\) modulo seven and invertible. Turan's theorem and literal transverse-axis distinctness then give \(\beta(m_{p,\delta},5)\le F(\delta)+D(\delta)+N(\delta)\).

Write \(M_\delta=\sum_p m_{p,\delta}\). If \(\delta\) has \(k_\delta\) double sites, then it has \(55+3k_\delta\) zero sites; whenever it has a receipt \(k_\delta\le2\) since each of the two fields has just one positive in addition to the shared root. Consequently the boxed all-root inequality bounds \(\beta(M_\delta,55+3k_\delta)\), without assuming uniform occupancy and without multiplying the right side by a number of roots. Other radius-22 pairs lacking a common positive root are not included. The coordinate-baseline argument for two axes applies more broadly whenever the two half squared lengths have sum \(29\le v\le32\), with the same 6/2/2 caps at \(v=30,31,32\); the improved \(v=29\) value 19 used a Fano axis, not just the length sum.
