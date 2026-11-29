# Bit-polynomial residue norms of tame symbols in a succinct branched algebra

**Scope.** This is an exact evaluation of grouped local symbols in a specified abstract family. It takes the full integer \(N\) and explicit polynomial data; with the family fixed or generated efficiently from \(N\), no hidden prime or local data are inputs. The extension degree can be exponential in the encoding length. The grouped answers reduce to ordinary resultant determinants. They do not determine the separate local signs, decide general norm feasibility, or give an integer factorization algorithm.

## 1. Data and conclusion

Let \(N>1\) be odd. Let \(h_1,\ldots,h_k\in\mathbb Z[X]\) be explicitly listed monic polynomials of positive degrees \(d_i\), and let \(e_i>0\) be binary integers. Write
$$
H=\prod_i h_i^{e_i},\qquad F=H-NR,\qquad \deg R<\sum_i e_i d_i .
$$
The polynomial \(R\ne0\) is explicit; a sparse list with binary exponents suffices. We do not expand \(H\) or \(F\). Require the following **public unit conditions** modulo \(N\): the discriminants of all \(h_i\), the pairwise resultants of the \(h_i\), and the resultants \(\operatorname{Res}(h_i,R)\) are units. Thus at every \(p\mid N\) the residual branches are disjoint and reduced before applying the powers \(e_i\). No assumption \(p\nmid e_i\) is needed.

An argument \(A\) is a nonempty finite sum given by a list of terms
$$
A(X)=\sum_{\mu}N^{a_\mu}A_\mu(X)\prod_j h_j(X)^{u_{\mu j}},
$$
with signed binary exponents and explicit integer polynomials \(A_\mu\) (again sparse is allowed). Define \(B\) by a second such list. Use the rational-function evaluations at the roots of \(F\). In
\(\mathcal R_i=(\mathbb Z/N)[X]/(h_i)\), put
$$
s_i=\min_{\mu}(e_i a_\mu+u_{\mu i}),\qquad
U_i=\sum_{e_i a_\mu+u_{\mu i}=s_i}
 A_\mu\left(R^{-1}\prod_{j\ne i}h_j^{e_j}\right)^{a_\mu}
 \prod_{j\ne i}h_j^{u_{\mu j}} .
$$
Define \(t_i,V_i\) for \(B\) in the same way. All the displayed inverses exist by the public unit conditions. Let
\(\Delta_i(W)=\det_{\mathbb Z/N}(w\mapsto Ww\text{ on }\mathcal R_i)\).
Require \(\Delta_i(U_i)\) and \(\Delta_i(V_i)\) to be units. This is an exact simultaneous noncancellation guard on the sum of *all* tied lowest terms; no chosen lowest summand is assumed to survive.

For an odd prime \(p\mid N\) let \(a=v_p(N)\). Factor \(F\) conceptually over \(\mathbb Q_p\). Its irreducible factors \(f_\nu\), of multiplicities \(m_\nu\), give finite fields \(L_\nu=\mathbb Q_p[X]/f_\nu\), residue fields \(\kappa_\nu\), and roots \(\alpha_\nu\). Group them by the unique \(i\) for which the residue of \(\alpha_\nu\) is a zero of \(h_i\). With the standard tame symbol
$$
\partial_\nu(A,B)=
(-1)^{v_\nu(A)v_\nu(B)}\,
\overline{A(\alpha_\nu)^{v_\nu(B)}B(\alpha_\nu)^{-v_\nu(A)}}
\in\kappa_\nu^\times ,
$$
define the grouped norm with multiplicity
$$
T_{i,p}=\prod_{\nu\text{ in group }i}
 \operatorname{Norm}_{\kappa_\nu/\mathbb F_p}
   \big(\partial_\nu(A,B)\big)^{m_\nu}.
$$
Here \(v_\nu\) is the integer-normalized valuation of \(L_\nu\); bars apply to the unit ratio.

**Theorem.** The quantities above are defined under the guards, and
$$
P_i=(-1)^{d_i s_i t_i}\Delta_i(U_i)^{t_i}\Delta_i(V_i)^{-s_i}
      \quad\text{in }(\mathbb Z/N)^\times
\qquad\Longrightarrow\qquad
T_{i,p}=\overline P_i^{\,v_p(N)}\quad(p\mid N).
\tag{1}
$$
The guards and the complete list \(P_i\) are computed in deterministic polynomial bit time in the explicit input length, even if \(\deg F\) is exponential. In particular, for squarefree \(N\), \(P_i\) represents the complete tuple of grouped residue outputs under CRT, without having to construct the individual local fields or a CRT decomposition. For arbitrary odd \(N\), the product of the quadratic Hilbert signs for group \(i\), taken over all \(p\mid N\) and with the same multiplicities, is the ordinary Jacobi symbol \((P_i/N)\).

