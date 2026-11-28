# Sharp d-regular matrix bounds and mixed-length chain-module centralizers

## 1. Exact maximum and construction

Let \(R\) be a commutative Artinian chain ring with identity and uniformizer \(\pi\); its ideals are the powers of \((\pi)\). Write \(k=R/(\pi)\) and \(\ell_R\) for composition length, so if \(|k|=q<\infty\) then a module of length \(D\) has size \(q^D\). Let
\[
 M=\bigoplus_{i=1}^n R/(\pi^{e_i}),\qquad 1\le e_i\le\operatorname{length}(R),\quad n\ge1.
\]
Here \(\pi=0\) is allowed when \(R\) is a field, with the usual convention \(\pi^0=1\). The ambient ring is \(\mathcal E=\operatorname{End}_R(M)\). Commuting means pairwise commuting in this ring. No assumption is made that \(R\) contains its residue field.

Set \(E=\max_i e_i\), \(s=|\{i:e_i=E\}|\), and let \(b\) be the multiset of the remaining lengths. For \(r<E\) let \(m_r\) count the occurrences of \(r\) in \(b\). Define the tail quantity
\[
 U(b)=
 \sum_{r<E}\left(\lfloor r/2\rfloor\,m_r^2+
              \mathbf1_{r\ {\rm odd}}\lfloor m_r^2/4\rfloor\right)
 +\sum_{r<t<E} r\,m_r m_t,
 \quad
 B=\sum_{r<E}r m_r .
\]
Then the largest possible composition length of a unital commutative \(R\)-subalgebra of \(\mathcal E\) is \(D\), where
\[
 \boxed{
 D=\sum_i e_i+
   \lfloor E/2\rfloor(s-1)^2+
   \mathbf1_{E\ {\rm odd}}\left\lfloor (s-2)^2/4\right\rfloor
   +(s-1)B+U(b).
 }                                                               \tag{1}
\]
For \(s=1\) the possibly negative input \(s-2=-1\) is squared before the floor, giving zero. Empty sums are zero. There is an explicit attaining unital \(R\)-subalgebra constructed below. If the residue field is finite, \(q^D\) is also the largest cardinality of a pairwise commuting subset, and every attaining set is a unital subalgebra (but we do not classify them all).

For example, lengths \(1,1,2\) give \(D=5\), and lengths \(1,2,2\) give \(D=7\). When all \(n\) lengths are equal to \(e\), the formula simplifies to \(\lfloor e/2\rfloor(n^2+1)+\mathbf1_{e\ {\rm odd}}(\lfloor n^2/4\rfloor+1)\). When \(e=1\) this is the classical Schur–Jacobson bound. The formula does not assert a result about the largest abelian subgroup of \(\operatorname{Aut}_R(M)\) in the mixed-length regime.

Here is the matrix application, with \(N\) denoting matrix dimension. For a matrix \(T\in M_N(F)\) over an arbitrary field, let \(e_{f,1},\ldots,e_{f,n_f}\) be its cyclic lengths for each monic irreducible primary polynomial \(f\). The exact largest dimension of a commutative unital \(F\)-subalgebra containing the specified \(T\) is
\[
         \sum_f \deg(f)\,D(e_{f,1},\ldots,e_{f,n_f}).                 \tag{9}
\]
Call \(T\) \(d\)-regular if each \(n_f\le d\), equivalently each eigenspace over an algebraic closure has dimension at most \(d\). Thus, as conjectured in Section 6.11 of O'Meara–Clark–Vinsonhaler over \(\mathbb C\), every such subalgebra has
\[
             \dim_F A\le \frac{d^2+1}{2d}\,N.                        \tag{10}
\]
The exact sharp bound as a function of \(N,d\) is stronger. If \(N=2dh+r\), \(0\le r<2d\), it is
\[
        L(N,d)=N+h(d-1)^2+\left\lfloor\frac{(r-2)_+^2}{4}\right\rfloor .
                                                                    \tag{11}
\]
It is attained over every field by an algebra containing a single \(d\)-regular nilpotent matrix. For \(1\le d\le N\), that witness may be chosen to have exactly \(d\) Jordan blocks. There is no restriction on the number of generators of the algebra. The fixed-matrix and uniform statements, including sharpness and equality in (10), are proved in Section 6.

