# Integer square roots of split simple matrices: two exact complexity boundaries

All matrices in this note use ordinary addition and multiplication, not the Boolean semiring. An integer square root of an integer matrix \(A\) is an arbitrary **signed** matrix \(B\in M_n(\mathbb Z)\) satisfying \(B^2=A\). No entrywise-nonnegative, stochastic, symmetry, definiteness, or norm restriction is imposed on \(B\).

## 1. Statements

Call an integer upper-triangular matrix **split square-simple** if its diagonal entries are positive pairwise distinct integer squares. For such an \(A\), let \(b_i>0\) be the positive square root of diagonal entry \(i\), \(\lambda_i=b_i^2\), and let
\[
 E_i=\prod_{\ell\ne i}(A-\lambda_\ell I)\bigg/\prod_{\ell\ne i}(\lambda_i-\lambda_\ell),
 \qquad T_i=b_iE_i.
\]
Define its **effective sign arity** as
\[
 a(A)=\max_{u,v}\#\{i:(T_i)_{uv}\notin\mathbb Z\}.
\]
A summand with integral coefficient cannot affect the integrality of its entry, regardless of its sign. This arity is a property of spectral-projector coefficients, not by definition a bound on the number of nonzero entries in a row of \(A\).

**Theorem.** There are exactly \(2^n\) rational square roots of every split square-simple \(A\). They are exactly the \(2^n\) complex square roots, and any one is exactly recoverable in deterministic polynomial bit time from its \(n\) spectral signs. For the subset of integer square roots:

1. If \(a(A)\le 3\), existence, exact counting, and lexicographic rank and unrank of the sign words are deterministic polynomial bit-time problems.
2. Fix any integer \(h\ge1\) and impose the promise that **every** rational square root has entries in \(\frac1h\mathbb Z\). That promise is efficiently recognizable (also for binary input \(h\)). For \(h=1,2\), existence, counting, rank and unrank are polynomial bit time without a bound on \(a(A)\).
3. For **each fixed \(h\ge3\)**, deciding existence on that denominator promise, even simultaneously with \(a(A)\le4\), is strongly NP-complete. Counting is #P-complete under polynomial-time metric reductions. Hard inputs can also be required entrywise nonnegative, with strictly increasing diagonal, at most four nonzero off-diagonal entries per row, no three-edge path in the directed off-diagonal support graph, and max entry at most \(K_h n^2\) for a fixed explicit constant \(K_h\). In particular, \(K_4=18496\) is valid for the quarter-integral case.

The decision and counting claims can be read as claims about total problems: reject inputs outside the specified, polynomial-time recognizable restriction, and assign zero counts there. A metric reduction of a counting function \(f\) to \(g\) consists of a polynomial-time transformation \(x\mapsto I(x)\) and polynomial-time postprocessing of \(x,g(I(x))\), not equality of witness counts. The hard construction gives the precise multiplicity and also a parsimoniously #P-complete normalized version after fixing specified diagonal signs.

## 2. Spectral signs and effective arithmetic

The distinct rational eigenvalues of \(A\) give a basis of one-dimensional rational eigenspaces: for example, each nonzero kernel of \(A-\lambda_i I\) has a rational basis, and the distinct eigenvectors are independent. The polynomials defining \(E_i\) are identity on eigenspace \(i\) and zero on the others. Every complex root commutes with \(A\) because \(BA=B^3=AB\); it therefore acts as a scalar on each such line, and that scalar has exactly two possibilities, \(\pm b_i\). Consequently
\[
 B_{\epsilon}=\sum_i\epsilon_iT_i,\qquad \epsilon\in\{-1,1\}^n.                 \tag{1}
\]
All these matrices are rational and upper triangular; their diagonals are \(\epsilon_i b_i\). Different sign words give different matrices.

Projector formulas have polynomial bit complexity. For example, let \(U=\max(2,\max|A_{uv}|,\max|\lambda_i|)\). The entries of a product of \(k\le n\) of the integer numerators are bounded in absolute value by \((2nU)^k\), while the denominator products are bounded by \((2U)^n\). This yields polynomial bit sizes during product and sum evaluation, including a common denominator for up to \(n\) coefficients in a row. An integer square-root test on each diagonal is polynomial, and all graph/numeric restrictions in the theorem are decidable by direct finite checks. The promise on denominators will be checked below. For a valid \(A\), branch nondeterministically on exactly \(n\) sign bits and accept if (1) is integral. This is a #P machine counting each integer root once, and its decision counterpart proves NP membership. It says nothing about finiteness or NP membership for arbitrary unsplit or repeated spectra.

