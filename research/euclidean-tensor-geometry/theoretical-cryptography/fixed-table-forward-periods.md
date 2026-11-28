# A fixed-table dichotomy for periods of finite forward convolutions

Fix an integer \(q\ge2\) and a rational probability table \(\mu\) on \(C_q=\mathbb Z/q\mathbb Z\). In each instance, a finite abelian group \(G\) of exponent dividing \(q\), directions \(a_1,\ldots,a_N\in G\), and a shift \(h\in G\) are supplied. The law to compare is
\[
                              Y=\sum_i a_i X_i ,
\]
where the \(X_i\) are independent copies of the **same fixed** \(\mu\). We are asked whether \(Y+h\) has exactly the law of \(Y\). This is a distribution identity question with all data supplied, not a question of finding a hidden shift.

**Theorem.** Fix any finite dictionary of rational scalar tables on \(C_q\). For the shift-period decision, each term may use any table in the dictionary. The decision is in deterministic polynomial time when both of the following properties hold for every table:

1. its nonzero Fourier support is closed under projection on each primary component of the dual group;
2. for every prime \(p\mid q\), its nonzero Fourier support restricted to the pure \(p\)-primary component is a subgroup.

If either property fails for any table, the shift-period decision is coNP-complete, using just that table at every position and a supplied shift of prime order. This is a classification for individual fixed tables, not just existence of a hard table. At a prime-power modulus the two conditions reduce to subgroup Fourier support, and hardness holds with all directions supported on at most four coordinates.

For exact comparison of two supplied forward laws, the all-subgroup case is polynomial for every \(q\). At prime-power or squarefree \(q\), this is an exact dichotomy: if even one table in the dictionary has non-subgroup Fourier support, exact comparison is coNP-complete. For a squarefree modulus, comparison is thus sometimes harder than testing a shift of the *same* law. The result does not classify exact comparison on all mixed prime-power moduli or block independence for all tables.

## 1. Orders of characters and known translation periods

Because the table is rational, \(\widehat\mu(\chi)\ne0\) depends only on the order of the character \(\chi\). Automorphisms of the cyclotomic field fixing the rationals permute the characters of every fixed order transitively and preserve zero. For \(q=p^e\), let \(S\subseteq\{0,\ldots,e\}\) be the orders in logarithmic notation: \(j\in S\) means the characters of order \(p^j\) have nonzero coefficient. Always \(0\in S\). The Fourier support is a subgroup exactly when \(S\) is an initial segment.

For any supplied convolution law, its Fourier support consists exactly of the characters \(\chi\) of \(G\) for which every scalar pullback \(\chi\circ a_i\) is allowed by \(\mu\). Indeed the Fourier coefficient of a sum of independent variables is the product of their coefficients. The shift test is
\[
                 Y+h\stackrel{\rm law}=Y
                \quad\Longleftrightarrow\quad
                  \chi(h)=1\ \text{for all supported }\chi.      \tag{1}
\]
When \(S\) is an initial segment, the scalar support is \(\operatorname{Ann}(W)\) for a subgroup \(W\le C_q\). The total support is then precisely \(\operatorname{Ann}(\sum_i a_i W)\) and (1) is subgroup membership. This is polynomial-time linear algebra in the supplied coordinates, via integer Smith form. It works for a dictionary with a separate subgroup \(W_i\) at each position. General forward equality in the all-subgroup case follows from the [integer-orbit identity test](integer-orbit-forward-identity.md).

For the hardness case, a witness for the complement of (1) is one supplied-coordinate character \(\chi\) for which every necessary scalar order is in \(S\) and \(\chi(h)\ne1\). This is polynomial-time verifiable. The complement of general exact equality is likewise witnessed by a character; Fourier products there can be compared in the fixed cyclotomic field. Thus both decisions lie in coNP.

## 2. Every prime-power hole yields a fixed-table hard case