## 2. Monomial reduction without a coefficient field

Every commuting subset is contained in the commutative unital \(R\)-subalgebra it generates. More generally we may bound commuting \(R\)-submodules containing \(I\). We introduce an additive filtration of \(\mathcal E\), not a base-field limit. Write \(M_i=R/(\pi^{e_i})\) and decompose
\[
 \mathcal E=\bigoplus_{i,j}\operatorname{Hom}_R(M_j,M_i).
\]
Assign the weight \(w(i,j)=2^i-2^j\) to the \((i,j)\)-summand. Nonzero weights are all distinct, by comparing their powers of two and odd parts, and diagonals have common weight zero. Multiplication is homogeneous: blocks compose only when the intermediate indices match, in which case the weights add. This holds literally over \(R\), whether or not its residue characteristic also equals its characteristic.

Let \(\mathcal E_{\ge a}\) be the direct sum of weights at least \(a\). For a commuting submodule \(A\) define \(\operatorname{in}_a(A)\) to be the projection into weight \(a\) of \(A\cap\mathcal E_{\ge a}\). Its kernel is the intersection with the strictly higher part. The filtration has finitely many nonzero layers, so the direct sum \(\operatorname{in}(A)\) of these images has the same composition length as \(A\), by additivity in these short exact sequences. It contains \(I\). If \(x,y\) lift two homogeneous initial elements of weights \(a,b\), respectively, the weight \(a+b\) part of \([x,y]\) is the bracket of those two initial elements: every higher term has weight greater than \(a+b\). Thus the initial submodule is still pairwise commuting. If the original was an algebra, the initial object is also an algebra by the same product argument, including the case where the product in that weight vanishes. It is important here that each off-diagonal coefficient is a *single entire cyclic \(R\)-module*, not a single residue-field coordinate; no dimension or layer is lost in mixed characteristic.

Consequently the length maximum can be computed among submodules given by a diagonal part and independent off-diagonal submodules. In coordinates a homomorphism \(M_j\to M_i\) is a coefficient in \(R/(\pi^{e_i})\) annihilating \(\pi^{e_j}\), so it is exactly a multiple of \(\pi^{\max(0,e_i-e_j)}\). A submodule of this cyclic coefficient module is another such ideal, determined by a valuation threshold \(t_{ij}\) with
\(\max(0,e_i-e_j)\le t_{ij}\le e_i\). The length of the chosen block is
\[
 a_{ij}=e_i-t_{ij}\in[0,\min(e_i,e_j)],\qquad i\ne j.
\]
The zero length means the absent block. Block compositions are computed by multiplying their coefficient representatives; the Hom threshold ensures that changing representatives modulo the intermediate module's length does not change the result.

## 3. Off-diagonal commutativity and the full diagonal part

In the current monomial model, distinct off-diagonal coefficient blocks can only have nonzero products when two indices compose. For three distinct indices \(i,j,k\), the \((i,j)\) and \((j,k)\) blocks commute if and only if
\[
 t_{ij}+t_{jk}\ge e_i,\quad\text{equivalently}\quad a_{ij}+a_{jk}\le e_j .
 \tag{2}
\]
The reverse product is zero. For opposite \((i,j),(j,i)\) blocks their products land in two different diagonal positions, so vanishing of both requires and is equivalent to \(a_{ij}+a_{ji}\le\min(e_i,e_j)\). If a block is absent these inequalities already hold by the individual capacities; they never exclude a genuinely zero block product. If both are present these conditions follow by testing the valuation generators and are sufficient for all multiples. These are all the off-diagonal commutator requirements.