## 3. Polynomial-time arms

### 3.1. At most three effective signs per entry

For each entry, discard integral summands, choose a positive common denominator \(D\) for the remaining coefficients, and reduce the resulting numerators modulo \(D\). The condition is of the form
\[
 \sum_{i\in I} c_i\epsilon_i=0\quad\hbox{in }\mathbb Z/D\mathbb Z,\qquad |I|\le3.       \tag{2}
\]
If \(I\) is empty the condition is vacuous. Otherwise (2) is invariant under global sign reversal of the signs in \(I\). Write \(\epsilon_i=(-1)^{x_i}\), \(x_i\in\mathbb F_2\); fix one \(i_\ast\in I\), set \(y_i=x_i+x_{i_\ast}\) for the other indices, and evaluate (2) with \(x_{i_\ast}=0\), which is possible by that invariance. The relation in \(y\) has at most two Boolean coordinates. In dimension zero or one its allowed set is empty or affine. In dimension two the four values of the left side (counted with labels even if equal) obey
\[
 f(0,0)+f(1,1)=f(0,1)+f(1,0)
\]
in the additive group of the congruence. If any three labels have value zero, so does the fourth. Every subset of a two-dimensional Boolean cube of size \(0,1,2,4\) is empty or affine; in the two-point case its direction is the difference of the two distinct points. Thus (2) is encoded by an inconsistent equation or by affine equations in \(y\), and substituting \(y_i=x_i+x_{i_\ast}\) gives affine equations in the original \(n\) bits. Each local affine system can be obtained from at most four tests. Stacking the systems and using exact Gaussian elimination over \(\mathbb F_2\) gives the decision and the count.

In particular, if the union of all off-diagonal paths from \(u\) to \(v\) has at most one strict intermediate vertex for each pair \(u<v\), then \(a(A)\le3\). To see this, a product of the upper-triangular factors in a projector numerator can move on an off-diagonal path and stay at each visited diagonal index. If \(i\) lies on no directed path from \(u\) to \(v\), the factor \(A-\lambda_i I\) is needed to prove a zero contribution. One way to isolate it is to restrict to the upper-triangular principal submatrix on indices lying on paths from \(u\) to \(v\), including the endpoints; restricting any polynomial in \(A\) in the \((u,v)\) entry makes no difference, since each product term visits only those indices. For \(i\) outside that submatrix, the projector numerator includes all its distinct diagonal roots and kills it by Cayley–Hamilton. If there is no path there is no off-diagonal contribution at all. The claimed graph condition thus leaves at most three potentially nonzero \(T_i\) coefficients per entry. This is a sufficient graph condition, not a claimed classification in terms of row sparsity alone.

### 3.2. Roots in the half-integer lattice

Let \(B_+=\sum_iT_i\), and write \(x_i=0\) for sign \(+1\), \(x_i=1\) otherwise. Then
\[
 B_x=B_+-\sum_i x_i\Delta_i,\qquad \Delta_i=2T_i.                             \tag{3}
\]
For any positive integer \(h\), all \(B_x\) are \(1/h\)-integral if and only if \(hB_+\) and all \(h\Delta_i\) are integer matrices. Necessity follows by taking the all-plus word and subtracting each single-flip root from it; sufficiency follows from (3). The test uses polynomial bit arithmetic even for binary \(h\).

For \(h=1\) every root is integral. For \(h=2\) each entry of (3) satisfies the integer condition exactly when
\[
 2(B_+)_{uv}-\sum_i x_i\,2(\Delta_i)_{uv}=0\pmod 2,
\]
a linear system over \(\mathbb F_2\) even if there are many effective signs in an entry. In every affine case above, either the count is zero, or it is \(2^{n-r}\), with \(r\) the rank of the system. To rank an admissible word or unrank a given index (starting at zero), evaluate the counts under successively specified prefixes by adding bit equality equations; subtract or accumulate the sizes of the zero-prefix blocks. At most \(2n+1\) count computations suffice, and counts have at most \(n+1\) bits. The matrix corresponding to a valid unrank operation is recovered by (1).

## 4. A depth-two nonnegative integral input construction

