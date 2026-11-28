# Maximal commuting matrix algebras over finite chain rings

## 1. Setting and results

Let \(R\) be a finite commutative chain ring with identity, maximal ideal \((\pi)\), length \(e\ge2\), residue field \(F=\mathbb F_q\), and let \(M=M_n(R)\), \(n\ge2\). Thus \(\pi^e=0\) and \(\pi^{e-1}\ne0\). All subalgebras in this note are unital \(R\)-subalgebras of \(M\), unless the base field is specified. We use \(R I\) for the scalar matrices and \(G=\operatorname{GL}_n(R)\). For unital \(R\)-submodules, size is a power of \(q\). Write
\[
 d_{\rm Sch}(n)=\lfloor n^2/4\rfloor+1,\qquad
 h=\lfloor e/2\rfloor,\qquad
 D=h(n^2+1)+(e\bmod 2)d_{\rm Sch}(n),\qquad
 \Delta=2n-3.
\]

**Extremal size.** The largest size of a pairwise commuting subset of \(M\) is \(q^D\). Every subset of this size is an algebra. If \(e=2h\), the unique maximum algebra is
\[
 B=R I+\pi^h M .
 \tag{1}
\]
If \(e=2h+1\), maximum algebras correspond one-to-one to maximum-dimensional commutative \(F\)-subalgebras \(S\subseteq M_n(F)\); the corresponding algebra is \(R I+\pi^h\widetilde S+\pi^{h+1}M\), where a tilde denotes a choice of representatives modulo \(\pi\). The expression is independent of the choice. The largest abelian subgroups in \(G\) are exactly the groups of units of the maximum algebras, of order \((q-1)q^{D-1}\).

**Sharp outer gap in even length.** If \(e=2h\), the largest commuting \(R\)-submodule containing \(I\) but not contained in \(B\) has size \(q^{D-\Delta}\). In particular this is not a claim about the second-largest size of all subalgebras: proper subalgebras inside \(B\) are allowed to be larger. Write \(D'=D-\Delta\). Every outer algebra of size \(q^{D'}\) has the form
\[
 A=R I+R(\pi^{h-1} g)+\pi^h\widetilde{C(S)}+\pi^{h+1}M,\qquad
 S=F I+F\bar g,
 \tag{2}
\]
where \(\bar g\) is nonscalar and has the largest possible nonscalar centralizer dimension \(n^2-2n+2\) in \(M_n(F)\). A bar denotes reduction modulo \(\pi\). For a fixed \(S\) and a fixed selected \(\bar g\in S\setminus F I\), the different algebras in (2) are indexed by an affine copy of \(M_n(F)/C(S)\). There are \(q^{2n-2}\) of them. They are all self-centralizing in \(M\).

