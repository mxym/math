# Walsh-dual equivalence is rare on a maximal affine-derivative stratum

Let \(f:\mathbb F_2^{2n}\to\mathbb F_2\) be bent, so its Walsh transform has magnitude \(2^n\), and let \(f^*\) be the Boolean function giving the signs of its Walsh transform. Write \(L(f)=\{a:D_af\text{ is affine}\}\). We say that \(f\) is **EA-equivalent to its dual** if an invertible affine change of variables and addition of an affine function take \(f\) to \(f^*\). This is not the requirement \(f=f^*\).

Let \(\mathcal F_n\) be the set of truth tables for which \(f\) is bent, has algebraic degree \(n\), lies outside the completed Maiorana–McFarland class \(\mathcal M^\#\), and has \(\dim L(f)=n-2\), the maximal value in that stratum. Put \(r=n-2\) and \(N=2^r\). We prove
\[
 \boxed{\displaystyle
 \frac{|\{f\in\mathcal F_n:f^*\sim_{\rm EA}f\}|}{|\mathcal F_n|}
       =\left(\frac{62}{63}+o(1)\right)
          28\,2^{4(r+1)}\left(\frac{5}{32}\right)^{N}. }               \tag{1}
\]
The count is with uniform truth-table weight, not equal weight on EA classes. It quantifies rare dual equivalence throughout this growing stratum, not only in its eight-variable absolute-extremum subclasses. It does not classify all bent functions or discuss use in a scheme.

## 1. The slice table and the induced EA map

We use the [affine-derivative normal form and its maximal-degree criterion](https://github.com/mxym/math/blob/fa47ae48b6b53bb9d033ad8aac7faf111d3ff55c/research/euclidean-tensor-geometry/theoretical-cryptography/bent-outside-mm-affine-derivative-extremum.md), in the case of degree \(n\) and \(\dim L(f)=r=n-2\). After an EA change the normal form is
\[
             f(u,v,z)=u\cdot v+g_v(z),
        \qquad u,v\in\mathbb F_2^r,\ z\in\mathbb F_2^4.                \tag{2}
\]
Each \(g_v\) is a four-variable bent quadratic. Write \(A_v\) for its nonsingular alternating polar matrix, with the six upper-triangular coefficients in order \(12,13,14,23,24,34\). For a general alternating matrix \(A\), its Pfaffian is
\[
            q(A)=a_{12}a_{34}+a_{13}a_{24}+a_{14}a_{23}.
\]
The \(28\) matrices with \(q(A)=1\) are precisely the nonsingular ones. Each allows \(2^5=32\) affine terms, giving \(896\) slice choices.

For clarity, the admissibility tests from the normal form are: degree \(n\) iff \(\sum_v A_v\ne0\); nonmembership in \(\mathcal M^\#\) iff the orthogonal complement of \(\operatorname{span}\{A_v\}\) for the polar form of \(q\) has no nonzero \(q\)-zero. The latter follows because a common two-dimensional \(\mathcal M\)-subspace of the slices would give a decomposable nonzero two-vector annihilating every \(A_v\), and the nonzero decomposables are the Pfaffian-zero vectors, after the opposite-pair coordinate swap. The former follows by reading the top product of all \(v\) variables in the quadratic coefficients of the \(z\)'s. Any table meeting both tests has exactly the \(u\)-space as \(L(f)\), by the maximal bound \(n-2\). Those tests are unchanged by replacing \(g_v\) by \(g_v^*\): the dual of a quadratic with polar \(A\) has polar \(A^{-1}=\star A\), the swap of opposite coordinate pairs, which is linear and preserves \(q\).

Summing the Walsh transform of (2) first in \(u\) shows that its dual, after swapping the \(u,v\) names, is
\[
                     f^\dagger(u,v,z)=u\cdot v+g_v^*(z).              \tag{3}
\]
Any EA map taking \(f\) to (3) preserves the \(u\)-space \(L(f)\) under its linear part, and also the common kernel \(\{v=0\}\) of the linear parts of the derivatives along \(L(f)\). Consequently it is block triangular in the order \(u,z,v\). Restrict it to \(u=0\). There is an affine permutation \(\varphi\) of the label space, a fixed \(M\in\mathrm{GL}_4(2)\), and functions \(t_v,\ell_v,\beta_v\) of \(v\), of degrees at most \(1,1,2\) respectively, such that
\[
           g_v^*(z)=g_{\varphi(v)}(Mz+t_v)+\ell_v\cdot z+\beta_v.        \tag{4}
\]
Indeed \(v'\) depends only affinely on \(v\); \(z'=Mz+t_v\) on that section; and the original term \(u'\cdot v'\), together with the affine output addition, supplies the last two terms. The bound on the degree of \(\beta_v\) includes the product of two affine functions of \(v\). For upper bounds there are at most \(2^{O(n^2)}\) possible full EA maps. We will construct all the most numerous schedules in (4) directly, so no converse to the general necessary condition is needed.

## 2. Exactly 140 slice colors at the best fixed label

For \(M\in\mathrm{GL}_4(2)\), \(t,\ell\in\mathbb F_2^4\), \(\beta\in\mathbb F_2\), let
\[
 \mathcal C(M,t,\ell,\beta)
     =\{g\text{ a four-variable bent quadratic}:
                        g^*(z)=g(Mz+t)+\ell\cdot z+\beta\}.
\]
The maximum cardinality is \(140\). It is attained exactly when \(M\) is nonsingular alternating, \(\ell=t\), and \(\beta=0\).

First, translation \(g'(z)=g(z+t)\) turns the condition into the case with shift zero, slope \(\ell+t\), and the same \(\beta\). A coordinate change \(g'(z)=g(Pz)\) transports \(M\) to \(P^{-1}MP^{-\mathsf T}\), by the usual dual change \(g'^*(z)=g^*(P^{-\mathsf T}z)\). Thus all nonsingular alternating \(M\) are equivalent for this count.

For a slice polar \(A\), the necessary polar condition is \(A^{-1}=M^{\mathsf T}AM\). Write \(\Gamma_M(A)=M^{\mathsf T}AM\). On the six-dimensional split quadratic space of alternating forms the image of \(\mathrm{GL}_4(2)\) under congruence has order \(20160\), is faithful, and has index two in the orthogonal group. For faithfulness, an element acting trivially on exterior two-vectors preserves every two-plane and hence every line. The full orthogonal group here is \(S_8\) on the even-weight subspace of \(\mathbb F_2^8\) modulo the all-one vector, with \(q(x)=\operatorname{wt}(x)/2\bmod2\). This is a split six-space, its \(28\) norm-one vectors are the two-subsets, and the permutation action is faithful. The orthogonal group has order \(40320\), as follows by counting ordered hyperbolic bases, giving equality. The index-two congruence group is therefore \(A_8\). The opposite-pair swap \(\star\) is outside it: in exterior coordinates it takes the space spanned by \(e_{12},e_{13},e_{14}\), which has a common exterior factor, to one without a common factor, a property no congruence can change. Thus \(\Gamma_M^{-1}\star\) ranges bijectively over the odd permutations of this model, and its fixed two-subsets give the possible \(A\)'s.

Take \(M_0\) with columns \(2,1,8,4\) in binary-vector encoding, i.e. the matrix exchanging coordinates 1 and 2, and 3 and 4. It is nonsingular alternating. The map \(\Gamma_{M_0}^{-1}\star\) swaps only the opposite coefficients \(a_{12},a_{34}\); it is the orthogonal symmetry in the norm-one direction \(M_0\), hence a transposition in the eight-point model. Under the model this symmetry is precisely swapping the two coordinates in a two-subset, since the polar form is the binary dot product there. All 28 nonsingular alternating \(M\)'s are congruent and therefore induce a transposition: equivalently their fixed-polar counts are all 16, which among odd permutations is possible only for transpositions. There are 28 transpositions, so these are all the corresponding \(M\)'s. An odd permutation other than a transposition fixes at most six two-subsets. To see this, count pairs of fixed points and its two-cycles. It has at most four fixed points; if it has four, its motion on the other four is a four-cycle. If it has at most three, the bound \(\binom{3}{2}+\lfloor (8-3)/2\rfloor\) or the smaller corresponding bounds suffice.

Write \(g(z)=Q_A(z)+b\cdot z+c\), with no affine terms in \(Q_A\), and reduce to \(t=0\). The transformation of the Walsh signs for such a translation of frequencies gives
\[
       g^*(z)=c+\epsilon_A+Q_A(A^{-1}(z+b)),
\]
where \((-1)^{\epsilon_A}\) is the sign of \(W_{Q_A}(0)\). Given \(A\) matching the polar condition, comparing the linear terms in \(z\) imposes an affine equation in \(b\) whose homogeneous matrix is \(A^{-1}+M^{\mathsf T}\). Each admissible \(b\) allows both values of \(c\). For \(M\) not alternating this matrix is never zero, so there are at most \(2\cdot8\cdot6=96\) choices of \(g\). For \(M_0=M_0^{-1}\), both matrices in the sum are alternating. Except at \(A=M_0\), its rank is at least two, giving at most four \(b\)'s per \(A\); there are 15 such fixed polars. At \(A=M_0\), \(Q_A=z_1z_2+z_3z_4\), so the slope must be zero and the constant comparison is \(Q_A(b)=\beta\). There are 10 solutions for \(\beta=0\) and 6 for \(\beta=1\). The bound is therefore \(2(15\cdot4+10)=140\), and a nonzero slope or \(\beta=1\) cannot attain it.

It remains to verify the matching lower for \((M_0,0,0,0)\) and identify its polar support. This is a fixed sixteen-row calculation, included here so it does not depend on a search over EA maps. List the matching \(A\)'s as bit masks, low bit first:
\[
 \begin{array}{c|l}
 \#\{b:g^*(z)=g(M_0z)\text{ with }c=0\}& A\\\hline
 10&33\\
 4&12,14,18,22,26,28,35,37,39,41,43,49,53,57,63 .
 \end{array}
\]
To obtain these counts compute, for each \(b,z\in\{0,\ldots,15\}\), the signed sum
\(\sum_x(-1)^{Q_A(x)+(b+z)\cdot x}\) over those same sixteen masks, and check it equals \(4(-1)^{Q_A(M_0z)+b\cdot M_0z}\). All masks in the table satisfy \(a_{12}=a_{34}\), \(q(A)=1\), and exhaust the solutions to these two equations. They span the hyperplane \(W=M_0^\perp\) of the Pfaffian polar form and their pairwise differences span it as well: for example, differences from mask 12 include independent masks \(2,30,26,22,45\). Thus \(W^\perp\) consists of zero and \(M_0\), of norm one. This proves the local maximum and its exact equality conditions.

## 3. Which schedules determine the asymptotic count?

If the affine label permutation \(\varphi\) in (4) is not the identity, it fixes at most \(N/2\) labels. At a fixed label there are at most \(140\) colors. On a cycle of length at least two, a single slice determines the rest, since duality and each affine change in (4) are bijections. There are at most \(896\) choices per such cycle. As \(140>\sqrt{896}\), any given nonidentity-label EA map allows at most \(140^{N/2}896^{N/4}\) tables, exponentially fewer than \(140^N\).

When \(\varphi\) is the identity but \(M\) is not alternating, the bound is \(96^N\). Otherwise the local maximum requires \(\ell_v=t_v,\ \beta_v=0\) at each label. Unless these equalities hold identically, they fail on at least \(N/4\) labels: any nonzero affine component has weight at least \(N/2\), and a nonzero polynomial of degree at most two has weight at least \(N/4\). The latter weight bound follows by induction on the variables, writing the polynomial with one variable exposed as \(g(v')+v_r h(v')\): if \(h\ne0\), at least one value on each pair with \(h=1\) is nonzero, and if \(h=0\) the count doubles. Such a map therefore allows at most \(140^{3N/4}139^{N/4}\) tables. Even after the factor \(2^{O(n^2)}\) for all possible maps, all these cases are exponentially negligible relative to \(140^N\).

The remaining schedules are exactly the choice of one of the \(28\) alternating \(M\)'s and one affine function \(t(v)=Tv+t_0\) to \(\mathbb F_2^4\), with \(\ell_v=t_v\) and \(\beta_v=0\). Each such schedule is implemented by an EA map on (2): replace \(z\) by \(Mz+t(v)\), replace \(u\) by \(u+T^{\mathsf T}z\), and add \(t_0\cdot z\). This gives exactly
\[
              28\,2^{4(r+1)}
\]
product sets of tables, each with \(140^N\) members before the two admissibility tests. Distinct such sets have exponentially small overlap. For different \(M\) their polar supports are different hyperplanes, since the \(M\)'s induce different transpositions of the six-space and these have distinct fixed hyperplanes. For a fixed \(M\) and different \(t\)'s at a given label, translation changes the allowed linear parts on the special polar \(M^{-1}\) by a nonzero vector. In the \(M_0\) coordinates its allowed set is the zero set of \(Q_{M_0}(b)\), with no nonzero translation period because its polar is nondegenerate. Thus the local color sets differ. Two distinct affine maps \(t(v)\) differ at at least \(N/2\) labels. In either case the intersection of two schedule sets has size at most \(140^{N/2}139^{N/2}\). Their number squared is \(e^{O(n)}\), so overlaps are negligible even for the leading prefactor.

## 4. Admissibility and translation back to truth tables

For a uniform random slice from a maximal schedule, the polar support is the displayed sixteen-mask set up to a common congruence. Its distribution is independent of the affine \(t(v)\) at each label (translation changes only lower terms). The span of all \(N\) draws equals \(W\) except with exponentially small probability, since that support spans \(W\) and every support element has fixed positive probability. Their sum tends exponentially to uniform on \(W\), of size \(32\): every nontrivial Fourier coefficient has absolute value strictly below one because the differences of support elements span \(W\). Thus the two admissibility tests keep a fraction \(31/32+O(e^{-cN})\) of the tables in each maximal schedule. For the unrestricted \(896^N\) tables the same argument uses the entire six-space: all \(28\) polars and their differences span it. For example independent differences from mask 12 include \(1,2,30,26,22,45\). The span condition gives nonmembership in \(\mathcal M^\#\) with probability \(1-O(e^{-cN})\), and the sum is nonzero with probability \(63/64+O(e^{-cN})\).

Finally, the ratio for the normalized table model is the ratio for all truth tables in \(\mathcal F_n\), not just an upper or lower comparison to it. Indeed each such truth table has an intrinsic triple \((L,b,c)\) defined by its affine derivatives \(D_a f(x)=b(a,x)+c(a)\). In the maximum-degree case of the normal form the restricted polar on \(L\) is zero, \(b:L\to(\mathbb F_2^{2n})^*\) is injective with image annihilating \(L\), and \(c\) is linear. For each such triple, fix one linear splitting giving the \(u,v,z\) of (2), with \(v\) obtained by evaluating the functionals \(b(a,\cdot)\) in a chosen basis of \(L\). Add an affine function extending \(c\) to normalize the derivative constants. Then admissible tables are in bijection with that fiber, because they have no additional affine directions. The property \(f^*\sim_{\rm EA}f\) is invariant under any EA change: an invertible affine input change and an affine output change induce an affine input change and affine output change on the Walsh signs by changing variables in the sum. Hence the proportion is identical in every triple fiber. The ratio of the prefactors \(31/32\) and \(63/64\) is \(62/63\); the ratio of the color counts \(140/896\) is \(5/32\). This establishes (1).

## 5. Prior scope and finite reproduction

[Carlet, Danielsen, Parker and Solé](https://yunes.informatique.univ-paris-diderot.fr/raw/bfca/books/BFCA08.pdf) study literal self-duality and anti-self-duality, including constructions and small-dimension results, not the truth-table density for equivalence to the dual in this stratum. [Carlet–Villa](https://doi.org/10.1007/s10801-025-01415-5) treat affine derivatives and duality. The pinned normal-form note supplies the extremal-stratum reduction, and its eight-variable-core assertion concerns the equality case of a different (absolute dimension) bound. Here the \(n-2\) derivative stratum is at degree \(n\), and the slice coefficients and their affine schedules are needed for the prefactor, not just the polar-table count. The companion checker uses direct exact Walsh-transform arithmetic in four variables, independent polar/rank tests, and a lifted finite example.