Fix an integer \(h\ge3\). Set \(M=h\) if \(h\) is odd, and \(M=2h\) otherwise. Thus \(M\) is either odd and at least three or even and at least eight. The source is monotone one-in-three satisfiability: every clause specifies three variable occurrences, and exactly one occurrence must be true. We use Schaefer for NP-completeness and Creignou–Hermann for the counting hardness (see UPSTREAM). Repeated occurrences cause no issue and are not required by the matrix part of the proof.

For completeness the monotone counting source is also parsimoniously hard by a short direct circuit encoding. Write \(E(a,b,c)\) for the monotone constraint \(a+b+c=1\) on bits. Introduce fixed bits with \(E(z_0,z_0,z_1)\), and express complements by \(E(x,\bar x,z_0)\). For an AND gate \(w=x\wedge y\), use \(E(w,u,\bar x), E(w,v,\bar y), E(u,v,t)\). The first two say \(x=w+u,\,y=w+v\); the last says \(u+v\le1\) and fixes \(t\). These give the claimed AND value and a unique extension in all four cases. NOT is the complement relation. Force the circuit output to be true by \(E(\mathrm{out},z_0,z_0)\). Thus each accepting input to a Boolean circuit has a unique assignment to the gate and auxiliary bits, while no other assignment satisfies all clauses. A polynomial-time verifier with fixed polynomial-length binary witnesses is simulated by a polynomial-size circuit, giving a parsimonious reduction from any #P function. The cited monotone counting hardness does not require our allowance of repeats; the direct encoding uses them for constants.

Let the formula have \(r\) clauses, \(m\) variables, and put \(n=r+m+1\). Index the \(n\) positions in the order \(j\) for clauses \(1\le j\le r\), then \(i\) for variables \(1\le i\le m\), then \(s\). In the formulas below \(i\) is named as a middle position, of integer index \(r+i\). Write \(C_{ji}\) for the number of occurrences of variable \(i\) in clause \(j\), so that \(C_{ji}\) are nonnegative integers of row sum three. Define
\[
 c_j=Mj,\qquad c_i=M(r+i)+1,\qquad c_s=2Mn+1,\qquad b_v=M c_v.
\]
These are positive and strictly increasing in the stated order. Put \(P=I+N\), where the only nonzero candidates in \(N\) are
\[
 N_{ji}=C_{ji}/M,\qquad N_{is}=1/M,\qquad N_{js}=1-1/M^2.
\]
The strict upper matrix \(N\) has \(N^3=0\), and \(P^{-1}=I-N+N^2\). Given a diagonal vector \(d\), write \(F(d)=P\,\operatorname{diag}(d)P^{-1}\). Direct multiplication gives, in addition to the unchanged diagonal, only the following possibly nonzero entries:
\[
 \begin{split}
 F(d)_{ji}&=C_{ji}(d_i-d_j)/M,\\
 F(d)_{is}&=(d_s-d_i)/M,\\
 F(d)_{js}&=(1-1/M^2)(d_s-d_j)+\sum_i C_{ji}(d_j-d_i)/M^2.                    \tag{4}
 \end{split}
\]
For example, in the third entry the contribution from \(\operatorname{diag}(d)N^2-N\operatorname{diag}(d)N\) is exactly the indicated sum. There is no further term because all three-edge products vanish. Output \(A=F((b_v^2)_v)\) using (4), without supplying \(P\) to the decision/counting algorithm.

For \(d_v=M^2c_v^2\) all terms are integral. The first two entries in (4) are nonnegative by the ordering; every \(A_{js}\) is positive when there is a clause. Indeed, writing \(H=\max_{v\ne s}c_v\), one has \(c_s>2H\), and
\[
 A_{js}
 =(M^2-1)(c_s^2-c_j^2)-\sum_i C_{ji}(c_i^2-c_j^2)
 > 3(M^2-1)H^2-3H^2>0 .
\]
If there is no clause, that check is unnecessary. Also \(A_{js}\le M^2c_s^2\), \(A_{ji}\le3M c_s^2\le M^2c_s^2\), and \(A_{is}\le M c_s^2\). So all entries including the diagonal are bounded by
\[
 M^2c_s^2 \le K_h n^2,\qquad K_h=[M(2M+1)]^2.                               \tag{5}
\]
The output is entrywise nonnegative with strictly increasing square diagonal. A clause row has at most three nonzero entries into middle positions and one into \(s\); a variable row has one; \(s\) has zero off-diagonal entries. The only possible directed paths run from clause through meaningfully incident variable to \(s\), or use subpaths or the direct clause-to-\(s\) edge. Their length is at most two. These properties also hold if there are isolated variables or no clauses.

