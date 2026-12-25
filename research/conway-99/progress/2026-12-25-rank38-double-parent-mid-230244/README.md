# The actual 230/244 second-payer field: per splitting, at most two 341s and one 448, plus native-axis costs across splittings

Zhang, Yongxian

At rank 38, count only actual selected six-bad (P,X) marks under the [shared genuine-341](https://github.com/mxym/math/commit/b70e9ad12b4c72cf134be94b9267617ff95b0c11) and [shared genuine-448](https://github.com/mxym/math/commit/99f08f9ae157d7ba1afbbb8c6e7aee87cb21f7a0) theorems. An eligible 341 or 448 has at most two such payments. Each **extra** payment has a physical mid-sum W=X+X′ from two different genuine 125s, equal original residue; W has charge two and square 30 or 44. The 230 is genuine. The 244 needs no unit assumption. Here we bound the actual parent fields giving the same W and then the same unordered splitting {X,X′}; we do not assume every formal splitting is realized.

## At most one 448 at the same real splitting

Fix an orientation (X,X′). For any compatible 448 parent, X−X′=D_T−D_U for disjoint anticomplete three-point paths. On T the center is X-zero, its two leaves X-positive and their only two common neighbors are X-zero (the original root pair). All three U sites are X-negative. Every T is therefore disjoint from every U of every other inverse. Two inverses would give the balanced integer vector
~~~
 f=1_T+1_(U′)−1_U−1_(T′),    (3I−A)f=0.
~~~
If nonzero, f takes values ±1 on disjoint supports and its positive support induces minimum degree at least three by Af=3f. With at most five vertices this is impossible: at order four this requires a forbidden K4, and at order five the complement would be a matching and isolated vertices, with an adjacent original pair having at least two common neighbors. A repeated T leaf leaves at most five positive sites and is therefore impossible. If neither leaf is repeated, both positive leaves have at most one neighbor on the part T minus T′. Each needs two or more neighbors in the at most three U′ sites. They would have a common X-negative neighbor there, contradicting the actual zero-root property. Thus f=0. By the sign-disjointness of the T and U groups this forces T=T′, U=U′. The two leaves of T determine Q by their two common neighbors and the unique omitted edge cap of Q (the only X-zero cap) determines the pivot. It now determines Z=D_Q−X+d_s. This proves at most one 448 at the fixed unordered real splitting; reversing X,X′ cannot double it. A 244 splitting cannot pay a 448 at all.

## At most two 341s at the same real splitting

For each such parent Y_i write (Q_i,U_i) for the disjoint root squares of its two payments, oriented so D_(Q_i)−X=D_(U_i)−X′=Y_i. Each Q_i root has (X,X′)=(0,−1); each Q_i hat has X=+1 and X′=0 or −1. The U_i conditions are reversed. Consequently every Q_i is disjoint from every U_j, even across distinct parents. Distinct Q_i have disjoint root pairs: any X-positive hat outside Q_j misses the whole Q_j, since Y_j=D_(Q_j)−X is unit. If a shared root existed, both hats of Q_i would belong to Q_j and their two common roots determine the same square, hence the same Y. Two Q_i intersect only in possible shared hats.

In fact **no hat is shared** by two different Q_i. If just one hat is shared, from D_(Q_1)−D_(U_1)=D_(Q_2)−D_(U_2) obtain the nonzero signed-unit 3-eigenvector with positive support (Q_1 minus Q_2) union (U_2 minus U_1) by taking the same indicator difference as above. The first of these two parts induces a three-point path on the two roots and the remaining hat. Each of its two leaves must gain at least two neighbors in U_2 minus U_1 to reach minimum degree three. A site outside the square U_2 can meet at most two of its vertices, and if two then they are adjacent: opposite corners already use both their common neighbors inside the square. The two leaves are therefore caps of two distinct edges of U_2 (uniqueness of the triangle cap). These edges cannot be incident, since the two leaves have only their two Q_1 hats as common neighbors and none lies in U_2. Hence their two edge pairs cover all four U_2 sites. The center of our positive path cannot touch any of those four sites. Indeed it is adjacent to each leaf cap, and the corresponding two U_2 endpoints already form a matched edge in the neighborhood of that cap. The center now has only two positive neighbors, a contradiction. Two shared hats would already give the same roots and Q. By symmetry also all U_i hats are disjoint across distinct parents.

If W has square 30, the two root squares of each parent have one cross-hat edge. The other hat of each square contributes a true W-positive site; all these sites are distinct across the two sides and all parents. There are only four W-positive sites. If W has square 44 the two squares are anticomplete, so every parent uses **four** different W-positive unit sites, and again these are disjoint across parents. A positive-charge-two integral field of square 44 has sum of w(w+1)/2 equal to 11, so has at most eleven positive sites, even with doubles elsewhere. In either case at most **two true 341 parents** pay at a given actual splitting. Combined: at most three extra payments per realized 230 splitting, two per realized 244 splitting.

## Unoriented native axes shared by all splittings at the same W

Let m_W be the number of distinct realized unordered splittings at W. For each select the unoriented integral line represented by F=2X−W=X−X′. It is neutral, native, perpendicular to W and has square s=100−W², respectively 70 and 56. The integral positive-charge constituents all have the same centered residue across these splittings: for each it is one half the residue of W since seven is odd. Thus either signed difference (F±G)/2 for distinct splitting lines is a nonzero neutral native field. Its square is a positive multiple of 14 (native means zero quotient at seven, and it is neutral of even square). By the [all-rank-38 native 014 absence](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962) its square is at least 28. The two squares sum to s. When s=70 they must equal 28 and 42, hence |F·G|=14. When s=56 they are both 28 and F·G=0.

For any fixed W the native lines obtained from different unordered pairs of splitting lines are distinct within each squared-norm inventory. Indeed an equality F±G=±H±K with disjoint indices has product with F of absolute value at least s−14>28 on the first side and at most 28 on the other. If there is exactly one shared index, take the product with the nonshared index instead for the same contradiction. The two orthogonal-case 028 axes from a given pair are themselves distinct. If A28,A42 denote actual *unoriented raw-native* stocks (not necessarily signed-unit), this gives for each individual W
~~~
 square 30: binom(m_W,2) ≤ min(A28,A42);
 square 44: 2 binom(m_W,2) ≤ A28,  m_W ≤ 43.
~~~
The 43 follows since neutral F live in the real 44-dimensional minus-four space and are orthogonal to the nonconstant projection of W. For square 30 also m_W≤946 since the symmetric tensors F⊗F on this 43-space are independent: their Gram has diagonal 70² and off-diagonal 14². The axis inventories in these displays may recur at different physical W; no summation without that index is claimed.

In particular, with D the number of extra actual payments after allowing one per eligible parent field (341 and 448 counted together),
~~~
 D ≤ 3 Σ_(actual 230) m_W + 2 Σ_(actual eligible 244) m_W,
~~~
in addition to the previous single-parent caps. This is a rank-wide inverse bound including genuine material rather than just a table of possible matrices. It does not exclude a complete rank-38 marker entry or assert that any double payment occurs.

Run python3 -I -B verify.py. The verifier checks the five-site minimum-degree obstruction, all missing-hat cross-edge patterns in a four-cycle, the two sign labels/inventories, and the axis and mid-sum arithmetic.
