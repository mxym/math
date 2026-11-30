# Cut width of quadratic Boolean functions: modular arithmetic versus OBDDs

A short Boolean formula, a small deterministic ordered decision diagram, and a small weighted layered matrix description are different input models. This note gives a single explicit family in which their dependence on the variable cut and on numeric precision can be separated exactly or within an additive two. It also constructs the weighted representation from the quadratic formula itself, without assuming an existing ordered generator, a given support list, or access to a large truth table.

## 1. Statement and comparison with the literature

Let \(f:\mathbb F_2^n\to\mathbb F_2\) be given by its degree-at-most-two algebraic normal form. For a specified cut \(x\mid y\), write
\[
 f(x,y)=a(x)+b(y)+x^{\mathsf T} B y \quad\text{over }\mathbb F_2,\qquad
 r=\operatorname{rank}_{\mathbb F_2}B .
\tag{1}
\]
The constant can be placed in \(a\). The entries of the cut matrix \(A=(f(x,y))_{x,y}\) are the **canonical bits** \(0,1\), not the signs \((-1)^{f(x,y)}\). Put \(C_P=\mathbb Z/2^P\mathbb Z\), where \(P\ge1\) is given, and let \(\mu_P(A)\) be the number of nonzero Smith factors over \(C_P\), with nonunits included. Define
\[
 B_P(r)=\sum_{j=1}^{\min(P,r)}\binom rj .
\]
Then
\[
 B_P(r)\le \mu_P(A)\le B_P(r)+2.                       \tag{2}
\]
All three differences \(0,1,2\) occur at each \(r\ge1\) and \(P\ge1\). The bound holds at every cut. In any **given** variable order the \(\mu_P\) of the prefix cuts are the simultaneous minimum weighted bond dimensions, apart from using a one-state representation for the zero tensor; see the [finite-chain-ring train characterization](https://github.com/mxym/math/blob/e0b47c07189003e7911d43e6a915f775e9f981d2/research/euclidean-tensor-geometry/theoretical-cryptography/boolean-contraction-smith-cross-interface.md).

From the coefficients in (1) one can construct an actual full square cross at this cut in time and space polynomial in \(n,P,1+B_P(r)\). Thus for a supplied order all minimal-weighted-width cores can be obtained at cost polynomial in \(n,P,1+\max_k B_P(r_k)\), with an absolute exponent. This cost can itself be exponential. For a deterministic OBDD in the same order, the minimum number of states after a prefix is instead between \(2^r\) and \(2^{r+1}\). Section 4 gives an exact formula computable in polynomial bit time without constructing that many states.

The cross rank in (1) is familiar from [Van den Nest et al., Eq. (7)](https://arxiv.org/pdf/quant-ph/0608060): over the complex numbers the sign tensor of a graph state has Schmidt rank \(2^r\) across a cut. That is not the finite-ring width of the canonical bit tensor. For the pure inner-product case the integer Smith factors below are already those of the Sylvester–Hadamard design after adding a zero row and column, as in [Hacıoğlu, §3, Theorem 1](https://journals.tubitak.gov.tr/math/vol37/iss3/3/); this special case is not a novelty claim. [Gurjar–Korwar–Saxena–Thierauf, §2.4](https://www.cse.iitk.ac.in/users/nitin/papers/roabp-sum-jcc.pdf) describe the direct transition-label arithmetization of deterministic OBDDs, and of parity OBDDs over \(\mathbb F_2\). Our comparison concerns the reverse width implication and the canonical-bit lift to \(\mathbb Z/2^P\mathbb Z\), with arbitrary same-side quadratic terms and a constructive input bound.

## 2. The finite-precision width estimate

Factor \(B=L R\) over \(\mathbb F_2\) with inner dimension \(r\), and write \(u=L^{\mathsf T}x\), \(v=Ry\). Both maps onto \(\mathbb F_2^r\) are surjective. Put \(h(u,v)=u\cdot v\bmod2\), interpreted as a bit. Using the integer XOR identity gives
\[
 h(u,v)=\sum_{\varnothing\ne S\subseteq[r]}(-2)^{|S|-1}u_Sv_S,
 \qquad u_S=\prod_{i\in S}u_i ,
\tag{3}
\]
and, as integer values,
\[
 f(x,y)=a(x)(1-2b(y))+b(y)+(1-2a(x))(1-2b(y))\,h(u,v).
\tag{4}
\]
Modulo \(2^P\), (3) has \(B_P(r)\) nonzero terms. Each summand of (4) is separable after that expansion. A sum of \(t\) separable tensors factors through \(C_P^t\), so its row module needs at most \(t\) generators. This gives the upper bound in (2).

For the lower bound retain one representative on each side for every \(u,v\). Call the two side sign functions on these representatives \(s(u)=(-1)^{a(x)}\), \(t(v)=(-1)^{b(y)}\). The square submatrix, after signed multiplication of rows and columns, is \((s t^{\mathsf T}-H)/2\), with \(H_{u,v}=(-1)^{u\cdot v}\). This equality is in integers, not division by 2 in \(C_P\). Let \(Z_{u,S}=u_S\), the Boolean zeta matrix. Ordering subsets by size shows that \(Z\) is integrally unimodular, and
\[
 H=Z\,\operatorname{diag}((-2)^{|S|})\,Z^{\mathsf T}.
\]
Indeed expansion of \(\prod_i(1-2u_i v_i)\) proves the identity. On the nonempty subsets write \(D=\operatorname{diag}(-(-2)^{|S|}/2)\); clearly \(\mu_P(D)=B_P(r)\). The empty coordinate of \(Z^{-1}s\) and \(Z^{-1}t\) is a sign, and all other coordinates are even, since \(Z^{-1}\) is integral and both vectors are all ones modulo 2. Write these transformed sign vectors as \((\sigma,2p)\) and \((\tau,2q)\). Applying the zeta inverses to the bit matrix gives
\[
 \begin{pmatrix}
 (\sigma\tau-1)/2 & \sigma q^{\mathsf T}\\
 \tau p          & D+2p q^{\mathsf T}
 \end{pmatrix}.
\tag{5}
\]

If \(r=0\) the desired lower bound is trivial. If \(r>0\), the representative submatrix contains a 1, since its mixed second difference in any matching pair of coordinate directions is 1. Translate both coordinate origins to one such entry. This only permutes rows and columns; the extra cross terms from the translation are linear functions on the separate sides, so the same sign construction now has \(\sigma\tau=-1\). The upper-left entry of (5) is then \(-1\); eliminating it leaves \(D+p q^{\mathsf T}\). Over a finite chain ring, the minimal number of generators of a submodule cannot exceed that of the containing module (lift to a free module of the latter generator count). Adding a rank-one matrix changes \(\mu_P\) by at most one: each row of the sum belongs to the sum of the two row modules, and the same argument applies with the difference reversed. Consequently (5) has at least \(1+\mu_P(D)-1=B_P(r)\) nonzero Smith factors. Passing to the original matrix cannot decrease this bound, since a submatrix row module is a subquotient of the original one.

**Sharp cases.** For the pure inner product, zeta equivalence gives \(0\oplus D\); for \(1+h\) in Boolean notation it gives \(1\oplus(-D)\). Thus the differences 0 and 1 in (2) both occur. For difference 2 take \(f(x,y)=h(u,v)+\alpha+\beta\) over \(\mathbb F_2\), with an independent extra bit \(\alpha\) on the left and \(\beta\) on the right. The integer block matrix is
\(\left(\begin{smallmatrix}A_0&J-A_0\\ J-A_0&A_0\end{smallmatrix}\right)\), where \(A_0\) is the pure inner-product bit matrix and \(J\) is all ones. Adding the first block-row to the second and the first block-column to the second yields \(\left(\begin{smallmatrix}A_0&J\\ J&2J\end{smallmatrix}\right)\). Zeta equivalence sends \(J\) to the empty-coordinate matrix. The nonzero factors are therefore the list for \(D\), together with two units from the block \(\left(\begin{smallmatrix}0&1\\1&2\end{smallmatrix}\right)\).

In fact the same last conclusion applies whenever **both** side sign fibers have some split, even if no other fibers split. To see this, keep one representative per \(u\) and convert one complementary row at a split fiber into the all-one row by adding the representative of that fiber; all further extra rows are duplicates of representative rows or can be turned into zero by using the all-one row. Do the analogous column operations, producing the representative submatrix bordered by an all-one row and column and a bottom-right 2. The sign and zeta changes used for (5) send this to
\[
 \begin{pmatrix}
 (\sigma\tau-1)/2 & \sigma q^{\mathsf T} & \sigma\\
 \tau p & D+2p q^{\mathsf T} & 2p\\
 \tau & 2q^{\mathsf T} & 2
 \end{pmatrix}.
\]
The block on the first and last coordinates has determinant \(-1\). Subtract \(p_i\) times the last row from each of the middle rows, giving \(D\) there with zeros in the first and last columns. Using that unimodular block, column operations clear the middle-column entries in the first and last rows, proving the claimed full Smith list.

## 3. Small explicit samples from the quadratic formula

Construct a linear section \(u\mapsto x_0(u)\) of \(x\mapsto L^{\mathsf T}x\) by binary linear algebra. For each fixed \(y\), the function \(u\mapsto f(x_0(u),y)\) has degree at most two over \(\mathbb F_2\). Its canonical bit, over \(C_P\), is a multilinear polynomial of degree at most \(2P\): expand the XOR of its Boolean monomials using the same identity as (3), drop products of more than \(P\) monomials because they have a factor \(2^P\), and reduce exponents on Boolean variables. This is a proof of a degree bound; we do not need to write this expansion.

By Boolean Möbius inversion the vector of rows on the section is determined linearly by rows at \(x_0(u)\) with \(|u|\le 2P\). More precisely the coefficient of \(u_S\) in each column is the alternating sum of values at subsets of \(S\), with integer coefficients independent of \(y\), and coefficients for \(|S|>2P\) vanish. Thus the selected rows span all section rows over \(C_P\). Every actual row equals either its section row or that row's bitwise complement. If there is a split fiber, adding any one actual pair in the same fiber with opposite side values gives the all-one row, so append that pair. If there is no split fiber no extra row is needed.

Such a pair can be found without enumerating fibers. Let \(K=\ker L^{\mathsf T}\). For every basis vector \(k\) of \(K\), test whether \(a(x+k)+a(x)\) is the zero affine function by evaluating at zero and the coordinate basis vectors. If all these differences vanish identically then translations by all of \(K\) preserve \(a\). Otherwise an evaluation with difference 1 gives a pair \(x,x+k\). This is polynomial in \(n\). Apply the same argument on the other side for a column sample set.

Each sample set has size at most
\[
 2+\sum_{j=0}^{\min(2P,r)}\binom rj
 \ \le\ 2+(1+B_P(r))^2 ,
\tag{6}
\]
since each subset of size at most \(2P\) is the union of two subsets of size at most \(P\). Enumerate those subsets directly with polynomial work per output, rather than scanning all assignments. Evaluate the given quadratic on the Cartesian product of the two sample sets. The resulting submatrix has the same Smith type as \(A\): the chosen rows span, and restriction to the chosen columns is injective on their span because those columns generate the full column module. A minimum collection can be chosen from the sampled rows and columns by exact modular membership tests, using the full-square-cross fact from the earlier note. Reading the resulting indices and using them at consecutive cuts constructs the weighted cores. All entries and congruence operations are charged at their prescribed \(P\)-bit precision. In particular neither the output width nor the input cost is replaced by unit-cost testing of an implicit exponential table.

## 4. Exact OBDD state counts and scope

Use fully layered OBDDs, with one transition for every position in the fixed order; the state count at a cut is the number of distinct residual functions on the unread variables. This counts residual *functions*, not the number of nodes literally labeled by the next variable in a reduced diagram that can skip positions.

By (1), two rows give the same residual iff both their \(u\) and their bit \(a(x)\) agree. Indeed their difference is the constant bit difference plus a linear function of \(v\), which ranges freely over \(\mathbb F_2^r\). Let \(c\) be the number of \(u\)-fibers on which \(a\) is constant. Then the minimum state count is
\[
 W_{\mathrm{OBDD}}=2^{r+1}-c .                       \tag{7}
\]
For an explicit formula for \(c\), use the polar form
\(p_a(z,k)=a(z+k)+a(z)+a(k)+a(0)\).
If \(p_a\) is nonzero on \(K\times K\), each fiber has a nonzero second difference, so \(c=0\). Otherwise
\(\lambda(k)=a(k)+a(0)\) is linear on \(K\), and the map
\[
 \Psi:\mathbb F_2^r\to K^*, \qquad
 \Psi(u)(k)=p_a(x_0(u),k)
\]
is well-defined independently of the section. A fiber is constant precisely when \(\Psi(u)=\lambda\). Thus \(c\) is zero if the equation is inconsistent, and \(2^{r-\operatorname{rank}\Psi}\) otherwise. These quantities are computed by ordinary binary linear algebra. The actual minimum layered diagram, if wanted, can be enumerated in time polynomial in its size: keep a representative prefix for each reachable pair \((u,a(x))\), extend it by the two next bits, and merge identical pairs for the new cut. A residual equality is preserved by restriction to a prescribed bit, so those representatives suffice.

**A width preservation counterexample.** Take \(m\) disjoint matched pairs and \(f=\bigoplus_{i=1}^m x_i y_i\), with order listing all \(x\)'s then all \(y\)'s. It has a quadratic input description with \(m\) terms. At the middle cut the deterministic OBDD needs \(2^m\) states, but the weighted bond over \(C_P\) is exactly \(\sum_{j=1}^{\min(P,m)}\binom m j\). At every other cut the cross rank is at most \(m\), so for fixed \(P\) a weighted train in this same order is constructible in polynomial bit time and size by the result above, while the OBDD is not polynomial in size. For \(P\ge m\) the middle width is \(2^m-1\); a polynomial fixed-\(P\) comparison cannot be extrapolated uniformly to growing precision. The lower bounds are tied to the stated order; alternating partners gives constant width in both models. A deterministic OBDD does directly give a weighted train at the same width by using its transition matrices, which have one entry 1 in each state row and zeros elsewhere.

This does not solve an order-finding problem, establish an analogous conversion for arbitrary formulas, or turn polynomial bond sizes into a linear budget of Boolean wires at no cost. In particular the [Boolean contraction theorem D.1](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex) must still be read in its transformed wire measure when bond indices are encoded in bits. No integer-factorization or cryptographic application is asserted.

As a finite arithmetic check, every one of the 2,048 quadratic Boolean functions on four variables was tested at the three nontrivial prefix cuts. The checks also included 288 seeded larger functions and 12 sharpness fixtures. In each case at several precisions the candidate submatrix matched the full Smith list; residual-row counts were compared with (7).