By (1), the rational roots are exactly \(F((\epsilon_v b_v)_v)\). For \(d_v=\epsilon_vMc_v\) the first two entries in (4) are integral. For the last entry the only nontrivial denominator divides \(M\), and its residue, up to sign, is
\[
 \epsilon_s+\sum_i C_{ji}\epsilon_i \pmod M.                                 \tag{6}
\]
Indeed \(c_j\equiv0\), \(c_i\equiv c_s\equiv1\pmod M\), and after omitting the integer direct term \(d_s-d_j\) the numerator over \(M\) is
\[
 -(\epsilon_sc_s-\epsilon_j c_j)+\sum_i C_{ji}(\epsilon_jc_j-\epsilon_ic_i).
\]
In particular, the coefficients of clause signs are integral in all entries. The only possibly nonintegral spectral coefficients for \((j,s)\) concern the variable signs present in clause \(j\) and the end sign; therefore \(a(A)\le4\), since the other entries have no nonintegral coefficients. This assertion is about individual coefficients in (1) and does not rely on cancellation between signs.

The actual integer \(\epsilon_s+\sum_i C_{ji}\epsilon_i\) is even and in \([-4,4]\). If \(M\) is odd, its only possible multiple of \(M\) in this list is zero, including \(M=3\). If \(M\) is even, \(M\ge8\) gives the same conclusion. Independently, when \(M=h\), the root entries all have denominators dividing \(h\); when \(M=2h\), the numerator modulo \(M\) is even, so all root entries again have denominators dividing \(h\). Thus the promise is unconditional for the produced matrices, including unsatisfiable formulas. For \(h=4\) this is the half-versus-quarter boundary and (5) gives \(K_4=18496\).

Finally declare variable \(i\) true if \(\epsilon_i=\epsilon_s\). Then
\[
 \epsilon_s+\sum_i C_{ji}\epsilon_i
   =2\epsilon_s(\#\{\text{true occurrences in clause }j\}-1).
\]
It follows that integer roots correspond exactly to satisfying assignments, with arbitrary end sign and arbitrary \(r\) clause signs. Given those signs and the assignment all middle signs are determined. Hence for the output \(A_\Phi\),
\[
 \#\{B\in M_n(\mathbb Z):B^2=A_\Phi\}
       =2^{r+1}\,\#\{\text{satisfying assignments of }\Phi\}.                  \tag{7}
\]
The normalization requiring all the clause and end signs to be positive removes that factor bijectively, but is not part of the unnormalized problem. For the unnormalized problem division by \(2^{r+1}\) is polynomial-bit postprocessing, giving #P-hardness under metric reductions. A literal parsimonious reduction from unrestricted #SAT to the unnormalized count would in particular have to accommodate count one, whereas all nonzero roots occur in distinct pairs \(B,-B\). The NP reduction is many-one, and output remains polynomial-size even with unary-encoded entries by (5), which proves strong NP-hardness.

## 5. Boundaries and relationship to known results

The hardness pertains to **integrality** of an unrestricted-sign root. Entrywise nonnegativity of the *input* is not an output condition; the proof does not conclude hardness or ease for nonnegative integer roots, stochastic roots, \(B^\mathsf{T}B=A\), symmetric \(A\), roots over arbitrary rings, or unspecified input representations. The threshold \(3\) versus \(4\) is about \(a(A)\), not a theorem that every matrix with at most three off-diagonal nonzeros per row is tractable. The denominator threshold uses a fixed exact lattice one can check without enumerating roots.

Positive split simple spectrum makes the possible rational roots (1) elementary and explicit. The two tractable cases follow from different reasons: at most two projective signs per congruence and the parallelogram law, or a half-integer denominator making every integrality condition linear modulo two. The hard construction realizes a non-affine four-sign relation with only depth-two paths. For a clause with three distinct variables, fixing the end sign leaves exactly three valid middle sign triples, a non-affine relation even if auxiliary Boolean variables are allowed in a proposed affine encoding: projections of affine spaces are affine.

Classic matrix root classifications and integer-root characterizations, plus the earlier same sign encoding for a different *nonnegativity* condition, are credited in UPSTREAM.md; the contribution claimed here is specific to the integrality, arity and lattice conclusions in the theorem. There is no claim to a first use of spectral signs, one-in-three clauses, finite linear constraint solving, or an algorithm for integer factorization.