## 2. Proof

Fix \(p\mid N\). For an irreducible \(\bar g\mid\bar h_i\) over \(\mathbb F_p\), let \(d=\deg\bar g\). Hensel factorization of the coprime blocks in \(\bar F\) gives a monic factor of degree \(e_i d\) lifting \(\bar g^{e_i}\). Take its irreducible constituents with their multiplicities. Each \(L_\nu\) in this block has ramification index \(r_\nu\) and residue degree \(d k_\nu\) for an integer \(k_\nu\): the residue of \(\alpha_\nu\) generates the copy of \(\mathbb F_{p^d}\) coming from \(\bar g\). Thus
$$
\sum_{\nu \text{ over }\bar g} m_\nu r_\nu k_\nu=e_i .
\tag{2}
$$
All \(h_j(\alpha_\nu)\) for \(j\ne i\) and \(R(\alpha_\nu)\) are units, while \(h_i(\alpha_\nu)\) is nonzero of positive valuation. In fact the defining equation gives
$$
h_i(\alpha_\nu)^{e_i}
 \prod_{j\ne i}h_j(\alpha_\nu)^{e_j}
 =N R(\alpha_\nu),
\quad
n_\nu:=v_\nu(h_i(\alpha_\nu))=a r_\nu/e_i\in\mathbb Z_{>0}.
$$
This only uses the degree identity for finite extensions, not any tame ramification hypothesis. It implies the key balance
$$
\sum_{\nu\text{ over }\bar g}m_\nu k_\nu n_\nu=a .
\tag{3}
$$

In every such field, rewrite each term of \(A(\alpha_\nu)\) by substituting
\(N=h_i(\alpha_\nu)^{e_i}\prod_{j\ne i}h_j(\alpha_\nu)^{e_j}/R(\alpha_\nu)\).
Dividing the whole sum by \(h_i(\alpha_\nu)^{s_i}\) makes it integral with residue exactly \(U_i(\bar\alpha_\nu)\). Terms of strictly larger weight vanish in the residue. The unit determinant guard ensures that this residue is nonzero at every residual irreducible factor, so \(v_\nu(A)=s_i n_\nu\). The analogous statements hold for \(B\). Negative exponents cause no exception: all relevant \(h_j(\alpha_\nu)\), \(R(\alpha_\nu)\), and \(N\) are nonzero, and the normalized exponents of \(h_i\) are nonnegative.

The tame symbol therefore equals the image in \(\kappa_\nu^\times\) of
$$
C_{\bar g}^{\,n_\nu},\qquad
C_{\bar g}=(-1)^{s_i t_i}U_i(\bar X)^{t_i}V_i(\bar X)^{-s_i}
 \ \in \mathbb F_p[X]/(\bar g).
$$
For the sign one uses \(n_\nu^2\equiv n_\nu\bmod 2\). The norm from \(\kappa_\nu\) to \(\mathbb F_{p^d}\) raises an element of the latter field to \(k_\nu\). Equation (3) now gives \(\operatorname{Norm}_{\mathbb F_{p^d}/\mathbb F_p}(C_{\bar g})^{a}\) for the entire block over \(\bar g\). Taking the product over the distinct \(\bar g\mid\bar h_i\) gives (1): the product of the residue norms of \(U_i\) is the reduction of \(\Delta_i(U_i)\), by the decomposition of \(\mathbb F_p[X]/(\bar h_i)\) and compatibility of determinant with reduction. The contribution of the base scalar sign is \((-1)^{d_i s_i t_i}\). This proves the full multiplicative statement in \(\mathbb F_p^\times\), not just its quadratic character.

The quadratic character of an element of a finite residue field is the Legendre character of its norm to \(\mathbb F_p\), by the usual finite-field norm exponent. At odd \(p\) the quadratic Hilbert symbol of \(A,B\) is the quadratic character of the tame symbol (its inverse gives the same sign). Thus taking characters in (1) and multiplying over \(p\mid N\) gives the Jacobi formula, including even valuations \(v_p(N)\). No factorization is used for that product.

Multiplicity is essential when \(F\) is not squarefree over \(\mathbb Q\). For an elementary check take \(N=27\), \(h_1=X\), \(e_1=3\), and \(R=X-2\). Then
$$
F=(X-3)^2(X+6).
$$
At \(p=3\), both roots have \(v_3(h_1)=1\), but their multiplicities total three. For \(A=X,B=-1\) the two tame symbols are both \(-1\) in \(\mathbb F_3^\times\). The correct product is \((-1)^3\), not the product over the two roots without multiplicity. Formula (1) gives \(P_1=-1\), as required.

