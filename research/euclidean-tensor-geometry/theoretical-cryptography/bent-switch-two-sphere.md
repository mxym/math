# The first two spheres of the Boolean bent minimum-distance graph

Let \(V=\mathbb F_2^{2m}\), \(m\ge1\), and make two distinct Boolean bent functions adjacent when their Hamming distance is \(2^m\). We determine the common-neighbor configurations for all pairs that have a common neighbor. Adjacent edges have links consisting of disjoint squares. Every triangle is in a unique induced \(K_{2,2,2,2}\) and in exactly two four-cliques; there is no five-clique. Away from adjacency, the only nontrivial multiplicity case with intersecting switches is a codimension-two overlap. Its exact counts are governed by the zero and unit entries of a \(3\times3\) doubly stochastic matrix, and every such matrix with the allowed denominator occurs from actual bent functions.

## 1. Statements and known ingredients

An \(m\)-flat is an affine subspace of dimension \(m\). Write \(f^A=f+1_A\) for a flat \(A\), and use \(\hat h\) for the unnormalized Walsh transform of a real function \(h\). Boolean addition is in \(\mathbb F_2\). By the minimum-neighbor theorem of [Kolomeec, ePrint 2015/1203, Proposition 1](https://eprint.iacr.org/2015/1203.pdf), the neighbors of a bent \(f\) are exactly \(f^A\) for \(m\)-flats \(A\) on which \(f\) is affine. The forward implication that such a switch is bent is the Carlet construction discussed there. We use this theorem as an input.

**Theorem.** For distinct bent \(f,g\), let \(N(f,g)\) be their number of common neighbors, and \(D=\{f\ne g\}\).

1. If \(g=f^A\) is adjacent, let \(a_f(A)\) count the **other** cosets of the direction of \(A\) on which \(f\) is affine. The graph induced by its common neighbors is a disjoint union of \(a_f(A)\) four-cycles, so \(N(f,g)=4a_f(A)\). Each cycle comes from one affine \((m+1)\)-flat \(T\) containing \(A\). This \(T\) gives an induced \(K_{2,2,2,2}\), consisting of \(f,f+1_T\) and the switches on the six affine \(m\)-flats in \(T\) on which \(f\) is affine. Every triangle lies in exactly one such eight-vertex graph, in exactly two four-cliques, and in no larger clique.
2. If \(d_H(f,g)=2^{m+1}\) and \(N(f,g)>0\), then \(N(f,g)=6\) if \(D\) is an affine \((m+1)\)-flat, and \(N(f,g)=2\) otherwise.
3. If \(2^m<d_H(f,g)<2^{m+1}\) and \(N(f,g)>0\), there is an integer \(0\le k\le m-2\) such that \(d_H(f,g)=2^{m+1}-2^{k+1}\). If \(k\le m-3\), then \(N(f,g)=1\). If \(k=m-2\), the exact possible **positive** counts are
   \[
   \begin{array}{c|c}
     k&N(f,g)\\\hline
     0&10\\
     1&4,6,10\\
     \ge2&1,2,3,4,6,10.
   \end{array}
   \tag{1}
   \]
   In the third case there is an intrinsic description using any one common neighbor: the count is one plus the number of zero or unit entries in a \(3\times3\) doubly stochastic matrix with entries in \(2^{-k}\mathbb Z\). Conversely, every such matrix in the indicated dimension is realized.

A distance above \(2^{m+1}\) has no common neighbor by the triangle inequality. The multiplicity assertions in 2–3 are conditional, not an assertion that every pair at those Hamming distances admits an intermediate bent switch.

We will use two elementary consequences of the flat Walsh spectrum. If \(K\) is a linear space of dimension \(k\), fix a complement and a linear functional \(\tau\) on \(K\). For \(x\) on the complement put
\[
 h(x)=2^{-k}\sum_{z\in K}(-1)^{f(x+z)+\tau(z)}.
 \tag{2}
\]
Its Walsh coefficients all have absolute value \(2^{m-k}\), because before dividing by \(2^k\) they are the coefficients of \((-1)^f\) at the characters restricting to \(\tau\). Thus \(\sum_x h(x)^2=2^{2(m-k)}\). Also, the unnormalized Walsh coefficients of the restriction of \(h\) to any affine subspace of the complement are bounded in absolute value by \(2^{m-k}\): each restriction coefficient is a signed average of the full ones. Call a coset *saturated* for \(\tau\) when \(|h(x)|=1\), which is equivalent to affinity of \(f\) on that coset with slope \(\tau\). Translations and addition of an affine function preserve bentness and all distances.

## 2. Adjacent pairs and the octahedra

Normalize \(A\) to be \(U\) itself and \(f|_U=0\). Taking \(k=m\) in (2) with \(\tau=0\) shows that all other cosets are balanced. For each nonzero slope on \(U\), the same identity with that slope shows that **at most one** coset is affine with that slope.

A common neighbor of \(f,f^A\) is \(f^E\) for an \(m\)-flat \(E\) on which \(f\) is affine and \(|A\cap E|=2^{m-1}\). The two halves of \(E\) lie respectively in \(U\) and a second coset \(C\). Their common direction \(K\) has dimension \(m-1\) inside \(U\). The half in \(C\) must be constant, since \(f=0\) on \(U\). Balance of \(f|_C\) then forces the other half of \(C\) to be constant with the opposite value. Hence \(f|_C\) is affine of nonzero slope \(\lambda\) and \(K=\ker\lambda\). Conversely, for each such \(C\), the four choices of a half of \(U\) and a half of \(C\) give four \(m\)-flats \(E\). Each is affine for \(f\): the two halves have the same linear slope along \(K\), so their affine expressions extend across their union. These four neighbors are adjacent exactly when one choice of half is the same and the other changes, giving a square.

Squares from distinct cosets have no edges between them. Their \(E,E'\) can meet only inside \(U\); there their directions are distinct hyperplanes, by the slope uniqueness just proved. Thus they meet in at most \(2^{m-2}\) points when \(m\ge2\); for \(m=1\) there cannot be two distinct squares. This proves the edge-link formula.

For a fixed \(C\), \(T=U\sqcup C\) is an \((m+1)\)-flat. Within it \(f\), modulo affine terms, is a product of the two independent linear coordinates specifying the \(U,C\) slice and the \(\lambda\)-slice. Its affine hyperplanes are exactly the two orientations of each of the three nonzero normal vectors in their two-dimensional span. To see this last assertion, the polar alternating form is the pullback of the nondegenerate form on those two coordinates. The restriction to a hyperplane vanishes exactly when its image in that plane has dimension at most one, which is exactly the claimed set of normals. Thus the six hyperplanes are \(U,C\) and the four \(E\)'s already identified. Since switches on the disjoint \(U,C\) preserve affinity on the other, \(f+1_T\) is bent. Among these eight functions the four opposite pairs have difference \(1_T\); all other pairs differ on one affine \(m\)-flat of \(T\). This is \(K_{2,2,2,2}\).

In particular every triangle \(f,f^A,f^E\) determines \(T=\operatorname{aff}(A\cup E)\). The two neighbors adjacent to \(f^E\) in its edge-link square give the only two extensions to four-cliques. No square contains a triangle, so there is no larger clique. This also proves uniqueness of the eight-vertex block among blocks constructed this way. More strongly, any induced \(K_{2,2,2,2}\) containing the triangle must have the same eight vertices: for the two chosen adjacent vertices, the four common neighbors **inside** that graph form a square, necessarily the same component in the ambient edge link. To fix the two remaining vertices, apply the edge-link formula to **two adjacent vertices of the fixed square**, as follows. Both \(f\) and \(f^A\) lie in their link, are adjacent there, and the containing square is therefore determined. Two of its vertices are the opposites to \(f\) and \(f^A\) within the proposed block (the square consists of these four vertices). The just-constructed block gives the identical containing square, hence fixes those opposites. This proves uniqueness among all induced subgraphs of this form.

## 3. Nonadjacent pairs with a common neighbor

Write \(f^A=g^B\) for one common neighbor. Then \(D=A\mathbin{\triangle}B\) and \((f^A)|_B\) is affine. Any other common neighbor is given by a flat \(E\) on which \(f\) is affine and for which \(D\mathbin{\triangle}E\) is an \(m\)-flat. Conversely if these two flat conditions hold, \(f^E\) is bent and has Hamming distance \(2^m\) to \(g\); there is no additional affinity test to impose at the second step. Every such decomposition requires \(|D\cap E|=|D|/2\).

### Disjoint initial flats

If \(A\cap B=\varnothing\), then \(D=A\sqcup B\), and any other decomposition requires \(E\subset D\). In this case \(f|_B\) is affine as well. If \(E\ne A,B\), each intersection \(E\cap A,E\cap B\) has size exactly \(2^{m-1}\): both are proper subsets of \(E\) of at most that size and their sizes sum to \(2^m\). They are parallel hyperplanes of \(E\) (two disjoint affine hyperplanes of a vector space must be parallel). Therefore the directions of \(A,B\) intersect in dimension at least \(m-1\).

If they are parallel, \(D\) is an \((m+1)\)-flat. The two slopes on the parallel cosets must differ by (2), since \(k=m\). As in §2, \(f|_D\) has a rank-two quadratic part and exactly six affine \(m\)-flats. All give common neighbors.

If their directions meet in dimension \(m-1\) but are distinct, divide by their common direction \(K\). The four parallel \(K\)-cosets in \(A\sqcup B\) project to four affinely independent points. Indeed the two pairs form disjoint, nonparallel lines, and nonparallel lines in an affine plane intersect. The slope along \(K\) is constant within each original pair of cosets, and must differ between the two pairs. Otherwise (2) with \(k=m-1\) says that its normalized partial Walsh function has exactly four nonzero values, all of absolute value one, and its Walsh coefficients have absolute value two. Such a function has vanishing autocorrelation at every nonzero shift by Fourier inversion of its constant squared transform. Four affinely independent points have six distinct pair differences, so at each such difference the autocorrelation is a single unordered pair counted twice, and cannot vanish. This contradiction rules out the equal slopes. An \(E\) using a half from each of \(A,B\) would then not be affine. In all nonparallel cases only \(A,B\) give common neighbors. Being parallel is equivalent to \(D\) being an affine \((m+1)\)-flat, since disjoint hyperplanes inside such a flat are parallel.

### Intersecting initial flats, overlap codimension at least three

Put \(K=A\cap B\), \(\dim K=k\), and \(T=\operatorname{aff}(A\cup B)\). The distance is \(2^{m+1}-2^{k+1}\). Here \(k\le m-2\) because of the nonadjacency. Since \(|D\cap E|=2^m-2^k>2^{m-1}\), \(E\) must be contained in \(T\): otherwise \(E\cap T\) has size at most \(2^{m-1}\).

For \(k\le m-3\), any \(E\ne A,B\) attaining this overlap would need \(|E\cap A|=|E\cap B|=2^{m-1}\). Otherwise their sum is at most \(2^{m-1}+2^{m-2}<2^m-2^k\). The two intersections are affine hyperplanes in \(E\) and their directions intersect in at least dimension \(m-2>k\). This is impossible since both directions intersect only inside the direction of \(K\). The only two possible first switches are therefore \(A,B\). But \(f|_B\) is the affine restriction \((f^A)|_B\) plus the indicator of \(K\); a nonempty proper affine subspace of codimension at least two does not have affine indicator. Only \(A\) is available, so the common neighbor is unique.

### Codimension two: six points and ten centers

If \(k=m-2\), translate \(K\) to be linear, and divide \(T\) by \(K\). The quotient is \(U\oplus W\) with \(U,W\) planes over \(\mathbb F_2\); \(A,B\) project to \(U,W\). The support \(D\) is the lift of
\[
 D_0=(U\setminus\{0\})\ \sqcup\ (W\setminus\{0\}).
\]
An \(E\) contained in \(T\) whose quotient image has dimension \(e\) meets the support in \(2^{m-e}\) times the number of shared quotient points. To achieve \(2^m-2^k\) it must meet \(D_0\) in \(3\cdot 2^{e-2}\) points there. The image dimension \(e\ge2\) since a fiber has size at most \(2^k\). If \(e=4\) there are too few points in \(D_0\); if \(e=3\) this would contain all six points, which affinely span \(T/K\). Thus \(e=2\) and \(E\) is the full lift of a quotient plane.

Each triple of distinct points of \(D_0\) determines one such plane; its fourth point is their sum, outside \(D_0\). The fourth point is zero in the two pure-axis triples, and is one of the nine mixed points \(u+w\) otherwise. For a mixed point, there are exactly two triples with that sum: one takes \(w\) and the two nonzero points of \(U\) other than \(u\), the other takes \(u\) and the two nonzero points of \(W\) other than \(w\). They are complementary in \(D_0\), as are the pure-axis triples. This gives 20 planes grouped in ten unordered pairs, with a common center for the two planes of each pair. Their symmetric difference is \(D_0\).

On all six fibers of \(D_0\) the restrictions of \(f\) are affine of the same slope \(\tau\) along \(K\). Indeed the slopes on \(A\) and on \(B\) after the first switch agree along \(K\): a switch changes only a constant on \(K\). After adding a global affine function, we may suppose \(f\) is zero on \(A\) and \(f^A\) is one on \(B\), so \(\tau=0\), and \(f=1\) on the three nonzero \(W\)-fibers. To justify simultaneous normalization, choose the affine values to remove \(f|_A\), then choose their linear component on \(W\) to remove the slope of \(f^A|_B\) transverse to \(K\). Afterward the constants are fixed on \(K\) and differ by one there.

For a particular center, if its fiber is unsaturated in (2), neither of its two planes is affine for \(f\). If saturated, exactly one is affine: after subtracting the common linear slope along \(K\), affinity on the quotient four-point plane is equivalent to even parity on those four points. The two plane parities differ, because the six \(D_0\) fiber constants sum to one. The origin is already saturated. Thus the number of common neighbors is the number of saturated centers, exactly one plus the number of saturated mixed fibers.

## 4. The doubly stochastic constraint is exact

Restrict (2), normalized as above, to \(T/K=U\oplus W\). Its values on \(U\times\{0\}\) are \(+1\); on \(\{0\}\times(W\setminus0)\) they are \(-1\); write \(z_{u,w}\in[-1,1]\) for the nine mixed values. The restricted Walsh coefficients have magnitude bounded by \(4\) since \(m-k=2\). For the character trivial on \(U\), averaging over characters on \(W\) gives the sum of values on \(U\times\{0\}\), which is \(4\). Every averaged coefficient must therefore equal \(4\), forcing the column sums of \(Z=(z_{u,w})\) to be \(1\) by Fourier inversion across \(W\). Apply the same argument to \(f^A\) with characters trivial on \(W\). Its restriction on \(\{0\}\times W\) is \(-1\); the averaging saturates the lower bound \(-4\) instead. This forces all row sums of \(Z\) to be \(1\). Therefore
\[
                         M_{u,w}=(1-z_{u,w})/2
\tag{3}
\]
has nonnegative entries, row and column sums \(1\), and denominator dividing \(2^k\). A mixed center is saturated exactly at entries \(M_{u,w}=0\) or \(1\).

Conversely take any such matrix, and write \(2^k M\) as a sum of \(2^k\) permutation matrices. This follows by extracting perfect matchings from the associated \(2^k\)-regular bipartite multigraph one at a time: for a left set of \(b\) vertices, its \(2^k b\) incident edges imply at least \(b\) right neighbors. Index the permutation matrices \(P_x\) by \(x\in\mathbb F_2^k\). For each \(x\), make the sign table \(H_x\) on \(U\oplus W\) equal to \(+1\) on \(U\times\{0\}\), \(-1\) on the other \(W\)-axis points, and \(1-2(P_x)_{u,w}\) elsewhere. These 4-variable signs are bent: the trivial and one-axis nontrivial Walsh values are \(4\) or \(-4\) by the two sum conditions, and a character nontrivial on each axis gives \(4(1-2(P_x)_{u,w})\), where \(u,w\) are the unique nonzero points in the corresponding character kernels. For example the mixed sum alone is \(4z_{u,w}-1\) by the row and column sums, and the axes contribute \(1\). Thus all sixteen coefficients have magnitude \(4\).

Writing \(H_x=(-1)^{b_x}\), define
\[
                  f(x,y,u,w)=x\cdot y+b_x(u,w)
       \quad (x,y\in\mathbb F_2^k,\ u\in U,\ w\in W).
\tag{4}
\]
Summation first in \(y\) fixes \(x\) at the character's \(y\)-coordinate and leaves \(2^k\) times a four-variable coefficient of magnitude \(4\). Hence \(f\) is bent in \(2m\) variables. At \(y=0\), the two lifted axes \(A,B\) satisfy \(f=0\) on \(A\) and \(f^A=1\) on \(B\), so \(g=(f^A)^B\) is bent and is at the claimed distance with one common neighbor already given. Its partial Walsh average yields exactly the prescribed matrix (3). The same construction also shows that at this Hamming distance zero common neighbors can occur for \(k\ge1\): keep \(b_x=b\) for half the \(x\)'s and \(b_x=b+1_{(U\oplus W)\setminus D_0}\) for the other half, starting with a single permutation pattern \(b\) above. The changed \(b_x\) is bent because it equals \(1+b+1_{D_0}\), the complement of the two-switch bent sign function. The function \(g=f+1_D\) is bent even though the toggle acts only on \(y=0\). Its Walsh difference from \(f\) is zero when the character on \(x\) is nontrivial, since all \(b_x\) agree on \(D_0\). At the trivial character on \(x\), this difference equals \(-2\cdot2^k\widehat{(H_{x_0}1_{D_0})}\), the same for every \(x_0\). As the character on \(y\) selects \(x_0\) in (4), the new coefficient is exactly \(2^k\) times that of the bent constituent \(b_{x_0}+1_{D_0}\). Along every center fiber the two values now cancel while the signs on \(D_0\) remain unchanged. The same decomposition into 20 possible first flats applies solely from the shape of \(D\), so none is affine for \(f\).

To get (1), count fractional entries of \(M\). If \(k=0\), \(M\) is a permutation. If \(k=1\), \(M\) is the mean of two permutations; their difference is trivial, a transposition, or a three-cycle after relabeling, giving \(0,4,6\) fractional entries. Generally any row or column incident to a fractional entry must be incident to at least two. If the fractional support uses two rows or two columns it must be a full \(2\times2\) square (each vertex that is incident to some fractional entry has **total** fractional row or column sum \(1\), so the numbers of such rows and columns agree). If it uses all three rows and columns there are \(6,7,8\) or \(9\) entries. Thus the only possibilities are \(0,4,6,7,8,9\). They are attained by unions, respectively, of permutation lists
\[
 \{012\},\quad
 \{012,021\},\quad
 \{021,102\},\quad
 \{012,021,102\},\quad
 \{012,021,102,120\},\quad
 \{012,120,201\},
\]
where each displayed list is averaged with positive multiplicities totaling \(2^k\). Each row used by two or more distinct outputs contributes all its occupied entries to the fractional count, independently of the chosen positive multiplicities. This proves (1).

All intersecting cases with the asserted positive counts are nonempty. For the unique intermediate cases, take two \(m\)-dimensional totally isotropic subspaces \(A,B\) of the polar form of \(x\cdot y\) with prescribed intersection dimension \(k\), e.g. the \(x\)-space and the space using its first \(k\) coordinate directions and the remaining \(y\)-directions. The two switches from this quadratic bent function have it as their common neighbor. The same quadratic with two disjoint translated isotropic flats gives both cases of §3 when \(m\ge2\): parallel translates give six, while \(A\) the \(x\)-space and \(B=e_{y,1}+\langle e_{x,1},\ldots,e_{x,m-1},e_{y,m}\rangle\) give two. For \(m=1\) the latter nonparallel disjoint case cannot occur.

## 5. Scope and verification

The published Proposition 1 and Lemma 8 of [Kolomeec](https://eprint.iacr.org/2015/1203.pdf) supply the minimal-switch rule and essentially the same partial-Walsh budget; his proof of Theorem 2 also uses balance to pass from one constant half-coset to affinity on the full coset. We add the exact edge links, eight-vertex blocks and two-step multiplicities, in particular the bidirectional \(3\times3\) model. The argument is ordinary finite Boolean Fourier geometry. It does not prove general connectivity of the bent graph, classify all eight- or ten-variable bent functions, or make any implementation or cryptanalytic claim.

The accompanying verifier exhausts the full graph on four variables, checks the bistochastic lifts with up to four constituent permutations using exact Walsh transforms, and checks representative quadratic families. It tests mathematical consequences; the proofs above do not depend on enumeration.