If \(S\) is not an initial segment, choose \(r\ge1\) with \(r\notin S\) and \(r+1\in S\). Use the output modulus \(Q=p^{r+1}\). Any scalar character on \(C_Q\) pulls back along the natural quotient map from \(C_q\) to one of the same order. The predicate \(F(u)\) for its pullback being supported thus has exactly the properties needed:
- \(F(0)\) is true;
- \(F(u)\) is true whenever \(u\) is a unit of \(C_Q\);
- \(F(u)\) is false whenever \(u\) has valuation exactly one in \(C_Q\).

For valuations at least two no assumption is needed. This is important, since smaller orders need not all be absent or all be present.

Reduce from positive ONE-IN-THREE SAT. Use the frequency vector \((t,x_1,\ldots,x_n)\in C_Q^{n+1}\) as the character of the equally presented output group. A homogeneous linear expression \(L\) on these frequencies can be required to pass \(F\) by adding its coefficient vector as one direction, with the fixed scalar input law at that direction. Then all these tests must pass for the output Fourier coefficient to be nonzero.

For each Boolean variable, add
\[
                   F(x_i-jt)\quad(0\le j<p),
         \qquad F(x_i-jt+pt)\quad(2\le j<p).                      \tag{2}
\]
When \(t\) is a unit, there is exactly one \(j\in\{0,\ldots,p-1\}\) with \(x_i\equiv jt\pmod p\). The corresponding first test forbids valuation one, forcing \(x_i\equiv jt\pmod {p^2}\). If \(j\ge2\), the additional test would give an expression of valuation one and fail. Thus only the residues \(0,t\pmod {p^2}\) remain. Conversely exact representatives \(x_i=0\) or \(x_i=t\) satisfy all variable tests, because each tested expression is either zero or a unit.

For a clause on three variables set \(L=x_i+x_j+x_k-t\), and add \(F(L),F(pL)\). The first excludes valuation one; the second excludes valuation zero of \(L\). Hence \(L\equiv0\pmod{p^2}\). By (2) this is exactly the Boolean ONE-IN-THREE constraint: the integer coefficient of \(t\) is in \(\{-1,0,1,2\}\), and \(p^2\ge4\). Conversely for a satisfying assignment, choosing representatives exactly \(0\) and \(t\) makes every clause expression zero. Therefore there exists a supported output frequency with unit \(t\) if and only if the formula is satisfiable, without needing to characterize any lower-valuation anchor frequencies.

The queried shift is \(h=(Q/p,0,\ldots,0)\). It has order \(p\), and its phase at a frequency is \(\exp(2\pi i t/p)\), different from one exactly for unit \(t\). Equation (1) now gives shift-periodicity exactly when the formula is unsatisfiable. Every direction in (2) has at most two nonzero coordinates, and clause directions have at most four. The modulus and the scalar table do not change across instances; reduction size is polynomial. If output coordinates are required to have order \(q\) itself, embed \(C_Q\) into \(C_q\) using multiplication by \(q/Q\) in every output coordinate, and embed both the directions and the shift. Translation equality is preserved because the two laws are both pushed through this same injective map. This proves the claimed coNP-hardness. In a dictionary setting it suffices to use the one hole-bearing table for every factor.

## 3. Missing primary projections give the other hard cases

Suppose there is an allowed order with a forbidden pure prime-power part \(p^a\). Choose a divisor \(d\) of that allowed order with \(v_p(d)=a\) which is itself allowed and is minimal under divisibility among such divisors. Then both facts hold: \(p^a\) is not allowed, and every proper divisor of \(d\) with \(p\)-exponent \(a\) is not allowed. In this reduction the output group uses only primary factors of \(d\) of the indicated exponents. Scalar pullbacks are into \(C_q\) through the quotient \(C_d\), preserving character orders. CRT allows the primary linear forms in one direction to be specified independently.

Introduce a scalar anchor frequency \(t_\ell\) in \(C_{\ell^{v_\ell(d)}}\) for each prime \(\ell\mid d\). Add the one direction querying their combined character, so its order must be allowed. Query a shift of order \(p\) in the \(t_p\) coordinate, so a witness for nonperiodicity must have \(t_p\) a unit. At any such supported witness, **every** other anchor is a unit in its primary coordinate: otherwise the combined order would be a proper divisor of \(d\) with the same \(p\)-exponent. Conversely all unit anchors pass this one test.