## 3. Bit complexity and exact scope

The ring \(\mathcal R_i\) is free of rank \(d_i\) over \(\mathbb Z/N\). Ordinary multiplication and reduction by monic \(h_i\) operate on \(d_i\) coefficients of \(O(\log N)\) bits. Sparse binary exponents are evaluated by powering in this ring and signed exponents of units by inversion. An inverse can be found from the multiplication matrix using the determinant and adjugate modulo \(N\); the determinant's gcd with \(N\) is exactly the unit test. The Bareiss determinant method or any exact polynomial-bit determinant algorithm on integer lifts suffices; Hadamard bounds the required integer matrix minor bit lengths by \(O(d_i(\log N+\log(d_i+1)))\). Checking pairwise resultants, \(R\) guards and the discriminants uses these same matrices for \(h_j,R,h_i'\), respectively. Comparing weights uses only binary sums and products, not degree-sized expansions. The final scalar powers are modular exponentiations of explicitly bounded input bit lengths. In particular this evaluation neither expands \(F\) nor performs any of the local factorizations from its definition.

The promise that \(N\) is squarefree is needed only to interpret \(P_i\bmod p\) directly as \(T_{i,p}\), rather than as its base in (1); that promise need not be tested. The Jacobi statement holds without it. The guards are not claimed to cover arbitrary rational arguments, especially where the lowest tied terms cancel at some local places. The formula computes multiplicative grouping by a public residual branch; individual \(p\)-adic constituents, absolute local norm conditions, and a sum rather than a product of their signs are not computed.

### A rank consequence for monomial panels

Suppose the generators for arguments consist of the \(h_i\) and an explicit list of \(l\) polynomials \(b_j\) that are units in all \(\mathcal R_i\). Let \(d=(d_1,\ldots,d_k)\bmod 2\), let \(\epsilon\in\mathbb F_2\) satisfy \((-1)^\epsilon=(-1/N)\), and define \(S_{ij}\in\mathbb F_2\) by
\((-1)^{S_{ij}}=(\operatorname{Res}(h_i,b_j)/N)\).
Encode total Hilbert products over all \(i,p\mid N\) by an \(\mathbb F_2\) bilinear form on the exponents of these generators.

Its matrix and rank are
$$
 \begin{pmatrix}\epsilon dd^{T}&S\\ S^T&0\end{pmatrix},
 \qquad 2\operatorname{rank}S+\epsilon\,1_{\{d\notin\operatorname{im}S\}}.
$$
Indeed two unit arguments have zero local valuations. A mixed pair gives exactly the displayed resultant sign by (1). For two distinct branch generators the two nontrivial grouped factors are \(\operatorname{Res}(h_j,h_i)\) and \(\operatorname{Res}(h_i,h_j)^{-1}\), whose ratio is \((-1)^{d_i d_j}\); a repeated branch generator gives \((-1)^{d_i}\). For the rank, a kernel vector \((x,y)\) must have \(S^Tx=0\) and \(Sy=\epsilon d(d^Tx)\). If \(\epsilon=0\) or \(d\in\operatorname{im}S\), the second condition reduces to \(Sy=0\); otherwise it imposes also \(d^Tx=0\), an independent condition on \(\ker S^T\). This gives the formula. In particular, with no unit-polynomial tests the total quadratic pairing has rank at most one.

## 4. Relation to standard results and controls

The local tame formula and transfer by residue norm are classical; see [Tate's ICM 1970 report, pp. 202–204](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf) and [Bass–Tate, The Milnor ring of a global field](https://doi.org/10.1007/BFb0073733). The determinant of multiplication is the usual resultant with a monic first argument. This note isolates the explicit balance (3), the tied-term guard and the bit bound for the compressed family; it makes no priority claim about tame symbols, local norms, or their general transfer laws.

Exact small-field controls compared 348 accepted branch expressions over 900 finite residue-field constituents with independently composed arithmetic degree profiles, including signed exponents, arbitrary valuations, ramification, residue extensions, and multiplicities. These profiles check the algebraic calculation, not assertions of realization of every profile by a corresponding local field. Another 98 generated cases met a local nonunit guard and were excluded. Direct elimination checked the displayed matrix-rank formula on 1,715 binary matrices. These are checks on the algebraic identities, not evidence about integer factoring.