Let \(v_j=\max_{i\ne j}a_{ji}\), \(u_j=\max_{i\ne j}a_{ij}\), with empty maxima zero. Then the above requirements are equivalent to
\[
                    v_j+u_j\le e_j\qquad (1\le j\le n).          \tag{3}
\]
Indeed at a vertex with two nonzero maxima, select blocks attaining them. Their product uses this vertex in the middle; if the other endpoints are distinct use (2), otherwise use the opposite-pair condition. When one maximum is zero the individual bound suffices. Conversely (3) at each position in (2) bounds that sum, and at both vertices of an opposite pair it gives the two required bounds.

Any diagonal entry tuple \(d=(d_i)\), \(d_i\in R/(\pi^{e_i})\), commutes with the \((i,j)\) block exactly when \(d_i\equiv d_j\bmod\pi^{a_{ij}}\). This is independent of representatives since \(a_{ij}\le\min(e_i,e_j)\). The largest possible diagonal submodule is the full common solution set of these congruences; all diagonal elements already commute with one another. Thus choosing this full solution set weakly improves length for fixed \(a\).

For \(\ell\ge1\), use a graph on the indices with \(e_i\ge\ell\): join \(i\ne j\) when \(\max(a_{ij},a_{ji})\ge\ell\). A diagonal coordinate has one residue digit at each such level. To justify the count in mixed characteristic, fix a single set of representatives of \(R/(\pi)\) and recursively expand an element modulo \(\pi^{e_i}\) as a sum of those representatives times powers of \(\pi\); each digit is unique by successively reducing at that level. Congruence modulo \(\pi^\ell\) means that all first \(\ell\) digits agree. To compute composition length even when \(k\) is infinite, intersect the diagonal submodule with the ambient diagonals divisible by \(\pi^{\ell-1}\) in each coordinate, and take its next residue layer. This layer consists precisely of the functions on the active vertices that are constant on each connected component, identifying \(\pi^{\ell-1}/\pi^\ell\) with \(k\). Every such residue function lifts: use the same representative within each component at that layer, set all other digits zero, and use that every more restrictive congruence joins an edge already present at this layer. Earlier digits are all zero. Thus the layer dimension over \(k\) is the number of components, and summing gives the diagonal length. Neither this argument nor the digit description requires absence of carries.

Now if one \(a_{ij}\) is increased by one, the off-diagonal length increases by one and the full diagonal length decreases by at most one: at just the new threshold level a single edge can merge at most two components. Consequently the total length, with the maximum diagonal part, is coordinatewise nondecreasing in \(a\). Starting from an admissible array, choose nonnegative splits \(v_i+u_i=e_i\) by adding any slack in (3) to either side, then enlarge all blocks to
\[
                  a_{ij}^{*}=\min(v_i,u_j),\quad i\ne j .       \tag{4}
\]
This dominates the original array. Any split array (4) is admissible: at a vertex its actual maxima are no bigger than its chosen \(v_i,u_i\), so (3) holds. Thus maximum length is attained by a split array. Equivalently, put \(W_i=\pi^{u_i}M_i\); the enlarged off-diagonal coefficients are precisely the off-diagonal \(\operatorname{Hom}_R(M_j/W_j,W_i)\). Their common span has square zero, and the diagonal congruence solution set is a ring preserving each of these blocks. This gives a commuting algebra for every split, not just a counting upper bound.

## 4. Trimmed minima formulation