If \(d\) contains an odd prime \(r\ne p\), reduce from graph \(r\)-colorability. Introduce one \(C_{r^{v_r(d)}}\)-frequency \(y_i\) per vertex. Each edge \(ij\) queries the combined primary vector with \(r\)-component \(y_i-y_j\) and all other components the corresponding unit anchors. By minimality of \(d\), this test passes exactly when \(y_i-y_j\) is a unit. This means precisely different colors modulo \(r\). A proper coloring yields all required tests by arbitrary lifts of its colors and unit anchors. Conversely a supported witness forces a proper coloring. For every fixed \(r\ge3\), NP-hardness follows from graph 3-colorability by joining a clique of size \(r-3\). The number of coordinates in each direction is bounded in terms of \(q\).

The only remaining possibility is \(d=p^a2^b\) with \(p\) odd and \(b\ge1\). For each Boolean variable use frequencies \(y_i\in C_{p^a}\) and \(z_i\in C_{2^b}\). Query the two mixed forms
\[
                    (y_i,z_i),\qquad(y_i-t_p,z_i-t_2).
\]
If \(z_i\) is even, the first test forbids \(y_i\) being a unit, so \(y_i\equiv0\pmod p\). If \(z_i\) is odd, the second test has even \(2\)-part and forces \(y_i\equiv t_p\pmod p\). These implications again use minimality among same-\(p\)-exponent divisors, not any hypothesis about smaller orders. The exact representatives \((0,0)\) or \((t_p,t_2)\) pass both tests since the expressions have order \(1\) or \(d\). For a clause query the form with \(p\)-component \(y_i+y_j+y_k-t_p\) and \(2\)-component zero. The forbidden pure order \(p^a\) forces the component to vanish modulo \(p\), exactly the Boolean count-one constraint since \(p\ge3\). The exact representatives for a satisfying assignment make all these components zero. This gives positive ONE-IN-THREE SAT again. Therefore missing primary projections are hard for every modulus, independently of which lower order levels also happen to be supported.

## 4. The positive shift criterion

Here let \(q\) be arbitrary, and write any exponent-dividing-\(q\) group as the product of its primary groups. Suppose each supplied scalar table has support stable under taking **each primary component** of a supported character. This says exactly that if its allowed orders contain \(d\), each prime-power part of \(d\) is also allowed. The set of allowed orders need not be closed under least common multiple.

Write \(S_Y\) for the Fourier support of the joint sum. Every scalar pullback commutes with the primary projections, since they are given by multiplication by a CRT idempotent. Consequently \(S_Y\) is itself stable under the primary projections. Its generated subgroup therefore equals the product of the subgroups generated by its pure primary subsets. Indeed the inclusion into that product follows by projecting each supported character; the opposite inclusion follows because each pure supported character already belongs to \(S_Y\).

If each table's pure primary support is a subgroup, the pure joint support is itself a subgroup, computed by the same pullback/annihilator method as in Section 1. Thus (1) for the full law is equivalent to separate subgroup membership at every primary component. This gives a polynomial bit algorithm for fixed \(q\), and also for variable \(q\) when the tables list all \(q\) entries, so the primary factorization can be computed by trial division in the explicit table size. For example, at squarefree \(q=p r\), supports consisting of the trivial order and the two pure prime orders (but not \(p r\)) are not groups, yet this shift test is still tractable. Conversely a pure primary hole gives Section 2 by restricting the output to that primary quotient, and a failure of primary projection closure gives Section 3. These reductions need just the one offending fixed table. This completes the shift classification.

## 5. The order patterns are not artifacts of allowing zero point probabilities

In fact every union of complete order levels on \(C_q\) containing the trivial character occurs as the Fourier support of a strictly positive rational table. For a set \(D\) of allowed orders containing 1, set
\[
             \mu(x)=\frac1q\left(1+\frac1{2q}
                   \sum_{\substack{d\in D\\ d>1}} c_d(x)\right),
 \qquad c_d(x)=\sum_{\substack{u\bmod d\\ \gcd(u,d)=1}}e^{2\pi i u x/d}.
\]
These classical Ramanujan sums are integers, for example by expanding the coprimality test with the integer Möbius function and summing a finite geometric series. The bound \(|c_d(x)|\le\varphi(d)\) and \(\sum_{d\mid q}\varphi(d)=q\) give strict positivity. Orthogonality of characters gives transform one at the origin, coefficient \(1/(2q)\) on the specified nontrivial order levels, and zero on the others. Thus gaps anywhere in the spectrum, including a missing middle level with many smaller nonzero levels, are legitimate for positive rational noise tables.

