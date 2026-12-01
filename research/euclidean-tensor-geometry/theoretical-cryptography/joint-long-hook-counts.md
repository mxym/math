# Joint counts for two long hook lengths of a partition

Let \(P(r)\) be the partition number, with \(P(0)=1\) and \(P(r)=0\) for \(r<0\). For each \(t\ge 1\) define
\[
 U_t(r)=t\sum_{j\ge 0}P(r-jt),\qquad
 V_t(r)=t\sum_{j\ge 1}P(r-jt).
\]
These are finite sums under the stated convention. The classical single-length identity of Bessenrodt and Bacher–Manivel gives \(V_t(r)\) as the number of occurrences of hooks of length \(t\), summed over all partitions of \(r\). This is generally not a count of partitions. Here a different count is evaluated: the number of partitions containing **both** specified lengths when their sum exceeds the size of the partition.

## Exact theorem

Let \(1\le h<k\le n\) be integers with \(h+k>n\). Write \(r=n-k\) and \(s=k-h\). There are \(kP(r)\) partitions of \(n\) containing a hook of length \(k\), each with a unique such hook. Among those partitions, let \(D\) count the ones with two hooks of length \(h\). There cannot be more than two. Precisely,
\[
 D=
 \begin{cases}
  U_{k-2h}(r),& k>2h,\\
  0,& k=2h,\\
  V_{2h-k}(r),& k<2h .
 \end{cases}
\]
The counts with exactly zero, one, and two occurrences of length \(h\), **within** the cohort containing length \(k\), are respectively
\[
 kP(r)-2U_s(r)+D,\qquad
 2U_s(r)-2D,\qquad D.
\]
In particular \(J_{h,k}(n)=2U_s(r)-D\) partitions have both lengths. The total number of length-\(h\) hook occurrences within the cohort, counting twice those partitions with two such hooks, is \(2U_s(r)\). If \(h>n/2\), then \(k<2h\) and \(2h-k>r\), so \(D=0\).

### Geometry and bead-gap coordinates