For each threshold \(\ell\ge1\), put \(P=\{i:v_i\ge\ell\}\) and \(Q=\{i:u_i\ge\ell\}\). The off-diagonal length contribution is \(|P||Q|-|P\cap Q|\). If \(P,Q\) are both nonempty, the undirected congruence graph on \(P\cup Q\) is connected, counting the case of one vertex as connected: for disjoint sets it is complete bipartite, and for intersecting sets any common vertex meets all others. Vertices outside this union are isolated. Its diagonal cost relative to unconstrained diagonals is \(|P\cup Q|-1\). If one set is empty then both off-diagonal length and diagonal cost are zero. Therefore
\[
 D_{\rm split}=\sum_i e_i+\sum_{\ell\ge1}
             (|\{v_i\ge\ell\}|-1)_+
             (|\{u_i\ge\ell\}|-1)_+ .                          \tag{5}
\]
Deleting one maximum entry from each of the two lists \(v,u\) removes exactly one count at every level where the list is nonempty. Hence the last sum equals
\[
             \sum_{i\ne p,\,j\ne t}\min(v_i,u_j),                \tag{6}
\]
where \(p\) is any maximum index for \(v\) and \(t\) any maximum index for \(u\). In particular the function is independent of ties. More generally (6) with maxima deleted is no larger than the expression with any other one row and one column deleted: for a fixed column choice the row sums of the full matrix of minima increase with \(v_i\), and the analogous statement holds for columns. Formula (6) is always zero for \(n=1\); the coming bound covers that case as well.

## 5. Optimizing mixed lengths exactly

We first compute an untrimmed optimum for any multiset of lengths \(b_i\). For a split \(v_i+u_i=b_i\), the objective without deleting any rows or columns is \(\sum_{i,j}\min(v_i,u_j)\). The diagonal term at \(i\) is at most \(\lfloor b_i/2\rfloor\). For two distinct indices, writing \(y=v_i+v_j\), the symmetric pair of terms is
\[
 \min(v_i,u_j)+\min(v_j,u_i)
 =\frac{b_i+b_j-|y-b_i|-|y-b_j|}{2}
 \ \le\ \min(b_i,b_j).                                        \tag{7}
\]
This pairwise bound is attained exactly when \(y\) lies between the two lengths. In a group of equal odd length \(r=2g+1\), call \(v_i\) low if \(v_i\le g\), and high if \(v_i\ge g+1\). Pairs on the same side in this group have \(y\ne r\) and lose at least one from (7). If the group has \(a\) high and \(b\) low members, the diagonal and all its pairs thus contribute at most \(g(a+b)^2+ab\le g(a+b)^2+\lfloor(a+b)^2/4\rfloor\). For equal even length \(r=2g\) the corresponding upper bound is \(g\,m_r^2\).

All of these bounds hold simultaneously with equality: choose \(v_i=\lfloor b_i/2\rfloor\) or \(\lceil b_i/2\rceil\), balancing the two choices as evenly as possible within each odd-length group. For equal odd lengths, opposite choices give \(y=r\) and same choices lose exactly one; for equal even lengths each is split in half. For different lengths the possible rounded \(y\)'s always lie between the lengths. Indeed, if they differ by one only one is odd and the rounding error is at most \(1/2\), while if they differ by at least two the error is at most \(1\). This proves the untrimmed optimum \(U(b)\), with no gap due to independent optimization of its type groups.

Next consider just the \(s\) top indices, all of length \(E\). Their trimmed optimum is
\[
 H(s-1)^2+\mathbf1_{E\ {\rm odd}}\left\lfloor (s-2)^2/4\right\rfloor,
 \qquad H=\lfloor E/2\rfloor.                                 \tag{8}
\]
If \(s=1\) it is zero. If \(E=2H\), compare deletion of maxima to deleting the same arbitrary index on both sides and apply the untrimmed bound on \(s-1\) copies of \(E\). The all-half split attains that bound. Suppose \(E=2H+1\) and \(s\ge2\). If all \(v_i\)'s are on the same side of \(H+\tfrac12\), then one of the two lists has every entry at most \(H\), so each term in the \((s-1)\)-square is at most \(H\). Otherwise a maximum \(v\)-index \(p\) is high and a maximum \(u\)-index \(t\) is low in \(v\); these indices are distinct. The remaining rows and columns share a core of \(s-2\) indices. The extra row is the low index \(t\), with \(v_t\le H\); the extra column is the high index \(p\), with \(u_p\le H\). Those \(2(s-2)+1\) terms are at most \(H\) each. By the untrimmed formula the core contributes at most \(H(s-2)^2+\lfloor(s-2)^2/4\rfloor\), giving (8). For equality choose both sides among the top indices, splitting each as \(H,H+1\) or \(H+1,H\), so that after removing one high and one low index the remaining \(s-2\) are balanced. Then all the extra row and column terms are exactly \(H\). In particular the proof handles \(E=1\) and \(s=2\) without an asymptotic or strict inequality assumption.

