# The delayed corner law at the critical sparse local-ring rank threshold

At the critical sparsity of a finite-field matrix, a bounded number of zero rows and zero columns survive. In a supplied sparse lift with independent higher digits, the entries at intersections of those rows and columns ordinarily have no direct randomness. They nevertheless become Haar-random **one digit later** through the invertible part of the matrix. We give a total-variation reduction of every higher Smith layer to four first-digit counts, uniformly even when the ring depth grows. This differs from merely giving a lower bound on corank or applying ordinary universality to the first lift.

All input distributions and the finite rings are specified. This is a forward random-matrix theorem and does not involve hidden inputs, decoding, or any deployed system.

## 1. Model and result

Let \(F\) be a fixed finite field of size \(q\), and let the row and column sizes be \(n,m=n+u\) for a fixed integer \(u\). Fix \(s\in\mathbb R\) and take
\[
  \alpha_n=(\log n+s+o(1))/n,\qquad
  \beta_n\longrightarrow0,\qquad n\beta_n\longrightarrow\infty.
\]
The supplied first-digit matrix \(A_0\) has independent entries: zero with probability \(1-\alpha_n\), and otherwise drawn from a law \(\nu_{ij}\) on \(F^\times\). The \(\nu_{ij}\) may vary with the position and \(n\). Assume for a fixed \(\eta>0\)
\[
      \operatorname{Re}\mathbb E_{\nu_{ij}}\chi(a)\le 1-\eta
      \quad\text{for every nontrivial additive character \(\chi\) of \(F\)}.
  \tag{1}
\]
This includes uniform nonzero entries over any \(F\), and arbitrary nonzero laws, including deterministic nonzero values, over a prime field.

Let \(R\) be a complete discrete valuation ring with uniformizer \(\pi\) and residue field \(F\), or any quotient of such a ring by \((\pi^e)\). Haar in a finite ring means uniform. Let \(A\) have residue \(A_0\); given \(A_0\), lift positions independently. At each nonzero residue use the uniform law on its entire fiber. At each zero residue use \(0\) with probability \(1-\beta_n\), otherwise use \(\pi U\) for Haar \(U\in R\). The Bernoulli choices at zero positions are called active masks, independent of the corresponding Haar values. For instance, the model where every entry is independently \(0\) or Haar in \(R\), with Haar probability \(\alpha_n q/(q-1)\), is included: its conditional \(\beta_n\) is \(\alpha_n/((q-1)(1-\alpha_n))\).

Let \(r,c\) be the counts of zero rows and zero columns of \(A_0\). Remove those rows and columns to form its residue core. Write \(h\) for the rank of the core, and
\[
                     a=n-r-h,\qquad b=m-c-h.
\]
Use any deterministic rule based on the residue core to choose an invertible \(h\)-by-\(h\) pivot minor, and eliminate its lift from \(A\). The remaining \((r+a)\)-by-\((c+b)\) matrix \(S(A)\) is a Schur complement. Place the isolated rows and columns first, then the nonpivot core rows and columns. Its entries lie in \(\pi R\).

**Theorem.** In total variation, jointly with \(A_0\), \(S(A)\) is \(o(1)\) away from a matrix \(S^*\) with independent entries as follows:
\[
  S^*=\begin{pmatrix}
       \pi^2 H_{r,c} & \pi H_{r,b}\\
       \pi H_{a,c} & \pi H_{a,b}
      \end{pmatrix}.
  \tag{2}
\]
Here the four \(H\)'s are independent Haar blocks given \(A_0\), of the indicated sizes, independent also of \(A_0\) except through dimensions. The \(o(1)\) is uniform in the allowed position laws, in the chosen pivot rule, and over the full discrete valuation rings and quotient depths with residue field \(F\). Equivalently the conditional TV distance, averaged over \(A_0\), tends to zero. The conditional assertion does not require an asymptotic formula for the first-digit rank. The two conditions on \(\beta_n\) are necessary for this all-depth reference law, even for uniform nonzero residue entries.