The hook at a box consists of that box, the boxes strictly to its right in its row, and the boxes strictly below it in its column. Two hooks whose corner boxes differ in both coordinates can intersect in at most one box. If the two hooks intersect, their corners are in northeast–southwest position, say \((i,j)\) and \((i',j')\) with \(i<i'\) and \(j>j'\). The diagram then also contains \((i,j')\), which belongs to neither hook. Hence whether or not they intersect, such hooks have total length at most \(n\). Under \(h+k>n\), every length-\(h\) hook in a partition containing the \(k\)-hook must share the latter's row or column. Hook lengths strictly decrease along each row and each column, so there is at most one candidate of each kind.

For a partition \(\lambda\), extend the parts by zeros, and use
\[
 B_\lambda=\{\lambda_i-i:i\ge1\},\qquad
 \mathbb Z\setminus B_\lambda=\{j-1-\lambda'_j:j\ge1\}.
\]
Indeed, between consecutive beads \(\lambda_{i+1}-(i+1)\) and \(\lambda_i-i\), the intermediate integers are \(j-1-i\) for \(\lambda_{i+1}<j\le\lambda_i\); these \(j\) satisfy \(\lambda'_j=i\). The remaining gaps are those above the first bead and correspond to \(j>\lambda_1\). For \(x=\lambda_i-i\) and \(y=j-1-\lambda'_j\), a box \((i,j)\) exists exactly when \(x>y\), in which case the length of its hook is \(x-y\). This follows from the formula \(x-y=\lambda_i-j+\lambda'_j-i+1\): at a box both summands before the final \(1\) are nonnegative; outside the diagram both are at most \(-1\). Hook corners in a common row share their bead, and those in a common column share their gap.

Replacing one bead \(x\) by a gap \(y\) makes a valid beta set: after decreasing sorting, its tail is unchanged, because above any sufficiently negative cutoff the number of entries stays the same and all entries below that cutoff are unchanged. If \(b_1>b_2>\cdots\) is the new sequence, then \(b_i+i\) is weakly decreasing and eventually zero. Thus it represents a partition. Summing \(b_i+i\) shows that the size changes by \(y-x\).

In particular the length-\(k\) hook, when present, is unique. Two different bead-gap pairs with difference \(k\) cannot share a bead, cannot share a gap, and cannot have a bead equal to the other pair's gap. Their left moves could therefore both be performed and would reduce the size by \(2k>n\), an impossibility. It follows that partitions of \(n\) with this hook are in bijection with pairs \((\mu,y)\), where \(\mu\vdash r\), \(y\in B_\mu\), \(y+k\notin B_\mu\): move the bead from \(y\) to \(y+k\). The unique \(k\)-hook gives the inverse.

### Two directions and their overlap

In a beta set \(B_\mu\) the number of pairs \(y\in B_\mu,\ y+t\notin B_\mu\) exceeds the number with \(y\notin B_\mu,\ y+t\in B_\mu\) by exactly \(t\). The difference is
\[
 \sum_{y\in\mathbb Z} \bigl(1_{B_\mu}(y)-1_{B_\mu}(y+t)\bigr)=t,
\]
by telescoping, since the bead tail at \(-\infty\) is full and the tail at \(+\infty\) is empty. The second number is the hook count of length \(t\) in \(\mu\). The single-length identity gives \(V_t(r)\) for the aggregate of those second numbers; equivalently the sum of multiplicities of the part \(t\) is \(\sum_{j\ge1}P(r-jt)\) by removing \(j\) copies, and the hook total is \(t\) times that sum. The same identity also follows directly from the bead moves: if \(R_t(r)\) is the total number of ordinary hook pairs at size \(r\), reversing a removal identifies these pairs with upward moves at size \(r-t\). Thus \(R_t(r)=R_t(r-t)+tP(r-t)\) for \(r\ge t\), and \(R_t(r)=0\) for \(r<t\). This is the summed-over-hook-types version of Bessenrodt's addition–removal proof. In either form the aggregate of the first numbers, for upward bead moves of jump \(t\), is \(U_t(r)\). For \(t=k\) there is no hook of length \(k\) in any \(\mu\vdash r\), so each \(\mu\) has exactly \(k\) such upward moves.

For the partition obtained by moving \(y\) to \(y+k\), a length-\(h\) hook in the same row as the \(k\)-hook would use bead \(y+k\) and gap \(y+s\). Its condition is precisely \(y+s\notin B_\mu\). In fact \(y\in B_\mu,\ y+s\notin B_\mu\) already ensures \(y+k\notin B_\mu\): otherwise the difference between the bead \(y+k\) and gap \(y+s\) would be an \(h\)-hook of \(\mu\), contradicting \(r<h\). So the row condition is counted by \(U_s(r)\). Partition conjugation gives this same count for the column condition, whose candidate uses bead \(y+h\) and gap \(y\).

For the overlap, \(y+h\in B_\mu,\ y+s\notin B_\mu\) implies both \(y\in B_\mu\) and \(y+k\notin B_\mu\), again because \(\mu\) has no \(h\)-hook. These two conditions on \(y+h\) and \(y+s\) suffice since each is strictly between \(y\) and \(y+k\). For \(s>h\) they describe an upward bead move of length \(s-h=k-2h\); for \(s=h\) they contradict each other; for \(s<h\) they describe a hook of length \(h-s=2h-k\) in \(\mu\). Translating the position index is bijective for these local counts. This proves the formula for \(D\); inclusion-exclusion gives \(J_{h,k}\), and the other counts follow.

The strict sum hypothesis cannot simply be replaced by \(h+k\ge n\). For \(n=6,h=2,k=4\), a direct check of the eleven partitions of \(6\) gives eight containing both lengths. The displayed expression outside its range would instead give \(2U_2(2)=12\).

## Uniform conditional asymptotic above half the size

Assume \(n/2<h<k\le n\) and \(r=n-k\to\infty\). Uniformly for the admissible gaps \(s=k-h\),
\[
 \frac{J_{h,k}(n)}{kP(r)}
 = (1+o(1))\,\frac{2s}{k\bigl(1-e^{-\pi s/\sqrt{6r}}\bigr)} .
\]
In particular if \(s=o(\sqrt r)\) this is asymptotic to \(2\sqrt{6r}/(\pi k)\), while if \(s/\sqrt r\to\infty\) it is asymptotic to \(2s/k\). This asymptotic is not asserted for the full exact range \(h+k>n\), because the overlap can matter when \(h\le n/2\).

To see uniformity, put \(T=\lfloor\sqrt r(\log r)^2\rfloor\). The Hardy–Ramanujan partition asymptotic
\[
 P(r)\sim \frac{\exp(\pi\sqrt{2r/3})}{4\sqrt3\,r}
\]
gives \(P(r-t)/P(r)=(1+o(1))\exp(-\pi t/\sqrt{6r})\) uniformly for \(0\le t\le T\). Indeed the prefactors tend to their ratio \(1\) uniformly, both arguments of the asymptotic tend uniformly to infinity, and the error in the square-root expansion is \(O(T^2/r^{3/2})=o(1)\). By monotonicity of \(P\), the sum of the exact ratios over progression terms \(t=js>T\) is at most \((r+1)P(r-T)/P(r)=o(1)\), uniformly in \(s\). The geometric series has total \(1/(1-e^{-\pi s/\sqrt{6r}})\); its relative tail beyond \(t=T\) is bounded by \(e^{-\pi T/\sqrt{6r}}\). Since the exact and geometric sums both start with \(1\), these estimates control the relative error in the sum. Now \(D=0\) under \(h>n/2\), so the exact theorem gives the result.

## Cross-check and scope

Direct finite enumeration of the boxes of all \(99{,}132\) partitions of sizes \(1\) through \(36\) compared the row-aligned count, the overlap, the joint count, and the single-\(k\) uniqueness with the formulas for all \(4{,}047\) admissible triples \((n,h,k)\). The sample includes all three cases of \(k-2h\). The finite check complements, rather than replaces, the proof.

The classical single-length hook total is due to C. Bessenrodt, *On hooks of Young diagrams*, Ann. Comb. 2 (1998), 103–110; see the attribution in [Bessenrodt and Han, *Symmetry distribution between hook length and part length for partitions*](https://www.iazd.uni-hannover.de/fileadmin/iazd/Bessenrodt/Publikationen/BH-hooktype.pdf), and [R. Bacher and L. Manivel, *Hooks and powers of parts in partitions*, Theorem 1.1](https://www.mat.univie.ac.at/~slc/wpapers/s47bachmani.pdf). For the asymptotic input see [G. H. Hardy and S. Ramanujan, *Asymptotic formulae in combinatory analysis*](https://doi.org/10.1112/plms/s2-17.1.75). For distribution results on single hook lengths see [T. Bhowmik and W.-L. Tsai, *Local Limit Theorems for Hook Lengths in Partitions*](https://doi.org/10.1007/s00026-024-00737-8). The argument here uses the classical one-length aggregate on a smaller partition and counts an overlap through the gap between two other positions. It is a two-length result only in the stated near-boundary regime, not a general joint hook distribution.