For arbitrary mixed lengths, (6) is at most the same sum with deletion of a maximum from each list *within the top group*, since deleting unrestricted maxima is the minimum of all such choices. The part involving only this group is bounded by (8), and the tail-only part by \(U(b)\). The cross terms are bounded by \((s-1)\sum_{j\text{ tail}}u_j\) for the surviving top rows and \((s-1)\sum_{i\text{ tail}}v_i\) for the surviving top columns. Their sum is \((s-1)B\), giving the upper bound (1).

Use the just-described top split attaining (8), and the balanced tail splits attaining \(U(b)\). Every tail value in both lists is at most \(H\), since all tail lengths are smaller than \(E\); every top value is at least \(H\). Thus there is a choice of global maxima inside the top group on both sides, even in a tie. All cross inequalities are equalities, because any minimum across lists with one top and one tail value is the tail value. This proves simultaneous attainability in (1). For a single top index choose either of its two balanced halves, and delete that common index; the entire proof still applies even if the tail is empty.

Combining the filtration, diagonal congruences, and these splits yields an explicit algebra of the claimed size by (4). Since the proof bounds all commuting submodules, any commuting subset attaining this size over the finite ring equals its generated unital algebra. Computing the exponent needs only the multiplicities of the lengths and the integer arithmetic in (1); it does not enumerate residues or individual endomorphisms. Balanced splits and the congruence thresholds give a compact description of one extremizer. The claim is not an enumeration of all extremizers.

For a fixed finite \(R,M\), one may also read off the exponential growth base for all commuting ordered \(k\)-tuples and for their simultaneous \(\operatorname{Aut}_R(M)\)-orbits. They are \(\Theta_{R,M}(q^{Dk})\): a single maximum algebra gives the lower bound for tuples, division by the fixed group order gives the lower bound for orbits, and the finite union of powers of all commutative algebras of \(\mathcal E\) gives the upper bound. No sharp lower-order terms or mixed-type leading coefficient are claimed here.

## 6. Fixed-matrix exact dimensions and the d-regular conjecture

Fix a field \(F\) (not necessarily finite or algebraically closed) and an \(N\)-dimensional \(F\)-vector space on which \(t\) acts by \(T\). The centralizer consists exactly of the module endomorphisms over \(F[t]\). By the elementary divisor decomposition, the module is the direct sum of the \(f\)-primary modules
\(\bigoplus_i F[t]/(f^{e_{f,i}})\), one such module for each distinct monic irreducible \(f\). Between distinct primary parts every module homomorphism is zero: a suitable power of the source \(f\) annihilates the source and acts invertibly on the target. For a fixed \(f\), take \(R_f=F[t]/(f^{\max_i e_{f,i}})\) in (1); its composition factors all have \(F\)-dimension \(\deg(f)\).

Any commutative \(F\)-subalgebra containing \(T\) is in that centralizer and is stable under multiplication by \(F[T]\). In each primary projection its image is consequently an \(R_f\)-subalgebra: multiplication by \(g(t)\bmod f^{\max e_{f,i}}\) is induced by algebra multiplication by \(g(T)\). Its dimension is at most the sum of the respective maximum dimensions. To attain the sum, take the product of the attaining algebras from (1), one for each \(f\). The scalar actions of \(R_f\) are all in its diagonal part, so this product contains the actual specified \(T\), not just some matrix of the same block counts. This proves (9) over the original field, without relying on descent. Equivalence of the two descriptions of \(d\)-regular follows from base changing the elementary divisors: each \(F[t]/(f^e)\) turns into one cyclic Jordan block for each distinct root of \(f\), of size \(e\) times that root's multiplicity in \(f\). This remains true for inseparable \(f\).

