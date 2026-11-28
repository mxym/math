# The conductor threshold for counting characters of integer orders

Let \(p\) be prime, \(k\ge1\), and \(R_k=\mathbb Z/p^k\mathbb Z\). A character means a unital \(\mathbb Z\)-algebra map to \(R_k\). We count all such characters, with no marked values. An order is given by an explicit integer additive basis, the identity and multiplication constants, and the embedding into the ambient order when one is required below. For a full inclusion \(A\subset B\) define
\[
                        c=\min\{j\ge0:p^jB_p\subseteq A_p\},
\]
where subscripts denote completion at \(p\). This is the largest \(p\)-valuation of an additive Smith invariant of the inclusion.

**Theorem 1 (exact split cutoff).** For an explicit split order \(A\subset \mathbb Z^D\) with \(c>0\), the character count at \(k\ge2c\) is computable in deterministic polynomial bit time. At \(k=2c\), take the distinct coordinate evaluations \(A\to\mathbb Z/p^c\mathbb Z\) and sum their individual derivation-fibre sizes. At \(k>2c\), all \(D\) coordinate evaluations separate at precision \(k-c\), and the count is constant in \(k\). If \(c=0\) the count is \(D\) for all \(k\ge1\).

**Theorem 2 (sharp complexity below it).** For every fixed prime \(p\) and every fixed \(c\ge2\), at the single precision \(k=2c-1\), exact unmarked counting is \(\#\mathsf P\)-complete under a single-call metric reduction, even for explicit split orders whose conductor exponent is exactly \(c\) and whose reduction has just one residue character. A metric reduction uses one count and polynomial-time arithmetic to recover the source count. Together with the first-lift result at \(k=1,2\), this also makes \(c=2\) the first conductor exponent at which the split problem can be hard.

**Theorem 3 (provided normalization).** Suppose \(A\) is an order in a finite reduced rational algebra, and its normalization \(B\) and the full embedding \(A\subset B\) are supplied explicitly. For \(k\ge2c+2\), there is an exact stable count, computable deterministically in polynomial bit time, even without splitting the residue fields of \(B\). The count is a sum of derivation-fibre sizes over the factors \(\mathbb Q_p\) of \(B\otimes\mathbb Q_p\). The general threshold \(2c+2\) for this expression to hold is sharp. We do not assert a polynomial-time algorithm for computing the normalization from \(A\).

The positive algorithms use at most precision \(p^c\), apart from the supplied data and the selection of residue components modulo \(p\). In particular, they also work when \(k\) is encoded in binary and is much larger than the bit length of the order data. The existence bounds of Hensel or Greenberg approximation and the derivation description of square-zero differences are classical. The point here is the specified sharp conductor-based split count, including the merger at equality and the counting-hardness example immediately before it.

## 1. A coordinate forced by scaled idempotents

A map \(A\to R_k\) is equivalently a \(\mathbb Z_p\)-algebra map \(A_p\to R_k\): it factors through \(A/p^kA=A_p/p^kA_p\). For split \(B_p=\mathbb Z_p^D\), let \(e_i\) be its coordinate idempotents and put \(y_i=p^ce_i\in A_p\). Set \(v_p(0)=k\) for residues in \(R_k\). For a character \(\phi\) and \(c>0,k\ge2c\),
\[
                \phi(y_i)^2=p^c\phi(y_i)
\]
forces \(v_p(\phi(y_i))\ge c\). Indeed a valuation \(t<c\) would give \(2t<c+t\), with \(2t<k\), so the two sides cannot agree. Since \(\sum_i y_i=p^c\) and \(k>c\), at least one image has valuation exactly \(c\). For any such index \(i\) and every \(a=(a_1,\ldots,a_D)\in A_p\), one has \(ay_i=a_i y_i\) and hence
\[
                           \phi(a)\equiv a_i\pmod{p^{k-c}}.                    \tag{1}
\]
Conversely we now characterize all characters with this congruence. Let \(\theta_i\) be the actual coordinate evaluation to \(\mathbb Z_p\); any such map has the unique additive form
\[
                   \phi=\theta_i+p^{k-c}\ell\pmod{p^k},
\]
where \(\ell:A_p\to R_c\) is \(\mathbb Z_p\)-linear. It is unital and multiplicative precisely when \(\ell(1)=0\) and
\[
                   \ell(ab)=\theta_i(a)\ell(b)+\theta_i(b)\ell(a)
                        \pmod{p^c}                                         \tag{2}
\]
for all \(a,b\in A_p\). This follows by expanding the product and using \(2(k-c)\ge k\) to eliminate the quadratic term. Thus the fibre over a coordinate evaluation at precision \(p^{k-c}\) has size
\(\left|\operatorname{Der}_{\theta_i\bmod p^c}(A_p,R_c)\right|\).
All solutions of (2) are genuine characters; there is no extra filter from the proof of (1).

If \(k>2c\), the evaluations differ at precision \(k-c\): use \(y_i\), with images \(p^c\) and zero at different coordinates. The count is then the sum over all coordinates and is independent of \(k\). If \(k=2c\), two coordinate evaluations give exactly the same congruence in (1) if and only if their restrictions to \(A\) agree modulo \(p^c\). For equal restrictions, the bases \(\theta_i,\theta_j\) used to express the fibre differ by \(p^c\) times a derivation, since each is a character; equivalently they specify the same condition (1) and hence the same set of characters. Choose one per distinct restriction, not one per coordinate. That is the only boundary merger. If \(c=0\), \(A_p=B_p\) and an idempotent in a local target is zero or one, so every character is exactly one coordinate evaluation and there are \(D\) of them.

The algorithm uses the explicit basis values to compute the \(D\) evaluation tuples modulo \(p^c\). Only at \(k=2c\) are duplicates removed; when \(k>2c\) separate evaluations are guaranteed without computing them at higher precision. For each selected coordinate \(\theta_i\), (2) on pairs of basis elements, together with the identity equation, is a homogeneous linear system over \(R_c\) with \(D\) unknowns. Ordinary integer Smith form of a coefficient lift gives its exact kernel size modulo \(p^c\). This size does not depend on which integer lifts were used. The binary arithmetic is polynomial: \(c\log_2 p\) is bounded by the bit length of the determinant of the additive inclusion matrix, and the largest final count is at most \(Dp^{cD}\).

The first possible merger is a genuine counting boundary. For the split rank-two order \(A=\mathbb Z[x]/(x(x-p^c))\) embedded by evaluation at \(0,p^c\), the local conductor exponent is \(c\). At \(k=2c\) the two evaluations agree modulo \(p^c\) and the count is \(p^c\) (exactly the multiples of \(p^c\) solve the congruence). For \(k\ge2c+1\) the two derivation fibres each have size \(p^c\), giving \(2p^c\). This concerns stability; the algorithm remains polynomial at the merged boundary.

## 2. A conductor-exact independent-set family

Fix \(p,c\) with \(c\ge2\). Put \(a=c-1\) and \(k=2c-1=2a+1\). Let \(G\) be a simple graph with \(n\) vertices and \(q\) unordered nonedges (a nonedge always has distinct endpoints). Use the points
\[
           \mathcal T=\{0,e_1,\ldots,e_n\}
                   \ \cup\ \{e_i+e_j:\{i,j\}\text{ is a nonedge}\}
           \subset\mathbb Z^n ,
\]
and write \(x_i\) for its coordinate functions. The list \(1,x_i,x_i x_j\) (one product per nonedge) is an integral basis of all functions \(\mathcal T\to\mathbb Z\): the value at zero determines the constant, the singleton evaluations determine the first differences, and each pair then determines its second difference with unit coefficient. Define \(A_G\subseteq\mathbb Z^{\mathcal T}\) with basis
\[
          1,\qquad v_i=p^a x_i,\qquad w_{ij}=p^c x_ix_j
                    \quad(\{i,j\}\text{ a nonedge}).
\]
The coordinate embedding is explicitly the list of these integer values. Its inclusion has Smith exponents \(0\), \(a\) repeated \(n\) times and \(c\) repeated \(q\) times, by the integral basis above. If \(q>0\), the conductor exponent is exactly \(c\).

The coordinate functions satisfy \(x_i^2=x_i\). Products on an edge are zero, and products of at least three distinct \(x_i\)'s are zero. It follows that the displayed span is a unital subring, with multiplication on positive basis elements given by
\[
\begin{array}{rl}
 v_i^2&=p^a v_i,\\
 v_iv_j&=p^{2a-c}w_{ij}\quad\text{for a nonedge};\quad 0\quad\text{for an edge},\\
 v_iw_{jl}&=p^a w_{jl}\quad\text{if }i\in\{j,l\};\quad 0\quad\text{otherwise},\\
 w_{ij}w_{uv}&=p^c w_{ij}\quad\text{if the indexed pairs coincide};\quad 0
                      \quad\text{for distinct pairs}.
\end{array}                                                                  \tag{3}
\]
Here \(2a-c=c-2\ge0\). The reduction modulo \(p\) has nilpotent augmentation ideal (it is cube-zero), with quotient \(\mathbb F_p\), so it has just one residue character.

Put \(z_i=\phi(v_i)\) for a character at precision \(k\). The first equation of (3) forces \(v_p(z_i)\ge a\) by the valuation argument of §1. Dividing \(z_i^2=p^a z_i\bmod p^{2a+1}\) by \(p^{2a}\) shows that \(z_i/p^a\bmod p\) is an idempotent of \(\mathbb F_p\), hence exactly \(\epsilon_i=0\) or \(1\). There are \(p^a\) independent choices of \(z_i\) for each fixed bit. The edge equations are precisely \(\epsilon_i\epsilon_j=0\), so the selected vertices are an independent set. For a nonedge, the second equation of (3) is equivalent to
\[
                     \phi(w_{ij})\equiv p^c\epsilon_i\epsilon_j
                                \pmod{p^{c+1}}.
\]
It has exactly \(p^{c-2}\) lifts to \(R_k\), each divisible by \(p^c\). There are no leftover obstructions from the other products: each mixed image product is divisible by \(p^{a+c}=p^k\), and the same is true of the stated mixed right side; products of two pair images and the corresponding right sides are divisible by \(p^{2c}\). All assignments satisfying these conditions extend to precisely one unital algebra map on the full basis. We have proved the exact identity
\[
       \#\operatorname{Hom}_{\mathbb Z}(A_G,R_k)
           =p^{(c-1)n+(c-2)q}\,\#\{\text{independent sets of }G\}.              \tag{4}
\]
To ensure \(q>0\), append two isolated vertices prior to constructing the order; this multiplies the independent-set count by exactly four. The basis and multiplication tensor have polynomial bit sizes for fixed \(p,c\), with only \(1+n+q\) coordinates and fixed powers of \(p\). Division in (4) and by four is polynomial in the binary count size. Membership in \(\#\mathsf P\) follows by guessing the basis values and checking their products and the identity; there are at most \(p^{k(1+n+q)}\) assignments to those values.

For the claimed reduction convention, one can see single-call metric hardness of the unweighted independent-set count as follows. Start with a counting instance of Boolean satisfiability with bounded clause size, parsimoniously obtainable from verifier circuits by introducing a variable for each uniquely determined gate value and writing its constant-size truth clauses. Form a multipartite compatibility graph with one part for local satisfying assignments to each clause and one part for each variable's two choices. Put edges between different parts when the assignments agree wherever both are defined. Cliques of size the number of parts are in bijection with satisfying assignments. In the complement this is the coefficient of the independence polynomial for sets of that size. For a graph on \(d\) vertices replace each vertex by \(d+2\) independent twins and each edge by all cross edges between its two blocks. The unweighted count of the blown-up graph is the original independence polynomial evaluated at \(X=2^{d+2}-1\), since a selected original vertex corresponds to a nonempty set of its twins. Every coefficient is at most \(2^d<X\), so recover the desired coefficient as a single base-\(X\) digit. The graph has polynomial size and so does the binary arithmetic. This is the standard vertex-blow-up weighting, stated here to fix the stronger one-call convention.

## 3. A supplied nonsplit normalization

Now let \(B\) be the normalization of \(A\) in its finite reduced rational algebra, supplied as specified. Then \(B_p\) is the product of maximal orders \(O_i\) of finite extensions of \(\mathbb Q_p\). Put \(y(b)=\phi(p^c b)\) for \(b\in B_p\). We first show that every such image is divisible by \(p^c\) for \(k>2c\). If not, take a least value \(t<c\) of \(v_p(y(b))\). The identity
\[
                            y(b)^2=p^c\,y(b^2)
\]
would have left side of valuation \(2t<k\) and right side of valuation at least \(c+t>2t\), a contradiction. The divided map \(b\mapsto y(b)/p^c\) is then well defined additively modulo \(p^{k-c}\); after reduction to \(R_{k-2c}\) it is unital and multiplicative. For the latter use \(y(b)y(b')=p^c y(bb')\) and divide by \(p^{2c}\) at precisely this reduced precision. No full-precision multiplicativity of the divided map is needed.

At \(k\ge2c+2\) its reduction to \(R_2\) chooses one factor \(O_i\), because the target is local. That factor must be \(\mathbb Z_p\). A residue field strictly larger than \(\mathbb F_p\) cannot map to \(\mathbb F_p\). If the residue field is \(\mathbb F_p\) but the ramification index \(e>1\), the image of a uniformizer \(\varpi\) is a multiple of \(p\), so its \(e\)-th power maps to zero in \(R_2\), contradicting \(\varpi^e=p u\) with \(u\) a unit. Thus only the \(\mathbb Q_p\) factors contribute. For the selected idempotent \(e_i\), \(y(e_i)\) has valuation exactly \(c\). On this factor, \(a e_i=\theta_i(a)e_i\) with \(\theta_i(a)\in\mathbb Z_p\). The same calculation as in §1 now gives \(\phi(a)\equiv\theta_i(a)\bmod p^{k-c}\) for \(a\in A_p\). The fibres are described by (2); they are disjoint, as again witnessed by \(p^c e_i\). This proves the stable formula.

The threshold is sharp for the formula with an arbitrary normalization, even in one ramified field. Over \(\mathbb Z_p\), use the order with generator \(\alpha=p^c\sqrt p\) in \(\mathbb Z_p[\sqrt p]\), which is the maximal local order of that degree-two Eisenstein extension. Its conductor exponent is \(c\), by the basis \(1,\sqrt p\). At \(k=2c+1\) its equation \(\alpha^2=p^{2c+1}\) has solutions modulo \(p^k\), such as zero, although there is no \(\mathbb Q_p\) factor. At \(k=2c+2\) it has no solution, since the valuation of a nonzero square below this precision is even. These examples use the completions of ordinary global quadratic orders. They show sharpness of the stable formula, not a complexity lower bound for all nonsplit orders at \(2c+1\).

## 4. Computing the stable nonsplit count without splitting

Here the input supplies the multiplication table of \(B\) and the inclusion matrix for \(A\). Compute \(c\) by integer Smith form. To identify the desired factors only collectively, work with the algebra \(\bar B=B/pB\). Take \(S_0\), the image of a Frobenius power large enough to kill its nilradical, as in the precision-two counting method. It is the canonical embedded reduced algebra. In \(S_0\), take the complement of the ideal generated by \(u^p-u\), using a basis and field linear algebra. It is the product of the factors whose residue field is \(\mathbb F_p\). The restriction of \(\bar B\) to each of these factors has dimension equal to the ramification index of the corresponding maximal local order. To select the factors of dimension \(1\), give that restricted module an explicit presentation over the product of copies of \(\mathbb F_p\) by taking an \(\mathbb F_p\)-basis as generators and computing the relation kernel by ordinary linear algebra. Use Gaussian rank with support-idempotent splitting to find its local rank on every idempotent block. In detail the support of a candidate entry \(x\) is \(xy\) with \(x^2y=x\); it is computable by a linear system and has coordinates \(1\) exactly on the factors where \(x\ne0\). Pivot on the support, use zero on its complement, and continue. This is polynomial since at most the dimension many nonzero disjoint components are ever produced. Thus we obtain a single idempotent \(\bar e\) selecting exactly the \(\mathbb Q_p\) factors. If \(c=0\), their number alone is the desired count.

For \(c>0\), lift \(\bar e\) to \(B/p^cB\) using successive \(w\mapsto3w^2-2w^3\), which squares the idempotent error. Define \(C=e(B/p^cB)\), which is abstractly a product of \(r\) copies of \(R_c\), one for each selected factor, with an explicit table and basis. It is a free \(R_c\)-module: it is a direct summand of \(B/p^cB\), and lifting a projected residue basis gives a basis. The inclusion \(A\to C\) gives all the needed values of \(\theta_i\) modulo \(p^c\) at once. Write (2) as one homogeneous linear matrix over \(C\), with the values of \(\ell\) on an additive basis of \(A\) as \(D\) variables. A coordinate rank calculation over the unseen \(R_c\)-factors gives the individual kernel sizes. The following simultaneous Smith method performs it without identifying those factors.

In a current idempotent piece, determine the local valuation of each candidate entry \(x\), capped at \(c\), by successively looking at its support modulo \(p\) and, on the part where this is zero, dividing by \(p\) and repeating. The residue of a divided element at depth \(j<c\) is unambiguous: any two quotients by \(p^j\) differ by a multiple of \(p^{c-j}\) in the free base module. Dividing modulo \(p^c\) and solving for units and inverse actions amount to linear congruence solving with fixed precision. Refine the current idempotent partition until a least-valuation entry and its valuation are uniform on each part. If all are zero, the local Smith list ends. Otherwise divide the chosen entry \(p^b u\) by \(p^b\); \(u\) is invertible throughout that part (its residue is nonzero in every coordinate). Rescale the row by \(u^{-1}\) and clear row and column using that every other entry is divisible by \(p^b\). These are elementary row and column operations even if a quotient by \(p^b\) was not unique. Continue on the smaller matrix. Every split produces disjoint nonzero idempotents, so there are at most \(r\) terminal parts and polynomially many rank and valuation operations, with depth at most \(D\). There are at most \(c\) residue steps per entry.

On each terminal part the computed diagonal pivot valuations are \(b_1,\ldots,b_t\), all \(<c\), with \(D-t\) free columns. The kernel size on each local \(R_c\)-coordinate there is
\[
                            p^{\,\sum_{\nu=1}^t b_\nu+c(D-t)}.
\]
Multiply by the number of its coordinates, given by its dimension after reduction modulo \(p\), and sum. This is the stable character count. All precisions are \(p^c\) or smaller and the bit length is bounded by the inclusion data as in §1. Matrix operations, coefficient conversions and modular valuations require polynomial binary time. This proves Theorem 3 with supplied normalization and no field splitting.