This gives an explicit layer transition for the Smith data. Divide the reference (2) by one factor of \(\pi\), using the quotient with depth decreased by one if necessary. The first digit has a zero \(r\times c\) block. If \(j_1\) is the rank of its \(r\times b\) upper-right block and \(j_2\) that of the \(a\times c\) lower-left block, then its rank has law
\[
               j=j_1+j_2+\operatorname{rank} H'_{a-j_2,b-j_1},
  \tag{3}
\]
with \(H'\) uniform over the residue field conditional on \(j_1,j_2\). After \(h\) valuation-zero pivots and \(j\) valuation-one pivots, all remaining Smith data have the law of \(\pi^2\) times a fresh Haar matrix of dimensions \(r+a-j,c+b-j\), with the usual cap for quotient rings. For depth one the residue rank is all that is present; for depth two the last matrix is zero.

For depth at least two, the expected conditional TV gap between the first divided Schur digit and a completely Haar first divided digit tends to
\[
                     \mathbb E[1-q^{-R_0 C_0}]>0,\qquad
      R_0,C_0\ \text{independent }\operatorname{Poisson}(e^{-s}).
  \tag{4}
\]
Thus the statement is not an ordinary Haar comparison given first-digit rank. The delay concerns the isolated-row and isolated-column corner in the displayed normalization, not every entry of a residual matrix under arbitrary row and column operations.

**Unconditional law.** The counts \((r,c)\) converge to \((R_0,C_0)\) in (4). Given their values, put \(v=u+r-c\). The remaining deficits \((a,b)\) converge in law to the Haar finite-field rectangular rank deficits with \(b-a=v\). Explicitly, for nonnegative integers \(a,b\) with this difference, their conditional limiting mass is
\[
             q^{-ab}\frac{\prod_{j\ge1}(1-q^{-j})}
                      {\prod_{j=1}^{a}(1-q^{-j})
                       \prod_{j=1}^{b}(1-q^{-j})}.
   \tag{5}
\]
These mixings and (2)–(3) give an unconditional reference for the complete nonunit Smith profile, with total variation \(o(1)\), uniformly in depth. One may append the \(h=n-r-a\) unit pivots. Section 5 proves the first-digit assertion for the heterogeneous residue laws (1); the iid special cases have earlier finite-field precedents.


## 2. Three residue estimates

All estimates here also hold for either dimension \(n+O(1)\), uniformly over bounded offsets. Write \(|v|_0\) for the number of nonzero coordinates of a vector over \(F\).

**(i) First-digit defects are tight, with no other short kernel vectors.** There is \(\delta>0\) such that, with probability \(1-o(1)\), every right kernel vector with support at most \(\delta n\) is supported on the actual zero columns. The analogous statement holds on the left. The dimensions of both kernels are tight.

Here is a proof, with the high-support part included for tightness. For a fixed vector \(v\) of support size \(k\), entries of \(A_0v\) are independent across rows. The probability \(p_i\) of a zero in a row lies between \((1-\alpha_n)^k\) and
\[
 (1-\alpha_n)^k+\binom{k}{2}\alpha_n^2.
\]
The upper bound uses that exactly one selected nonzero entry cannot sum to zero. For \(k\le n/\log^2 n\) this gives \(p_i\le\exp(-k\alpha_n+Ck^2\alpha_n^2)\). Then summing the zero-vector-image probabilities over \(\binom{m}{k}(q-1)^k\) vectors costs at most \(C_1^k/k!\). To require also that at least one column in the support is nonzero, a row must contain at least two of the selected entries. A union bound on that row instead gives \(C_2(\log^2n/n)k^2 C_1^k/k!\), whose sum tends to zero.

For \(n/\log^2n<k\le \epsilon n/\log n\), the chance of exactly one selection is at least \(c_\epsilon k\alpha_n\). The resulting negative exponent is of order \(k\log n\), dominating the support entropy \(O(k\log\log n)\). For \(\epsilon n/\log n\le k\le\delta n\), Fourier inversion and (1) give
\[
                  p_i\le q^{-1}+(1-q^{-1})e^{-c_0\alpha_n k},
  \tag{6}
\]
since the characteristic factor of each nonzero coefficient has modulus at most \(e^{-c_0\alpha_n}\) for all large \(n\). This gives a fixed row gap from one. Taking \(\delta\) small compared with that gap, the count of supports of size up to \(\delta n\) and their values is \(e^{o_\delta(1)n}\), so this entire range contributes \(o(1)\).

To bound the remaining contribution to the first moment of \(|\ker A_0|\), view the coefficient vector as a uniform \(V\in F^m\). For each row \(i\) and each nontrivial character \(\chi\), put
\(g_{ij}(V_j)=1-\operatorname{Re}\mathbb E_{\nu_{ij}}\chi(V_j a)\). The variables lie in \([0,2]\), are independent within each row's sum, and have mean one because \(a\ne0\). Hoeffding's inequality and a union bound show
\[
       \sum_j g_{ij}(V_j)\ge m-n/\log n
\]
for every row and character except on a set of uniform probability \(O(nq)\exp(-c n/\log^2 n)\). On this good set each nontrivial row characteristic product has modulus \(O(n^{-1})\), by \(\log|1+\alpha_n(z-1)|\le-\alpha_n(1-\operatorname{Re} z)+O(\alpha_n^2)\), uniformly for \(|z|\le1\). Hence \(\prod_i(q p_i)=O(1)\). On the bad set with \(|V|_0\ge\delta n\), (6) bounds that product by \(\exp(O(n^{1-\varepsilon_0}))\) for fixed \(\varepsilon_0>0\), so its weighted contribution is \(o(1)\). The fixed factor \(q^{m-n}=q^u\) does not affect tightness. This proves \(\mathbb E|\ker A_0|=O(1)\), and likewise for the transpose, with the preceding estimates proving the claimed support exclusions. Applied after embedding core vectors into the original matrix, the exclusions say that all nonzero vectors in each core kernel have support \(>\delta n\) with high probability.

**(ii) A sparse vector independently drawn at the critical rate has no sparse approximate preimage.** Let \(M\) be an unconditioned first-digit matrix of the above type with both sizes \(n+O(1)\). Let \(x\) have independent entries with law \((1-\gamma_n)\delta_0+\gamma_n\operatorname{Unif}(F)\), independent of \(M\), where \(\gamma_n\to0\) and \(n\gamma_n\to\infty\). For each fixed \(K\), possibly shrinking \(\delta>0\),
\[
      \Pr\{\exists w:\ |w|_0\le\delta n,\ 
                    |Mw-x|_0\le K\}=o(1).
  \tag{7}
\]
The low-activity part of this assertion requires one extra observation: if \(|x|_0>K\), a prospective approximate match must have at least one *nonzero* matching coordinate. The event \(|x|_0\le K\) itself has probability \(o(1)\) from \(n\gamma_n\to\infty\).

For a fixed \(w\) of support \(k\), the row match probability is \((1-\gamma_n)p_i+\gamma_n/q\); the failure indicators are independent. For \(k\le n/\log^2 n\), match probabilities are at least a fixed positive constant, deficits are \(O(k\log n/n+\gamma_n)\), and their product is at most \(C^k n^{-k}\exp(-\epsilon_1 n\gamma_n)\) for some \(\epsilon_1>0\). The last assertion follows from the small-\(k\) expansion in (i) and \(p_i-1/q\) being bounded below by a positive constant. Allowing up to \(K\) mismatches multiplies the bound by at most \(C_K(1+k\log n+n\gamma_n)^K\), by summing products of mismatch odds. This suffices when \(n\gamma_n>\log^2 n\), since the additional exponential defeats that prefactor after summing \(\sum_k C_2^k(k+1)^K/k!\).

When \(n\gamma_n\le\log^2 n\) and \(|x|_0>K\), mark a row where \(x_i=(Mw)_i\ne0\). Its probability is at most \(\gamma_n k\alpha_n\) by independence and the union bound for any active input. The other rows have the same estimates as before, losing at most a constant from removing the marked row; we may discard the additional exponential. Summing over the marked row costs \(O(k\gamma_n\log n)\), which is at most \(O(k\log^3 n/n)\). This kills the factor of \(\log^{2K}n\) and all \(k\)-factors are summable against \(C_2^k/k!\). The case \(k=0\) cannot have a nonzero matching row. For the larger \(k\le\delta n\), allowing at most \(K\) mismatches costs a factor \(O(n^K)\) for choosing those rows. A match is bounded by \(\max(p_i,1/q)\), so the two exponential gaps in (i) still dominate. This proves (7) without any comparison of \(n\gamma_n\) to \(\log n\) or \(\log\log n\).

**(iii) Isolates have a positive-probability zero-count reference.** The joint factorial moments of the numbers of zero lines are
\[
       \mathbb E[(r)_i(c)_j]=(n)_i(m)_j
                      (1-\alpha_n)^{im+jn-ij}
           \ \longrightarrow\ e^{-s(i+j)} .
\]
These determine independent Poisson limits, for example by the factorial moment method; the marginals are binomial with uniformly bounded exponential moments, and Cauchy–Schwarz gives that property for their joint sum. In particular the probability of no zero rows or columns in an unconditioned matrix of bounded dimension offsets tends to a positive constant. Conditional on designated sets being exactly the isolates, the remaining core has the law of the unconditioned core restricted to no zero rows or columns. This uses only the independence of the entry indicators. Hence (7), applied to that core and independent \(x\), still holds with \(o(1)\) uniformly over designated sets of bounded sizes and allowed position laws: divide its unconditional bound by the probability of no extra isolates. It does not require any conditional limit theorem for the rank of the core.

## 3. The exact marked Schur expression

Fix a residue outcome and reorder its core rows and columns at the selected pivot. Write the full core lift as
\[
        \begin{pmatrix}P&B\\C&D\end{pmatrix},\qquad P\text{ invertible}.
\]
The columns and rows at the zero residue lines are \(\pi X\) and \(\pi Y\); split them into pivot and nonpivot portions \(X_1,X_2\) and \(Y_1,Y_2\). Thus \(X\) has one column per isolated column, with rows indexed by the core rows, and \(Y\) has one row per isolated row, with columns indexed by the core columns. The isolated corner is \(\pi Z\). All these vectors and matrices before multiplication by \(\pi\) use independent active masks at rate \(\beta_n\) and otherwise zero, with independent Haar values at the active cells. They are independent of the core lift given the residue matrix. Eliminating \(P\) gives exactly
\[
 S(A)=
 \begin{pmatrix}
 \pi Z-\pi^2Y_1P^{-1}X_1
            & \pi(Y_2-Y_1P^{-1}B)\\
 \pi(X_2-CP^{-1}X_1) & D-CP^{-1}B
 \end{pmatrix}.
  \tag{8}
\]
The probability of any active corner entry is at most \(rc\beta_n=o(1)\) at bounded \(r,c\). Hence we may discard \(\pi Z\) at that cost. Let
\[
 U_*=[-CP^{-1},\,I],\qquad
 V_*=\begin{bmatrix}-P^{-1}B\\ I\end{bmatrix},\qquad
 W_*=\begin{bmatrix}P^{-1}X_1\\0\end{bmatrix}.
\]
The residue rows of \(U_*\) and columns of \(V_*\) are full bases for the left and right core kernels. We use bars for reduction modulo \(\pi\).

We first justify the bottom-right law. Condition on the core mask as well as its residue. All entries at nonzero residues are active; each zero residue is optionally active at rate \(\beta_n\). For an increment at any successive digit level \(\pi^\ell\) with \(\ell\ge1\), the change of \(D-CP^{-1}B\) in the corresponding graded layer is
\[
                   \bar U_*\,(\Delta\bar A_{\rm core})\,\bar V_* .
  \tag{9}
\]
Here \(\Delta\bar A_{\rm core}\) records that level's increments; the formula follows from the first-order inverse identity, since \(\pi^{2\ell}\) vanishes at this level. If \(a,b\) are bounded and both residue kernels have the delocalization property (i), each nonzero linear functional on the target of (9) induces a coefficient matrix with at least \(\delta n\) nonzero positions. Indeed that coefficient matrix is of the form \(\bar U_*^{\mathsf T} F_*\bar V_*^{\mathsf T}\), is nonzero by full basis ranks, and any one of its nonzero columns is a left-kernel vector. The probability every such nonzero position misses the mask is at most \((1-\beta_n)^{\delta n}=o(1)\), even if those positions include always-active nonzero residues. A union bound over \(q^{ab}-1\) functionals shows (9) is onto with probability \(1-o(1)\). On this event the independent higher digits make the core Schur complement exactly Haar on \(\pi R^{a\times b}\): condition on the entire previous entry layer, use the surjective linear map at the next layer, and induct. The resulting statement is uniform in depth because surjectivity only depends on the residue and mask, and in the complete ring follows by all its finite projections. This is the same linearization mechanism as the [residue-tangent test](local-ring-tangent-cokernel-lifting.md), here applied to sparse random masks and a random residue matrix.

The bottom-left law, conditional on the **entire** core lift, is \(\pi U_* X\). A union bound over nonzero vector combinations of rows of \(\bar U_*\) shows that, with conditional probability \(1-o(1)\), every independent column mask exposes a full rank coefficient map. Each functional has support \(>\delta n\) and is hit with probability at least \(1-(1-\beta_n)^{\delta n}\). On a full-rank mask the linear map is onto over \(R\) itself by a unit minor; the Haar image is exact and independent across isolated columns. The bounds here depend only on bounded \(a,c\) and the residue delocalization, not on the actual core lift.

The top blocks require a stronger assertion than separate mixing. For every \(u_0\in F^b,v_0\in F^c\) with \(v_0\ne0\), let
\(w=\bar V_*u_0+\bar W_*v_0\). In the selected pivot rows, the residue core applied to \(w\) equals \(\bar X v_0\):
multiplication by \(\bar V_*\) vanishes, and multiplication by \(\bar W_*\) equals that vector on the pivot rows. Therefore if \(w\) is short, the core maps a short vector to within \(a\) coordinates of \(\bar Xv_0\). Given the isolate sets, this latter vector is independent of the residue core and has iid entries of the type in (7), with \(\gamma_n=1-(1-\beta_n)^{|v_0|_0}\). This identity holds because a nonzero field coefficient times a Haar scalar is Haar, and any nonempty sum of independent Haar increments is Haar. For bounded \(a,b,c\), (7) and (iii), followed by the finite union over \(v_0\ne0\), show that with joint probability \(1-o(1)\) every such \(w\) has support \(>\delta n\). The requirement does not depend on the pivot rule: a bad \(w\) always gives the same permitted Hamming discrepancy. If \(v_0=0,u_0\ne0\), delocalization of the right core kernel already gives the same lower bound. Thus all nonzero combinations of columns of \([\bar V_*,\bar W_*]\) have large support.

Conditional now on the entire core and \(X\), draw the masks of \(Y\). On the good joint event just obtained, with probability \(1-o(1)\) every row mask hits the support of every nonzero combination of \([\bar V_*,\bar W_*]\). On each such mask the map
\[
                               Y\longmapsto (Y V_*,\,Y W_*)
\]
is onto over \(R\) in each row and has exactly the independent Haar law on its two output blocks. The upper-right and upper-left Schur entries are \(\pi Y V_*\) and \(-\pi^2 Y W_*\) after discarding \(Z\). The extra \(\pi\) in the latter is from two independent border lifts, not from imposing a zero on every higher corner digit. This obtains the joint top law, not merely uniformity of each separately.

## 4. Passing to conditional TV and to Smith data

The residue kernel dimensions, hence \(r,c,a,b\), are tight by (i); bound them first by an arbitrary fixed \(K\). The delocalization exceptions are \(o(1)\), as are the failure probabilities of the mask tests above on that bounded regime. For the only good event also depending on \(X\), (7) controls the integrated exception uniformly through (iii). Start by substituting the independent reference top blocks conditional on the actual core and \(X\). Then substitute the bottom-left block conditional on the actual core alone, and finally substitute the bottom-right block. The triangle inequality for mixed laws bounds total variation by the sum of the conditional exceptional probabilities, without conditioning the earlier blocks on any later success event. Discarding \(\pi Z\) has cost \(o(1)\) as above. Let \(K\to\infty\) using the uniform tightness estimate, yielding (2) jointly with the full residue.

To verify (3), condition on the two off-corner ranks of the first divided digit. Their input and output blocks are disjoint. Normalize their pivot minors in those blocks, eliminate their pivot rows and columns, and retain the \((a-j_2)\)-by-\((b-j_1)\) complementary block of the bottom-right Haar part. The eliminated blocks have respectively \(j_1,j_2\) pivots; the complementary block remains Haar, since it is a fixed full-coordinate projection of that independent Haar block after the changes of basis. This proves the rank formula. Conditional on the whole first divided digit of (2), all its higher entries are Haar above that digit, including at the specially zero corner. An invertible-minor Schur reduction for a matrix with all higher digits free leaves an exactly Haar next residual block, as follows either from (9) with full mask or by conditioning on the upper and left portions and translating the lower-right entries. This gives the rest of the Smith valuation law. Elimination of \(P\) accounts for the \(h\) original unit pivots. Finally the TV distance between uniform on the first-digit subspace with the \(r c\) corner entries fixed zero and uniform on the full first-digit space is exactly \(1-q^{-rc}\). By (2), (iii) and boundedness this gives (4).

Both assumptions on \(\beta_n\) are necessary for this specific all-depth comparison. If \(\beta_n\) is bounded below along a subsequence, on the event \(r,c\ge1\) the first digit of the corner after division by \(\pi\) is nonzero with probability at least \(\beta_n(1-1/q)\) at a chosen corner entry, because its indirect term is divisible by \(\pi^2\). The reference first corner digit is identically zero. If \(n\beta_n\) stays bounded along a subsequence, take the complete DVR and again use \(r,c\ge1\). Conditional on the residue, a chosen isolated row has no active position anywhere with probability \((1-\beta_n)^m\) bounded below, so its whole Schur row is zero. The same row in the reference has probability zero of vanishing identically because it contains at least one independent \(\pi^2\)-scaled Haar entry. The event \(r,c\ge1\) has a positive limiting probability by (iii). These are failures of the reference law, not a description of the different finite-activity laws.

## 5. The residue core has the dense rectangular rank law

We prove the finite-field component used in (5), including for position-dependent \(\nu_{ij}\). Condition first on no zero rows or columns. Fix a positive integer \(\ell\), use an independent uniformly distributed coefficient matrix \(V\in F^{m\times\ell}\) to index ordered \(\ell\)-tuples, and call it regular if every nonzero column combination has support \(>\delta n\). Take the constant \(\delta\) in (i) smaller than \(1/8\) if necessary. Let \(T_\ell(A_0)\) count all the regular \(V\)'s with \(A_0 V=0\). Such a \(V\) has independent columns. We work first with this count rather than the unfiltered moments.

For each row \(i\) and nontrivial character \(\chi\) of \(F^\ell\), write
\[
      z_{ij}(V_j)=\mathbb E_{\nu_{ij}}\chi(aV_j).
\]
As functions of the independent uniform \(V_j\)'s, these complex random variables have mean zero and modulus at most one. With probability \(1-O(nq^\ell)e^{-c n/\log^4n}\), every sum \(\sum_j z_{ij}\) has absolute value at most \(n/\log^2 n\); apply Hoeffding separately to real and imaginary parts and take a union bound. Call these \(V\)'s typical. They are all regular for large \(n\): for a character specified by a nonzero column combination, each vanishing coordinate of that combination has \(z_{ij}=1\), and \(1-\operatorname{Re}z_{ij}\le2\) at each of its other coordinates.

Let \(J\) be a supplied set of \(j\) columns for fixed \(j\). Freeze them to zero at cost \((1-\alpha_n)^{nj}\). For typical \(V\), on the remaining columns every nontrivial row characteristic product has the uniform complex asymptotic
\[
      \prod_{k\notin J}(1-\alpha_n+\alpha_n z_{ik})
        =\exp\{-\alpha_n(m-j)+o(1)\}
        =(e^{-s}+o(1))/n.
\]
This follows by the convergent logarithm series at \(1\) with uniform quadratic error \(O(n\alpha_n^2)\); removing \(j\) terms preserves the needed \(o(1)\) error. Let \(\mu=e^{-s}\). By Fourier inversion, the row probability of zero output in \(F^\ell\) is \(q^{-\ell}[1+(q^\ell-1)\mu/n+o(1/n)]\). Subtract the zero-row probability \((1-\alpha_n)^{m-j}=(\mu+o(1))/n\). The resulting probability of a nonzero row with output zero is
\[
                          q^{-\ell}[1-\mu/n+o(1/n)].
\]
Thus all rows being nonzero and \(A_0V=0\), conditional on the forced zeros, has probability \(q^{-n\ell}(e^{-\mu}+o(1))\), uniformly in \(J,V\) of the given types. Atypical regular \(V\)'s contribute \(o(q^{(m-n)\ell})\) after counting them: even with the \(j\) deletions, each nontrivial character sees at least \(\delta n-j\) nonzero row coefficients, so its product has modulus \(O(n^{-\varepsilon})\) by (1). The inflation over \(q^{-n\ell}\) is at most \(e^{O(n^{1-\varepsilon})}\), which is dominated by the atypical uniform probability. This estimate holds for every \(J\) of a given fixed size.

We can therefore sum over \(J\). For each fixed \(j\), the sum of the expectations of \(T_\ell\) over the event of no zero rows and all \(J\)-columns zero tends to \(q^{u\ell}e^{-\mu}\mu^j/j!\). Use Bonferroni with the nonnegative weight \(T_\ell\) to enforce that there are no zero columns. The fixed-order alternating bounds squeeze, as their order grows, to \(q^{u\ell}e^{-2\mu}\).

To use these filtered moments, it is not enough to cite the unweighted probability of a short kernel vector. We now remove its contribution with the moment weight. The atypical regular tuples still give \(o(1)\) by the preceding unconditioned bound. For a typical \(V\), a short kernel vector \(w\) with support \(I\), \(k=|I|\le\delta n\), imposes its nullity equation on the column cells in \(I\) alone. On the event of no isolates it also requires some active cell in these columns. Conditional on all the cells in \(I\), the other columns must hit a prescribed row target in \(F^\ell\). After removing \(I\), the row characteristic products have modulus at most
\[
      \exp\{-\alpha_n(m-n/\log^2 n-2k)+O(n\alpha_n^2)\}.
\]
Indeed the real decay in the full sum is at least \(m-n/\log^2n\) and at most \(2k\) decay is removed. Fourier inversion therefore bounds the extra constraint \(A_0V=0\) by \(q^{-n\ell} e^{O(1)}\) for \(k\le n/\log^2n\); for the remaining \(k\le\delta n\) use \(q^{-n\ell}\exp(O(n^{2\delta}))\). The former bound times the small-support sum for nonzero active columns in (i) is still \(q^{-n\ell}o(1)\); in the latter range the exponents \(-\Omega(k\log n)\) and then \(-\Omega(n)\) from (i), after counting supports, dominate \(\exp(O(n^{2\delta}))\). Count the at most \(q^{m\ell}\) typical \(V\)'s. This proves that the no-isolate, short-kernel exceptional set contributes \(o(1)\) even to the \(T_\ell\)-weighted expectation.

On the event of no isolates and no nonzero short kernel vectors, \(T_\ell\) is the full number of ordered independent \(\ell\)-tuples in the right kernel. This event has probability \(e^{-2\mu}+o(1)\), so under it the independent-tuple moments converge to \(q^{u\ell}\). These moments determine the fixed-offset Haar nullity law. For clarity, the first moment gives tightness, and the next moment gives uniform integrability for each moment by comparing the polynomials \(\prod_{j<\ell}(q^d-q^j)\) in the size \(q^d\) of the kernel. For any limiting law of its dimension \(d\), define the product generating function using the \(q\)-binomial expansion:
\[
       \mathbb E\prod_{j=0}^{d-1}(1+q^j z)
          =\sum_{\ell\ge0}
             \frac{q^{\ell(\ell-1)/2}\,q^{u\ell}}{|\operatorname{GL}_\ell(F)|}\,
                      z^\ell .
\]
The series is entire, with coefficients \(q^{-\ell^2/2+O(\ell)}\); absolute convergence justifies the expectation identity. Evaluation at \(z=-q^{-k}\) leaves a finite triangular sum over \(d\le k\) with nonzero diagonal, determining all probabilities successively. For Haar matrices the same moments are \(\prod_{j<\ell}(q^m-q^j)q^{-n\ell}\to q^{u\ell}\), so the law is the same. Equivalently count rank-\(h\) matrices by choosing two full-rank factors and dividing by \(|\operatorname{GL}_h(F)|\), giving the limit (5) with \(b-a=u\). Since the short-kernel exceptional set has conditional probability \(o(1)\), the same convergence holds just given no isolates. It holds in TV on the countable deficit set by tightness.

Return now to any specified isolate sets of bounded sizes \(r,c\). By (iii), the smaller core has a no-isolate conditional law of the same kind in dimensions \(n-r,m-c\), of offset \(u+r-c\), and with the same asymptotic intensity \(\mu\). All estimates are uniform in the residual position laws and in such sets. The preceding argument gives (5) at each bounded \(r,c\), and the Poisson tails in (iii) give joint TV convergence of the four counts. Combining with (2) by the triangle inequality and taking the appropriate Smith-data pushforward proves the unconditional reference.

## 6. Relation to earlier work

[Lee, *Sharp threshold for universality of cokernels of random matrices over finite fields*](https://arxiv.org/abs/2511.13070), and [Jung, Lee and Yu, *Sharp threshold for universality of cokernels of classical random matrix models over the p-adic integers*, §5](https://arxiv.org/abs/2603.12879), establish the leading threshold and use zero lines as critical obstructions. [Cooper, *The rank of sparse random matrices over finite fields*](https://people.inf.ethz.ch/emo/PublFiles/RankSparseRandMatr_RSA10_97.pdf) is a precedent for counting sparse dependencies through the first digit. [Cooper's conditioned iid rank results over finite fields](https://onlinelibrary.wiley.com/doi/10.1002/1098-2418%28200010/12%2917%3A3/4%3C197%3A%3AAID-RSA2%3E3.0.CO%3B2-K) and his [binary result](https://onlinelibrary.wiley.com/doi/10.1002/%28SICI%291098-2418%28200003%2916%3A2%3C209%3A%3AAID-RSA6%3E3.0.CO%3B2-1) are precedents for the dense limit conditional on nonzero lines in their iid models. Section 5 treats the heterogeneous residue laws (1) by a bulk moment and two isolate exclusions, and is not needed for the conditional transfer in (2). [Shen, *Sharp threshold for universality of rational canonical forms over a finite field*, §3.3](https://arxiv.org/abs/2609.01413) gives first-digit critical obstructions and supercritical additive-window universality, not the conditional digit transfer. [Jang, Kaplan, Lee and Yu, §§2–3](https://arxiv.org/abs/2606.06993) study fixed support-pattern comparisons and limits of criteria based on residue rank. [Lvov](https://arxiv.org/abs/2601.10821) treats local-ring universality and richer invariants in different nondegeneracy regimes. The additional structure here is the marked delay, the near-preimage estimate used to decouple the two top blocks, and the conditional all-depth reference in this sparse independent lift model. We do not extend to symmetric or alternating constraints, nonbalanced extension-field residue laws, or the different finite-activity limits of the optional randomness.

**Replay.** Run `node verify-critical-sparse-delayed-corner.js`. The verifier checks the full marked Schur expression and exact block laws over small mixed- and equal-characteristic rings, the masked rank transition, isolate factorial moments, the marked nonzero-match bound, dense rank counts and weighted Bonferroni identities. The finite checks are not used in the probability limits.