At each level of a split, abbreviate \(p=|\{v_i\ge\ell\}|\) and \(q'=|\{u_i\ge\ell\}|\), avoiding reuse of the residue order notation. The contribution to (5) above the total length is \((p-1)_+(q'-1)_+\), with \(0\le p,q'\le d\). Put \(z=p+q'\). For \(z>0\),
\[
 \frac{(p-1)_+(q'-1)_+}{p+q'}\le\frac{(d-1)^2}{2d}.              \tag{12}
\]
For \(p,q'\ge1\) the ratio is nondecreasing in both arguments and is strictly increasing in one when the other exceeds one. The zero cases are immediate. The sum of the level costs \(z\) is precisely \(\sum_i (v_i+u_i)\), the sum of the cyclic lengths. For (9) repeat each level \(\deg(f)\) times, as dictated by the residue degrees. Summing (12) over these levels yields (10), the proposed inequality. If \(d=1\), every primary is cyclic and the polynomial algebra \(F[T]\) itself has dimension \(N\). For \(d\ge2\), equality in (12) at a level with positive \(z\) requires \(p=q'=d\). Thus equality in the best possible bound (10) for a specified \(T\) occurs exactly when each nonzero primary part has \(d\) cyclic blocks of the same positive even length (the length may depend on \(f\)). Necessity follows by taking a maximizing split in (9); conversely all-half splits have the required level counts. Over \(\mathbb C\) this is the statement that each eigenvalue has \(d\) equal even Jordan blocks, with no identification of lengths across eigenvalues. In particular for \(d=2\) it recovers the sharp coefficient \(5/4\); a single nilpotent primary with \(d\) equal \(2h\)-blocks attains (10) for \(N=2dh\).

We now prove the exact improvement (11) for all matrix dimensions. For each level with fixed integer budget \(z=p+q'\in[0,2d]\), the contribution is at most
\[
             g(z)=\left\lfloor \frac{(z-2)_+^2}{4}\right\rfloor .
\]
For \(z\ge2\) equality is possible by balancing \(p,q'\) as evenly as possible; for \(z<2\) the contribution is zero. The successive differences \(g(z)-g(z-1)\) are nondecreasing on the nonnegative integers (after the initial zero differences they run through \(1,1,2,2,\ldots\)). Hence among any finite collection of such costs summing to \(N\), the largest reward bound is obtained by using as many full costs \(2d\) as possible and at most one partial cost. Indeed for \(1\le a\le b<2d\), moving one unit from \(a\) to \(b\) does not decrease the reward; iterate, noting that the sum of the squared costs strictly increases at each step and is bounded. Since \(g(2d)=(d-1)^2\), this proves the upper bound in (11), including nonsplit primary degrees by the above repetition.

It remains to realize the abstract level budget by genuine block lengths. Start with \(d\) slots with \(v_i=u_i=h\). Choose two sets of slots of sizes \(\lfloor r/2\rfloor,\lceil r/2\rceil\) (allow overlap), and in the respective lists increase their values by one. The resulting cyclic lengths \(e_i=v_i+u_i\) add to \(2dh+r=N\); discard any zero lengths. Take \(T\) nilpotent with precisely the remaining lengths, and use the attaining algebra for this specified split (4). All \(h\) full layers have \(p=q'=d\), followed just by the partial level with balanced sizes, so the dimension is \(L(N,d)\), and the algebra contains multiplication by \(t\). If \(h=0\) and \(d\le N\), choose the two partial sets with union all slots (their sizes sum to \(N\ge d\) and each is at most \(d\)); then no zero length is discarded and \(T\) has exactly \(d\) blocks. This also covers \(N=1\), and for \(d=1\) no extra reward occurs. In particular when \(d=2\), (11) is \(\lfloor5N/4\rfloor\) in every dimension.

The original book explicitly addressed the unrestricted number of commuting generators with a regularity condition on one member, not the distinct Gerstenhaber problem about exactly three generators. Nothing here assumes or claims a new result for that different problem.
