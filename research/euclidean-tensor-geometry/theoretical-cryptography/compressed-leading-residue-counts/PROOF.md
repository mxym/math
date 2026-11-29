# Compressed leading residues, from \(p\)-adic contact to a single hard cycle

We study simultaneous lower bounds and exact leading observations of explicitly given linear forms over an unramified mixed-characteristic valuation ring. Depth bounds are written in binary. The algorithm never expands powers of the uniformizer with these exponents.

The output is an index exponent and one small residual arrangement. In particular, geometric nonemptiness, all residual ranks, and the uniform change of residue field are computed in polynomial bit time. Computing the number of points of that arrangement is a separate problem. We give two sharp contrasts:
- Over \(\mathbb F_2\), scalar exact observations are a linear system, but over any fixed residue field of size at least three they already contain proper graph coloring. Binary observations in two-dimensional blocks likewise contain four-coloring.
- With variable, explicitly represented residue field, a forest of two-coordinate observations has a polynomial-bit exact count. One simple cycle changes this: the exact count is \(\#\mathrm P\)-complete under a single-query metric reduction even in fixed characteristic two, with all contact depths zero and all instances feasible.

Only the normalized residual count is \(\#\mathrm P\)-classified. A raw finite-width residue count at binary depth may have exponentially many output digits. We give it as a power of the field size times the normalized count. No implicit extension field, discrete logarithm, factorization of a large integer, or application to any external system is part of the result.

## 1. The model and the compressed theorem

Fix a prime \(p\). In the main model \(f(Z)\in\mathbb Z[Z]\) is monic of degree \(d\ge1\) with irreducible reduction \(\bar f\) in \(\mathbb F_p[Z]\). Put
\[
 K_0=\mathbb Q[Z]/(f),\quad
 O=\mathbb Z_p[Z]/(f),\quad
 \kappa=O/pO=\mathbb F_{p^d},\quad q=p^d .
\]
An element of \(K_0\) is given in the power basis with rational coefficients. The natural embedding into the fraction field of \(O\) is understood. This unramified ring is a DVR of uniformizer \(p\). For a nonzero element \(\sum_{j=0}^{d-1}c_jZ^j\) its valuation is \(\min_j v_p(c_j)\): after dividing out the common \(p\)-power, independence of the power basis in \(\kappa\) detects a nonzero residue. The case \(d=1\) includes ordinary rational input in \(\mathbb Z_p\).

Let \(B_1,\ldots,B_m\) be explicitly given integral row vectors on \(n\) variables with entries in \(K_0\), and let \(h_i\ge0\) be integer depths. The allowed lattice is
\[
 \Lambda_h=\{x\in O^n : B_i x\in p^{h_i}O \text{ for all }i\}.
\]
For each nonempty marked group \(I_a\subseteq [m]\), require
\[
       \bigl(p^{-h_i}B_i x\bmod p\bigr)_{i\in I_a}\ne0.       \tag{1}
\]
Groups can overlap; singleton groups impose exact scalar valuation. For any \(\ell\ge1+\max_i h_i\) the question makes sense modulo \(p^\ell\); use maximum zero if the list is empty. Input lengths charge the explicit dimension, the dense coefficient arrays, \(p,f\), the lists of marked groups, and the binary \(h_i,\ell\). All assertions allow a varying field degree \(d\).

For example, for an integral vector-valued observation \(Ax\) with prescribed valuation \(h\) and prescribed leading line in \(\kappa^r\), choose a basis over \(\kappa\) with its first vector on that line and lift the change of basis to an invertible matrix over \(O\). Require valuation at least \(h\) for the first transformed coordinate, mark it, and require valuation at least \(h+1\) for the others. A prescribed leading subspace of dimension \(a\) instead uses a single group of the first \(a\) coordinates. These are exact equations and nonvanishing tests, not an approximate slope comparison. The affine case is handled by homogenization in Section 3.

**Theorem A.** In polynomial bit time construct a nonnegative integer \(\delta\), a basis of \(\Lambda_h\) in the form \(C^{-1}\operatorname{diag}(p^{t_j})\) with \(C\) an invertible matrix over \(K_0\) and binary \(t_j\), and an \(m\)-by-\(n\) matrix \(W\) over \(\kappa\). The latter records the indicated residues in basis coordinates on \(\Lambda_h/p\Lambda_h\). Write \(W_I\) for its rows in \(I\), and put
\[
 P(X)=\sum_{J\subseteq\{\text{marked groups}\}}(-1)^{|J|}
               X^{\,n-\operatorname{rank}_\kappa W_{\cup_{a\in J} I_a}}.       \tag{2}
\]
The construction outputs the matrix representation, not all terms of this sum. Over any unramified extension with residue cardinality \(Q\), the exact allowed count modulo \(p^\ell\) is
\[
                             Q^{\,n\ell-\delta-n}P(Q).                    \tag{3}
\]
For every subset \(I\) of original rows, the rank of \(W_I\) is \(\delta(h+\mathbf 1_I)-\delta(h)\). In particular, intrinsic ranks can be read from one matrix or from index differences. There is a lift over some unramified extension if and only if every group matrix \(W_{I_a}\) is nonzero.

## 2. The scaled-row basis without large coefficients

Append the \(n\) identity rows, of depth zero, to the written matrix. Continue to denote written rows by \(B_i\) and their depths by \(h_i\). The dual lattice
\[
                  D_h=\sum_i O\,p^{-h_i}B_i \supset O^n
\]
has \(\Lambda_h\) as its integral pairing dual, directly from the definitions. It is enough to find a basis of \(D_h\) consisting of some of the supplied scaled rows.

Maintain Gaussian residuals \(\widetilde B_i\) of the **unscaled** rows, eliminating consecutive pivot columns in the remaining rows. Among all nonzero entries in the remaining panel, choose an entry of minimum scaled valuation
\[
                       v_p(\widetilde B_{ij})-h_i.
\]
Ties are fixed deterministically; for all-zero depth integral inputs one can prefer the appended identity rows, so they are all selected. If the pivot is in row \(u\) and column \(j\), ordinary elimination in the unscaled panel replaces a remaining row \(i\) by
\[
           \widetilde B_i-\frac{\widetilde B_{ij}}{\widetilde B_{uj}}\widetilde B_u.
\]
On the scaled rows this is subtraction of the coefficient
\[
             p^{h_u-h_i}\frac{\widetilde B_{ij}}{\widetilde B_{uj}}\in O       \tag{4}
\]
times the scaled pivot row. Membership in \(O\) follows precisely from the pivot comparison, including a zero coefficient. Each step therefore preserves the \(O\)-row span, and the processed pivot vector remains in the spanning list. At termination all other rows are zero, because the identity rows ensure full fraction-field rank. The actual processed pivots are related to the selected original scaled rows by a unit triangular transformation: each pivot at selection had undergone only earlier pivot subtractions with coefficients in \(O\). Thus the **original** selected scaled rows form an \(O\)-basis. The calculation has never constructed the coefficient (4) as an expanded number.

Let the selected rows of the original unscaled input be those of \(C\), and \(t_j\) their depths. In their scaled basis,
\[
      D_h=\operatorname{rowspan}_O(\operatorname{diag}(p^{-t_j})C),\qquad
      \Lambda_h=C^{-1}\operatorname{diag}(p^{t_j})O^n .
\]
Their determinant gives
\[
                    \delta=\sum_j t_j-v_p(\det C).                       \tag{5}
\]
It is nonnegative because \(\Lambda_h\subseteq O^n\), and the index is \(q^\delta\). Let \(c_{ij}\) denote the \(j\)-th entry of \(B_iC^{-1}\). To form \(W_{ij}\), consider
\[
        v_p(c_{ij})+t_j-h_i.
\]
A zero \(c_{ij}\) or a positive valuation gives zero. At valuation zero write the normalized unit \(c_{ij}/p^{v_p(c_{ij})}\) in the power basis and reduce it in \(\kappa\); this is \(W_{ij}\). A negative value cannot occur since \(p^{-h_i}B_i\in D_h\). This constructs the entire residual representation using only the comparison of binary depths and exact small-coefficient mantissas.

For completeness, the bit bound is uniform in all written parameters. With rational denominator clearing on the finite unscaled coefficient arrays, determinants of their submatrices have polynomial-size power-basis coefficient lists. Each determinant summand multiplies at most \(n\) elements of degree less than \(d\) and has total degree at most \(n(d-1)\) before reduction by the monic \(f\). Coefficient growth in reduction is bounded by that many multiplications by \(1+d\max|\operatorname{coeff}(f)|\), and the number of determinant terms contributes only \(O(n\log n)\) to the bit length. Ratios of such minors also have polynomial-size lists: inversion in \(K_0\) is a rational solve in the \(d\)-dimensional multiplication matrix of the denominator, with determinant bounds in the ordinary rational system. Gaussian residual entries are ratios of minors on the selected rows and columns (or obtained by fraction-free elimination), so changing pivot choices does not invalidate these bounds. The same argument applies to \(B_iC^{-1}\). Thus all field operations, valuations, and residue reductions have polynomial cost. Integer exponent operations have only the bit lengths of the supplied \(h_i\) plus the indicated polynomial overhead. No procedure writes \(p^{h_i}\) or a modulus of that precision. The input field assumptions could be verified by primality testing and the usual finite-field irreducibility test using modular powering and gcd; no irreducible factor is needed.

There is also a simultaneous interpretation in the depth vector. For any fixed independent candidate row set \(C\), writing its depths as \(t_j\), it is a scaled lattice basis exactly on the region
\[
                  h_i-t_j\le v_p((B_iC^{-1})_j)
                       \quad\text{for all nonzero entries}.              \tag{6}
\]
If the inequalities hold, all the scaled rows lie in the selected span, and the opposite inclusion is automatic. On every face specified by which inequalities of (6) are tight, \(W\) is constant and \(\delta\) is affine in the depths. This describes all integral depth vectors by finitely many difference-inequality cells, without claiming that the full list of cells has polynomial size. In matroid language the selected basis minimizes \(v_p(\det C)-\sum_j t_j\) over maximal minors: any other scaled determinant has at least its valuation, as the rows are integer combinations. The reductions of the normalized rows give the initial matroid, with rank loss/loops for some marks. This ordinary valued-matroid mechanism is not new; the effective calculation above keeps the binary scales out of the coefficient arrays.

## 3. Exact mass, affine anchors, and field size

In the basis of \(\Lambda_h\), reduction modulo \(p\) gives \(\kappa^n\), and the marked observations vanish precisely on the subspaces \(\ker W_{I_a}\). Their complement has (2) points over any field extension of cardinality \(Q\): inclusion-exclusion applies and an intersection has codimension equal to the rank of the concatenated row arrays. For scalar marks this is the usual finite-field arrangement characteristic polynomial, with ambient dimension \(n\), including zero/dependent rows in the inclusion-exclusion presentation. Higher-dimensional marked blocks require only the same subspace-arrangement count.

The base change to an unramified extension preserves the uniformizer \(p\), the row-basis identities, and all indicated valuations. The index changes from \(q^\delta\) to \(Q^\delta\). Since all \(h_i\le\ell-1\) and the input rows are integral, \(p^\ell O^n\subset p\Lambda_h\). Thus every residue vector in \(\Lambda_h/p\Lambda_h\) corresponds to the same \(Q^{n\ell-\delta-n}\) points modulo \(p^\ell\). This proves (3). A tightening at rows \(I\) requires \(W_I y=0\) on that residue vector and hence has index ratio \(Q^{\operatorname{rank}W_I}\); equivalently it is the asserted difference of \(\delta\)'s. A zero group matrix makes (1) impossible in any unramified extension. If all matrices are nonzero, each bad subspace has at most \(Q^{n-1}\) points, so a residue field strictly larger than the number of groups suffices. This argument does not construct or assume a small description of a new extension field when its presentation is not given.

For affine observations in \(n-1\) variables, homogenize using an input coordinate \(x_0\), test all other rows homogeneously, and append the singleton unit mark \(x_0\bmod p\ne0\) at depth zero. The count with \(x_0=1\) modulo \(p^\ell\) is
\[
                       Q^{(n-1)\ell-\delta-(n-1)}\frac{P(Q)}{Q-1}.         \tag{7}
\]
In fact each affine solution corresponds to \((Q-1)Q^{\ell-1}\) homogeneous points of this open chart, by multiplying all coordinates by a unit. If the anchor row is zero on the leading lattice the count is simply zero. If it is nonzero, projection of the lattice onto \(x_0\) is surjective onto \(O\), since one prime-to-\(p\) value suffices for an \(O\)-linear map. Subtracting a lattice lift of every possible anchor identifies the quotient with that by its kernel in \(O^{n-1}\). This kernel contains \(p^{\ell-1}O^{n-1}\); thus \(\delta\le(n-1)(\ell-1)\) and the exponent in (7) is nonnegative. The division by \(Q-1\) is exact already on the residue complement, by its free global scaling action. This covers inhomogeneous right-hand sides and affine directions without making a vector count and a projective count interchangeable.

An exact compact witness, when residual \(y\) has been found over a field with a supplied representation, is \(C^{-1}\operatorname{diag}(p^{t_j})\widetilde y\), using arbitrary integral lifts of the residues. Its finite-depth structure and its observed residues are certified directly by the basis formula. For the affine chart divide that expression by its unit coordinate \(x_0\). The compact representation, the exponent in (3), and intrinsic ranks remain meaningful even when writing an explicit residue modulo \(p^\ell\) would require too many bits.

There is an elementary field-size boundary. For \(Q=2\) and singleton marks the only nonzero scalar is \(1\), so a single residual Gaussian solve gives either no solution or exactly \(2^{n-r}\) residual points, with \(r\) its row rank. For any fixed \(Q\ge3\), take all depths zero, variables indexed by graph vertices, and one scalar mark \(x_u-x_v\ne0\) per edge. The residual problem is exactly proper \(Q\)-coloring, with NP-complete existence and \(\#\mathrm P\)-complete counting (using ordinary polynomial-time counting reductions). For decision, the reduction from three colors to any fixed greater number joins a new clique of size \(Q-3\) to the whole original graph. Membership in these classes uses guessing a residue vector, which has polynomial bit length. Over \(Q=2\) with blocks of size two, give each vertex two coordinates and mark the pair of coordinate differences at each edge. This is four-coloring, so the singleton restriction in the binary algorithm is essential. These hardness claims concern residual output, not exponentially long expanded powers in (3).

## 4. Forests of two-coordinate observations

Assume each marked block of \(W\) uses at most two **basis coordinates**, taking the union of supports of its rows. On these \(n\) coordinates make a simple graph by inserting one edge for each distinct pair that occurs. Unary blocks stay at their vertices; multiple blocks on an edge are allowed. This hypothesis concerns the actual displayed compressed basis; it is not a claim about finding an optimal change of basis over \(\kappa\).

**Theorem B (positive direction).** If this simple support graph is a forest, compute \(P(Q)\) exactly in polynomial bit time in the displayed data, including \(\log Q\), when the field is supplied in a polynomial-basis representation. There is no enumeration over its \(Q\) elements.

First reject a zero block. A unary block merely requires its coordinate to be nonzero. In a two-coordinate block the bad set is the kernel of a homogeneous matrix on a two-dimensional space. It has rank one or two (rank zero was rejected). For each edge, merge the simultaneous tests by counting allowed values of the child coordinate in the two states zero/nonzero, for a fixed parent coordinate in either state. Homogeneity makes the count independent of the chosen nonzero parent value. If either coordinate is zero, each block test passes or fails uniformly within the indicated state pair; test the representatives \(0,1\). When both coordinates are nonzero, the kernel of a nonzero block is either empty in that region or supplies a single forbidden nonzero ratio \(x_{\rm child}/x_{\rm parent}\). Compute it by one nonzero denominator from any row that has a child coefficient and check it against all the block rows. A rank-two kernel supplies no forbidden nonzero ratio; a coordinate-axis kernel does not either. The total allowed count in the nonzero child state is \(Q-1\) minus the number of distinct forbidden ratios for that parent state. When the parent is zero and the child allowed nonzero the count is \(Q-1\), and when the child is zero its state has one value if allowed.

Root each component. For a fixed value of its root, the count of legal assignments in the subtree depends only on whether the value is zero or not. A leaf starts with the unary indicator. For a vertex \(v\) in state \(s\), multiply its unary indicator by
\[
              \prod_{\text{children }u}\;\sum_{t\in\{0,1\}}
                     E_{vu}(s,t)\,N_u(t),
\]
where \(E_{vu}\) is the just-computed number of permitted child values and \(N_u(t)\) is the count for one fixed value of that state. At the root sum \(N_v(0)+(Q-1)N_v(1)\), and multiply over components. This proves the claim by induction because conditioned on the root value, subtrees are independent. All integer counts have at most \(O(n\log Q)\) bits. Field operations, ratio comparison, and duplicate removal are polynomial in the input sizes. Equations (3), (7) then give the compact higher-depth counts. The argument is a two-orbit transfer (multiplication by nonzero scalars); it is stronger than a fixed-small-alphabet enumeration of separator values.

## 5. A single cycle with always-feasible count hardness

We now take a supplied field \(\kappa=\mathbb F_{2^D}\) of variable, explicitly written degree \(D\), and all depths zero. The hard instances have singleton marks, one cycle as their simple support graph, at most two ratio marks per edge, and also the unary marks \(y_i\ne0\). At depth zero the original coordinates are already a valid residual basis, and the pivot rule of Section 2 can choose that basis. The corresponding integral input rows are obtained by lifting the field coefficients in the power basis, so no nonlinearity or additional condition is hidden in the reduction.

**Theorem C (sharp boundary).** Exact residual counting for these instances is \(\#\mathrm P\)-complete under a single-query metric reduction, even on instances with at least one solution. The reduction is not parsimonious. Here a metric reduction allows polynomial-time preprocessing and a polynomial-time numerical transformation of the single queried count.

Let the oriented cycle have \(s\ge3\) edges. For edge \(i\), list at most two nonzero forbidden ratios \(S_i\subseteq\kappa^\times\), imposing \(y_{i+1}-a y_i\ne0\) for each \(a\in S_i\); use \(y_{s+1}=y_1\). Write \(G=\kappa^\times\), \(g=Q-1\), and let
\[
               H=\#\{(a_i)\in\prod_i S_i:\;\textstyle\prod_i a_i=1\}.
\]
The number \(N\) of permitted assignments of all the \(y_i\ne0\) is exactly
\[
 N=\prod_i(g-|S_i|)-(-1)^s\prod_i |S_i|+(-1)^s g H.                        \tag{8}
\]
Indeed, repeatedly following the ratios determines the full tuple from \(y_1\) and the ratio tuple, and the one closing condition is that the product of allowed ratios is \(1\). In \(\mathbb Z[G]\), let \(U=\sum_{a\in G}[a]\) and \(V_i=\sum_{a\in S_i}[a]\). There are \(g\) choices of \(y_1\), and the coefficient of identity of \(\prod_i(U-V_i)\) counts the allowed ratio tuples. Any product term with a \(U\) factor is a multiple of \(U\), because \(U [a]=U\). Their total augmentation is \(\prod_i(g-|S_i|)-(-1)^s\prod_i|S_i|\), hence their identity coefficient is this number divided by \(g\). The remaining term contributes \((-1)^s H\). This proves (8) and an exact recovery of \(H\) from \(N\). In particular, if every edge forbids just one ratio, then \(H\) is a single product-equality indicator and the cycle count is polynomial-bit computable. The boundary already occurs when a second forbidden ratio per edge is permitted.

Here is a count-preserving construction of the forbidden-product problem \(H\), avoiding the use of large-order field generators, discrete logarithms, or a search for a special prime. Start with a 3-CNF having \(m\ge1\) non-tautological clauses, each without repeated literals and with at most three literals. Repeated literals and tautologies may be removed without changing satisfaction, and unused variables contribute a recorded factor \(2\) each. Trivial empty-formula cases can be evaluated in preprocessing. Counting for such formulas is \(\#\mathrm P\)-hard: the familiar gate-by-gate conversion of a Boolean verification circuit to clauses of size at most three encodes each gate output by its truth table so the extension to wire variables is unique, and fixes the final output to true. For example \(z=x\wedge y\) uses \((\neg z\lor x),(\neg z\lor y),(z\lor\neg x\lor\neg y)\); OR and NOT have corresponding constant-size encodings.

Choose distinct monic irreducibles \(g_j(X)\in\mathbb F_2[X]\), one per clause, of a common degree \(d_0=O(\log(m+2))\). They can be obtained by enumerating candidates of this degree and testing by Frobenius gcds. There are at least
\[
                \frac{2^{d_0}-\sum_{e\le d_0/2}2^e}{d_0}
\]
such polynomials: elements of degree less than \(d_0\) in \(\mathbb F_{2^{d_0}}\) lie in proper subfields of degrees at most \(d_0/2\), and a full-degree element has \(d_0\) conjugates. For instance \(d_0=2\lceil\log_2(m+2)\rceil+2\) makes the bound greater than \(m\), and the enumeration is polynomial.

For a variable, give a two-option stage whose true option is the product of \(g_j\)'s for clauses containing its positive literal and whose false option uses the negative literal. These two polynomials differ: their prime supports are disjoint (no clause is tautological), and one is nonempty for each retained variable. For each clause \(j\), give two independent slack stages \(\{1,g_j\}\) and \(\{1,g_j^2\}\). Set \(T=\prod_j g_j^4\). If a truth choice satisfies \(u_j\) literals in clause \(j\), then \(0\le u_j\le3\) and the slack can contribute exactly \(4-u_j\) iff \(u_j\ge1\), in which case the two slack bits are unique. Thus by unique factorization the number of stage products equal to \(T\) is the number of satisfying assignments to the retained variables.

Take a power of two \(D>6md_0\), also large enough that \(2^D\) exceeds the total number of intended marks. Let \(\alpha\) have degree \(D\) over \(\mathbb F_2\) and use \(\mathbb F_2(\alpha)\). All stage choices and their products have degree at most \(6md_0\); the target has degree \(4md_0\). Consequently the product equals \(T\) if and only if its evaluation at \(\alpha\) equals \(T(\alpha)\). Every factor is nonzero at \(\alpha\), and the two options in each stage remain distinct. Use their evaluated values as \(S_i\), and append the singleton stage \(\{T(\alpha)^{-1}\}\). The forbidden-product count \(H\) is exactly the previously obtained count. If necessary pad with singleton stages \(\{1\}\) to have at least three edges. The known unused-variable factor can be restored during numerical postprocessing.

For clarity, a degree-\(D\) field presentation is deterministically constructible here. Build repeated quadratic extensions starting at \(\mathbb F_2\). In each field choose an element \(a\) of trace one to \(\mathbb F_2\) by testing the written basis (trace is nonzero for a finite separable extension). The polynomial \(X^2+X+a\) is irreducible, since the image of \(x^2+x\) is the trace-zero hyperplane, by its kernel of size two. Arithmetic in the tower has size polynomial in \(D\). At the final step its quadratic root is outside the previous field, and has degree \(D\) over \(\mathbb F_2\) since every proper divisor of the power of two \(D\) divides \(D/2\). Its monic minimal polynomial is computed by the first linear dependency of its power vectors over \(\mathbb F_2\). This yields the required explicit field; use the same coefficients lifted to \(\mathbb Z\) for the unramified input. No general deterministic irreducible-construction claim for varying primes is needed.

The cycle sets \(S_i\), field presentation, and every count in (8) have polynomial bit length. A residue assignment has a polynomial-size certificate, so the count is in \(\#\mathrm P\). Finally every mark is exclusion of a **proper** hyperplane, and there are fewer of them than \(Q\); their union cannot cover \(\kappa^s\). Thus every instance submitted to the counting oracle is feasible, regardless of the answer to the encoded satisfiability question. The subtraction in (8) is necessary for the reduction, which is not a decision hardness claim for this promised family. If the residue field is fixed rather than explicitly growing, a plain constant-domain dynamic program counts on a cycle; the variable field size and its written gain labels are essential.

## 6. A binary-depth check and limits

For example, write \(H\) in binary and choose \(a\ge0\), \(H\ge a\). For observations \(x,\ x+p^a y,\ y\) at depths \(H,\ H,\ H-a\), with all singleton marks, the lattice has index exponent \(2H-a\); its residual forms are \(u,u+v,v\). The complement has \((Q-1)(Q-2)\) points. Raising the middle depth by one increases the index exponent by one and enforces \(u+v=0\) at the earlier level; at the new leading level the marked forms are equivalent to \(u,w,-u\), giving \((Q-1)^2\) points. This jump is real at every \(H\), including exponents such as \(H=2^{1000}\) that are never expanded. The finite replays independently check whole small quotient rings, exact index/rank and affine identities, forest counts, and the multiplicative cycle/product construction.

The finite-field method, valued initial matrices, and transfer on a tree are known ingredients. What is computed here is a single all-depth mixed-characteristic representation with explicit coefficient bit bounds and exact finite mass. The support boundary is in the chosen representation and only for blocks that involve at most two coordinates. Nothing claims polynomial counting on arbitrary residual graphs, an algorithm of running time polynomial in an unwritten field presentation, or an archimedean analogue.