## 6. Exact equality at squarefree moduli

For a squarefree \(q\), every pure primary support is necessarily a subgroup. The only case not yet covered for exact equality is a table whose support is primary-projection-closed but not a subgroup. Let \(D\) be its allowed orders. The set of primes individually allowed generates a subgroup of the scalar dual, and projection closure places all supported characters inside that subgroup. Since the support is not a subgroup, some product \(d\) of individually allowed primes is missing. Choose a minimal such missing divisor; all proper divisors of \(d\) are then allowed. Let \(P_d\) be its set of primes, with \(|P_d|\ge2\).

Use anchor frequencies \(t_\ell\in C_\ell\) for \(\ell\in P_d\). We compare two auxiliary products of scalar Fourier coefficients, with one factor for each subset \(J\subseteq P_d\): the coefficient queries the anchor vector restricted to \(J\), with all other primary components zero. Take the product over even \(|J|\) on one side and over odd \(|J|\) on the other. Both products are legitimate convolutions using copies of the same fixed scalar law, and their length is a constant depending on \(q\). Their values agree if any anchor is zero, by pairing subsets differing by that prime. If all anchors are nonzero, exactly the full-subset coefficient is zero; all other coefficients are nonzero by minimality. Their values then differ. This supplies a simultaneous nonzero-anchor condition for an exact equality witness, rather than the single-prime witness available to a translation.

Multiply both products by the Fourier transform of the same forward convolution enforcing the following constraints. Choose distinct \(p,r\in P_d\) with \(r\ge3\). Every new constraint fixes the other primary components to their respective anchors. Under the condition that all anchors are nonzero, a tested expression is allowed **unless** both its \(p\)- and \(r\)-components are nonzero, because their presence would give the full missing order \(d\). For each Boolean variable introduce \(b_i\in C_p\), \(y_i\in C_r\), and query
\[
                   (b_i,\ y_i-t_r),\qquad (b_i-t_p,\ y_i).
\]
If \(b_i=0\) then \(y_i=0\); if \(b_i=t_p\) then \(y_i=t_r\); if \(b_i\) differs from both, the two implications conflict. Both allowed paired values pass the tests. For each clause query \(p\)-component \(t_p\) and \(r\)-component \(y_i+y_j+y_k-t_r\); the test requires the latter to be zero, giving exactly count one since \(r\ge3\). Thus the two constructed Fourier products differ at a supported frequency if and only if the formula is satisfiable. Both supplied distributions use just the one fixed table. This proves the squarefree equality dichotomy, without classifying all mixed prime-power supports for full equality.

## Sources and scope

The fixed-table lower proof uses the all-positive [Schaefer ONE-IN-THREE SAT relation](https://doi.org/10.1145/800133.804350) and the [Garey–Johnson–Stockmeyer graph coloring hardness](https://doi.org/10.1016/0304-3975(76)90059-1). The [previous spectral-support theorem](spectral-support-forward-identity.md) showed coNP-hardness of independence at every fixed composite modulus using a specially chosen hard table, while the [integer orbit supplement](integer-orbit-forward-identity.md) gives the positive equality route under subgroup supports uniformly in the explicit table length. The new point here is the complete shift-period classification **for every fixed table** at any modulus, via consecutive prime-power gaps and minimal mixed-order gaps; the parity-of-projection comparison also gives the squarefree full-identity classification. No novelty is claimed for Fourier period duality, Galois invariance by character order, or Ramanujan sums.

The verifier checks the finite mask and clause implications, phase selection, and the broader primary reduction on small completely specified examples. Nothing here involves finding an unknown shift, a hidden key, or testing a real system.