**Length of the tuple.** Let \(c_k\) count simultaneous \(G\)-conjugacy classes of *ordered* pairwise commuting matrix \(k\)-tuples, not necessarily invertible. With \(R,n\) fixed, \(c_k\) is a finite linear combination of \(q^{ak}\), \(a\) nonnegative integer, without polynomial factors in \(k\). In odd length,
\[
 c_k=\frac{\nu_n(q)(q-1)q^{D-1}}{|G|}\,q^{Dk}
            +O_{R,n}\!\bigl(q^{(D-1)k}\bigr),
 \tag{3}
\]
where \(\nu_n(q)\) counts the actual, not just conjugacy classes of, Schur-maximum algebras in \(M_n(F)\). An explicit formula for \(\nu_n\) is in Section 6. In even length the first two terms are
\[
 c_k=\frac{(q-1)q^{D-1}}{|G|}\,q^{Dk}
          +\beta\, q^{D'k}
          +O_{R,n}\!\bigl(q^{(D'-1)k}\bigr),
 \tag{4}
\]
with positive \(\beta\) explicitly given in (12). Thus there really is a missing interval of exponent bases above the second term when \(n\ge3\). No joint asymptotics in \(q,e,n,k\) are asserted.

## 2. A field centralizer tradeoff

For a field \(F\) of any characteristic, write \(M_F=M_n(F)\). If \(V\subseteq M_F\) is a pairwise commuting linear subspace with \(F I\subsetneq V\), then
\[
 \dim V+\dim C(V)\le n^2-2n+4.                        \tag{5}
\]
Equality requires \(\dim V=2\); in that case it holds precisely when a nonscalar generator has centralizer dimension \(n^2-2n+2\). This statement is about commuting subspaces, with no assumption that they are multiplicatively closed or that \(F\) has large cardinality.

To prove it, conjugate by the diagonal one-parameter matrix with entries \(t^{2^i}\), for \(i=0,\ldots,n-1\), over \(F(t)\). Its action on the off-diagonal matrix units has pairwise distinct nonzero weights \(2^i-2^j\), and the diagonal space has weight zero. A basis adapted to this weight filtration gives, after rescaling each basis vector by the inverse of its lowest power of \(t\), polynomial vectors with linearly independent initial forms. At \(t=0\) these span a space
\[
 V_0=D_0\ \oplus\ \langle E_{ij}:(i,j)\in\mathcal S\rangle,
\]
where \(D_0\) is diagonal. To see independence, choose successive bases in the quotients of the intersections of \(V\) with the spans of each weight and higher weights; the initial forms of those quotients are independent within their weight spaces. The sum of their dimensions is \(\dim V\). The fixed vector \(I\) remains in \(V_0\). Pairwise commutativity persists on specialization, and \(\dim C(V)\le\dim C(V_0)\), since the defining commutator equations for the new basis give a polynomial matrix whose rank cannot increase at \(t=0\). Working with a formal indeterminate makes the argument valid even over \(\mathbb F_2\).

The trace pairing is nondegenerate on \(M_F\) over every field. The orthogonal complement of the span \([M_F,V_0]\) of all commutators is \(C(V_0)\), by cyclicity of trace. It suffices to show
\[
 \dim[M_F,V_0]-\dim V_0+1\ \ge\ 2n-3                  \tag{6}
\]
and to restrict its equality case.

Suppose first \(\dim D_0\ge2\). The diagonal entries partition the coordinate indices into \(r\ge2\) classes: indices are equivalent if every member of \(D_0\) has equal entries there. Let their positive sizes be \(n_1,\ldots,n_r\). Then \(\dim D_0\le r\). Commutativity forces every \((i,j)\) in \(\mathcal S\) to be internal to a class, whereas the commutators with \(D_0\) include every matrix unit between distinct classes. Commutators with diagonal matrix units additionally include every unit in \(\mathcal S\); if \(\mathcal S\ne\varnothing\), they include a nonzero diagonal direction via \([E_{ji},E_{ij}]\). Hence the left side of (6) is at least
\[
 2\sum_{a<b} n_a n_b-(r-1)+\mathbf1_{\mathcal S\ne\varnothing}.
\]
For fixed \(r\) the sum is minimized at \(n-r+1,1,\ldots,1\), by maximizing \(\sum n_a^2\). Its doubled value minus \(r-1\) is then \((r-1)(2n-r-1)\). This equals \(2n-3\) at \(r=2\) and strictly increases up to \(r=n\). Thus equality could only have \(r=2\), \(\dim D_0=2\), and \(\mathcal S=\varnothing\), which yields \(\dim V=2\).

Now \(\dim D_0=1\), so \(D_0=F I\) and \(\mathcal S\) is nonempty. No distinct matrix units in \(\mathcal S\) can have composable directed indices; a two-cycle would also give a nonzero diagonal commutator. Thus the used rows and used columns form disjoint sets \(P,Q\) with sizes \(a,b\ge1\), \(t=a+b\le n\), and \(|\mathcal S|\le ab\). The commutator space includes the off-diagonal part of every used row and column: bracket \(E_{ij}\) with the \(E_{jl}\) or \(E_{li}\) in the full matrix algebra to obtain those units. There are \(t(n-1)-ab\) distinct such units. It also contains \(t-c\) independent diagonal differences, where \(c\) is the number of components of the underlying undirected graph on \(P\cup Q\) with edge set \(\mathcal S\). The diagonal rank follows by using a spanning tree in each component; the incidence vectors of tree edges are independent also in characteristic two. Thus the left side of (6) is at least
\[
 t(n-1)-2ab+(t-c).
\]
For \(t=2\) this is \(2n-3\) and the space has dimension two. For \(3\le t\le n\), \(t-c\ge2\) and \(2ab\le t^2/2\), so this is at least \(t(n-1)-t^2/2+2\). The latter concave expression is strictly above \(2n-3\) at \(t=3\) and at \(t=n\): the excesses are \(n-\tfrac52\) and \(\tfrac12((n-3)^2+1)\). This proves (5) and its necessary dimension condition.

For clarity, the largest nonscalar centralizer dimension used above follows directly from Jordan form over an algebraic closure. For each eigenvalue and each column of its Jordan partition, let the column size be \(s_i\). The sum of squares of all these positive sizes is \(\dim C(g)\): between two chains the intertwiner space has dimension the smaller chain length, and different eigenvalues do not couple. The sizes sum to \(n\); for nonscalar \(g\) at least two are positive. The maximum of the sum of squares is \((n-1)^2+1\), with equality precisely when the sizes are \(n-1,1\). For \(F=\mathbb F_q\) and \(n\ge3\), this says up to scalar shift and scaling that the generator is either a nonzero rank-one square-zero matrix or a rank-one idempotent: two distinct eigenvalues have distinct multiplicities \(1,n-1\), and therefore cannot be permuted by Frobenius; the single eigenvalue in the other case also lies in \(F\). For \(n=2\) all nonscalar matrices have that centralizer dimension, and the distinct-eigenvalue case can be nonsplit. Each option yields equality of (5) for its two-dimensional span with \(I\), in all residue characteristics.

## 3. Passing through all chain layers

A commuting subset can be enlarged to the \(R\)-linear span of it and \(I\), still pairwise commuting, and then to its generated commutative algebra. It is enough to consider pairwise commuting \(R\)-submodules \(A\) containing \(I\). Use the filtration induced from the ambient ring:
\[
 L_i=(A\cap\pi^iM+\pi^{i+1}M)/\pi^{i+1}M
          \ \subseteq\ M_n(F),\qquad 0\le i<e .
 \tag{7}
\]
The ambient layer is identified by dividing out \(\pi^i\) and reducing modulo \(\pi\). This is well defined because in a chain ring a nonzero element is a unit times a power of \(\pi\); annihilation of \(\pi^i\) is exactly \((\pi^{e-i})\). Multiplication by \(\pi\) yields inclusions \(L_i\subseteq L_{i+1}\) under the identifications. Each contains \(F I\), and \(|A|=q^{\sum_i\dim L_i}\). If \(i+j<e\) then \([L_i,L_j]=0\) by taking leading terms of a zero commutator.

Pair each layer \(i<h\) with \(e-1-i\). The smaller layer is itself commutative. If it is scalar, this pair contributes at most \(1+n^2\); equality requires the larger layer to be the full matrix space. If it is nonscalar, (5) gives a contribution at most \(n^2-2n+4=(n^2+1)-\Delta\). In odd length the unpaired layer \(h\) is commutative and contributes at most \(d_{\rm Sch}(n)\), by Schur–Jacobson. This field bound also applies to subspaces: extend one to its generated commutative algebra. The total bound is exactly \(D\), attained by the displayed examples, since in odd length the only nonvacuous interactions of nonscalar layers are the two middle factors at orders \(h,h\), which commute in the residue field.

At equality all paired smaller layers are scalar, all paired larger layers full, and the middle one (if present) is Schur-maximum. In any consecutive bottom interval of scalar layers, successively subtract actual scalar matrices to show that all elements are scalar modulo the power immediately above that interval. Every consecutive terminal interval of full layers implies containment of the entire ambient corresponding terminal ideal, by size in (7), or by successively lifting residues. These facts identify the algebra at equality exactly as (1) or the stated odd-length form; the odd middle maximal subspace is an algebra by maximality in the field. If a commuting subset has the maximal size, its generated algebra is the same size and hence it was already that algebra.

All maximum algebras reduce to the scalar field modulo \(\pi\), since \(h\ge1\). Their unit groups have size \((q-1)q^{D-1}\). A matrix in a unital \(R\)-subalgebra is a unit there precisely when it is invertible in the ambient matrix algebra: one implication is immediate and for the other use its inverse as a positive power of itself in the finite group \(G\). An abelian subgroup is contained in the unit group of the commutative algebra it generates with \(R I\). A smaller algebra has at most \(q^{D-1}-1\) units, strictly fewer than the stated maximum. This proves the assertion about largest abelian subgroups, including \(q=2\).

## 4. The even-length gap and the lift count

Let \(e=2h\). A submodule is outside \(B\) if and only if some \(L_i\), \(i<h\), is nonscalar. This follows from successive scalar subtraction in one direction, and is immediate in the other. Hence any outer submodule loses at least \(\Delta\) from the paired bound. Exact loss \(\Delta\) allows precisely one nonscalar lower layer, since \(\Delta\ge1\). Nesting of the layers forces it to be \(L_{h-1}\). At equality the tradeoff (5) forces \(L_{h-1}=S=F I+F\bar g\) with the indicated generator, and the paired \(L_h=C(S)\) must be full within that centralizer. Layers below \(h-1\) are scalar; those above \(h\) are full. As in Section 3, the submodule contains \(\pi^{h+1}M\) and is determined by the choices at the two undecided layers. The \(h\)-th layer has fixed preimage modulo \(\pi^{h+1}\). Selecting a lift of \(\pi^{h-1}\bar g\) in the \((h-1)\)-st layer gives exactly (2).

Conversely, the module in (2) is pairwise commuting. The new order-\(h-1\) generator commutes with itself and with the scalars. Its bracket with \(\pi^h\widetilde{C(S)}\) has order at least \(2h\), because the leading bracket vanishes; brackets with \(\pi^{h+1}M\) vanish automatically. Brackets between two terms of order at least \(h\) also vanish. Its cardinality is \(q^{D'}\) by (7), and it is outside \(B\), so adjoining products cannot grow it: the generated algebra would be an outer commuting submodule of bigger cardinality. This argument works also at \(h=1\) without any coefficient-field embedding into \(R\). The same reasoning after adjoining any matrix commuting with all of \(A\) gives \(C_M(A)=A\).

Fix \(S\) and a particular \(\bar g\) as above. All choices of the order-\(h-1\) generator with that prescribed leading term differ, modulo \(\pi^{h+1}M\), by \(\pi^h X\) for \(\bar X\in M_n(F)\). The resulting submodule is the same exactly when this difference lies in its fixed order-\(h\) layer, that is, when \(\bar X\in C(S)\). There is no additional quotient by scaling the generator: comparing two generators with the *same* fixed leading term reduces to their difference in that layer, and different choices of \(\bar g\) within its nonscalar line modulo \(F I\) give the same collection. This proves the precise count \(q^{2n-2}\) per \(S\).

For the explicit constants define \(N_{\rm nil},N_{\rm split},N_{\rm irr}\) to be the numbers of these field algebras \(S\) of the three types in Section 2 (the irreducible type occurs only for \(n=2\)). Let \(u_{\rm nil},u_{\rm split},u_{\rm irr}\) denote their unit counts. With \(L_d=(q^d-1)/(q-1)\) the number of lines in \(F^d\), the data are
\[
\begin{array}{c|c|c|c}
\text{type}&N\ (n\ge3)&N\ (n=2)&u\\ \hline
\text{rank-one nilpotent}&L_n L_{n-1}&q+1&q(q-1)\\
\text{split semisimple}&L_n q^{n-1}&q(q+1)/2&(q-1)^2\\
\text{irreducible}&0&q(q-1)/2&q^2-1
\end{array}                                                           \tag{8}
\]
Here a rank-one square-zero line is determined by its image line inside its kernel hyperplane, and all generators of that line give the same algebra together with \(I\). A split algebra is determined by its two eigenspaces as a decomposition of \(F^n\). For \(n\ge3\) the line is distinguished by dimension and has \(q^{n-1}\) complementary hyperplanes; for \(n=2\) there is an unordered pair of complementary lines. An embedded quadratic field acts on its two-dimensional regular module. All embeddings are conjugate, and its normalizer is the semilinear group of that one-dimensional field space, of order \(2(q^2-1)\). Division of \(|\operatorname{GL}_2(F)|\) gives the last count. The unit counts are immediate in the dual-numbers, split two-field and quadratic-field cases. In particular the three types cover \(n=2\), including residue characteristic two.

## 5. From extremal algebras to two orbit-counting exponents

The number of units in \(G\) is
\[
 |G|=q^{(e-1)n^2}\prod_{i=0}^{n-1}(q^n-q^i).
 \tag{9}
\]
Indeed reduction onto \(\operatorname{GL}_n(F)\) is surjective and each matrix there has \(q^{(e-1)n^2}\) lifts, all invertible. Burnside's lemma gives the average, over \(x\in G\), of the number of pairwise commuting tuples whose entries lie in \(C_M(x)\). For each fixed \(x\) this set is the union, over all commutative algebras \(A\subseteq M\), of \((A\cap C_M(x))^k\). A pairwise commuting tuple generates a commutative algebra with \(I\), so this finite union is exact. Inclusion–exclusion represents its cardinality as a finite integer linear combination of \(q^{ak}\), since every intersection is an \(R\)-submodule. Averaging proves the finite-spectrum statement. This formula is an application of ordinary finite union counting and Burnside, not a new rationality principle.

Distinct maximum-size algebras have intersection of size at most \(q^{D-1}\), and all lower-size algebras are bounded by that size. A maximum-size algebra \(A\) is self-centralizing (adjoining a commuting matrix otherwise increases its cardinality). Thus its term \(q^{Dk}\) occurs precisely for the \(x\in A^\times\), while \(A\cap C_M(x)\) otherwise has size at most \(q^{D-1}\). This gives the first-term formula for both parities, including (3).

For the stronger estimate in even length, first count the tuples entirely in \(B\). The centralizer of \(B\) is \(B\) itself; one may also see this by requiring each entry of \(C_M(B)\) to be a scalar modulo \(\pi^h\). Hence the leading contribution from \(B^k\) is \(|B^\times|q^{Dk}/|G|\). We must rule out any additional term of order \(q^{D'k}\) or larger from the other fixed-point sets *within* \(B^k\). If \(x\notin B^\times\), its image in \(M_n(R/(\pi^h))\) is nonscalar. Let \(j<h\) be the first nonscalar level: subtract a scalar and write \(x=aI+\pi^j y\) with \(\bar y\) nonscalar. An element of the form \(bI+\pi^h z\) commutes with \(x\) exactly when
\[
 [y,z]=0\bmod\pi^{h-j}.
\]
In particular \(\bar z\in C(\bar y)\), which costs at least \(2n-2\) dimensions in the first residual layer. The parametrization of \(B\) by \(b\in R\) and \(z\bmod\pi^h\) has a constant redundancy coming from the scalar copies in \(\pi^hM\), both before and after imposing the congruence; alternatively this is a codimension on the ambient \(\pi^hM\) containing all scalar directions. Consequently
\[
 |C_B(x)|\le q^{D-(2n-2)}=q^{D'-1}.                 \tag{10}
\]

Outside \(B^k\), every tuple belongs to a size-\(q^{D'}\) outer algebra in (2) or generates an algebra of size at most \(q^{D'-1}\). The number of algebras involved is finite and independent of \(k\). Distinct size-\(q^{D'}\) outer algebras intersect in at most \(q^{D'-1}\) matrices; their intersections with \(B\) have the same bound because none is contained in \(B\). Thus removing \(B^k\) and these overlaps costs at most \(O_{R,n}(q^{(D'-1)k})\), also inside any fixed set for \(x\in G\). Each outer algebra is self-centralizing, so it contributes \(q^{D'k}\) precisely for the \(x\) in its unit group. The coefficient of this term is therefore
\[
 \beta=|G|^{-1}\sum_{A\ \text{outer of size }q^{D'}}|A^\times|.             \tag{11}
\]
If \(h\ge2\) the reduction of all such \(A\) is scalar; if \(h=1\), its reduction is precisely \(S\) and its reduction kernel has size \(q^{D'-2}\). Inserting the lift count and (8) gives
\[
 \beta=\frac{q^{2n-2}}{|G|}
    \begin{cases}
      q^{D'-2}\displaystyle\sum_{\rm types}N\,u,& h=1,\\[3pt]
      (q-1)q^{D'-1}\displaystyle\sum_{\rm types}N,& h\ge2 .
    \end{cases}                                                       \tag{12}
\]
This is positive. The separation between (10) and (11) proves that (4) really gives the second-largest nonzero exponential base in the exact finite spectrum, without an assumption that every smaller commuting algebra is already embedded in one of these top two families.

## 6. The odd-length leading coefficient as a closed formula

For \(n\ge4\), the classification of field extremizers in Jacobson's Theorem 3 applies to the finite field \(F\), which is perfect in characteristic two as well. A maximal algebra is \(F I+J_W\), where \(J_W\) is the space of all maps with image in \(W\) and annihilating \(W\), and \(\dim W\) is \(\lfloor n/2\rfloor\) or \(\lceil n/2\rceil\). These two options count only once when equal. The subspace \(W\) is recoverable from \(J_W\) as its total image (or common kernel), and \(J_W\) is the radical of the algebra. Thus
\[
 \nu_n(q)=
 \sum_{d\in\{\lfloor n/2\rfloor,\lceil n/2\rceil\}}
          {n\brack d}_q \quad(n\ge4).
\]
Here \({n\brack d}_q\) is the number of \(d\)-planes in \(F^n\). For \(n=2\), every two-dimensional subspace containing \(I\) is a commutative algebra (one nonscalar generator and \(I\), with the quadratic relation), so \(\nu_2(q)=q^2+q+1\).

For \(n=3\) the largest dimension is three. Any three-dimensional commutative \(F\)-algebra is a product of local factors. The possible dimension-three local factors are a cubic field, \(F[T]/T^3\), and \(F+J\) with \(J^2=0\) and \(\dim J=2\). Indeed if the residue degree is \(>1\), it divides the dimension (each composition factor is that field), so it is three and there is no radical. If it is one, the constants split off, the radical has dimension two, and if its square is nonzero then its square has dimension one and its cube is zero. A generator modulo the square then has nonzero square, giving \(F[T]/T^3\). The decomposable cases are exactly \(F_{q^2}\times F\), \(F^3\), and \(F[T]/T^2\times F\), by the analogous dimension-two local possibilities. This list does not assume that a product of copies of \(F\) can be generated by one element when \(q=2\).

Every listed factor except the two-dimensional-radical square-zero case is separately monogenic. In a faithful three-dimensional representation of the product, each factor's idempotent acts on its own nonzero summand, of dimension at least that factor's dimension (a generator's minimal polynomial has that degree). Equality in all summands follows by summing. The representation is thus regular, since a linear operator with minimal polynomial degree equal to the space dimension is cyclic. Regular embeddings of each of these five algebras are conjugate and have normalizer of size \(|A^\times||\operatorname{Aut}_F(A)|\): the centralizer acts by multiplication, and all algebra automorphisms act by linear conjugation in the regular representation. The size data, respectively, are
\[
\begin{array}{c|r|r}
A&|A^\times|&|\operatorname{Aut}_F(A)|\\\hline
F_{q^3}&q^3-1&3\\
F_{q^2}\times F&(q^2-1)(q-1)&2\\
F^3&(q-1)^3&6\\
F[T]/T^2\times F&q(q-1)^2&q-1\\
F[T]/T^3&q^2(q-1)&q(q-1)
\end{array}
\]
For the remaining square-zero algebra, the sum of radical images \(W\) is contained in the common kernel \(K\), and \(J\) embeds in \(\operatorname{Hom}(F^3/K,W)\). The condition \(\dim J=2\) leaves only \(\dim W=\dim K=1\) or \(2\), and \(J\) is all such maps. These contribute \(2(q^2+q+1)\) copies. Hence
\[
 \nu_3(q)=2(q^2+q+1)+
   |\operatorname{GL}_3(F)|\sum_{\text{five table rows}}
           (|A^\times||\operatorname{Aut}_F(A)|)^{-1}.
\]
This completes (3) with an explicit coefficient in every dimension.

For example, when \(n=2\) and \(R=\mathbb Z/4\mathbb Z\) or \(F_2[T]/T^2\), (4) is
\(c_k=\tfrac16 32^k+2\cdot16^k+O(8^k)\).
When \(n=3\) and \(R\) is either of those rings, \(D=10\), \(D'=7\), and the second coefficient is \(5/12\). In particular the exponent gap and its coefficient need not be inferred from small \(k\) or from one chosen characteristic lift of the residue field.
