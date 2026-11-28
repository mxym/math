# Shrinking integer observation fibres: a periodic/Pell/empty trichotomy

## 1. A fixed-data normal form

Write \(\mathbb R_{\rm alg}\) for the real algebraic numbers with their specified real embeddings. Fix positive integers \(m\ge n\), and fix
\[
 A(T)\in\mathbb R_{\rm alg}[T]^{m\times n},\qquad b(T)\in\mathbb R_{\rm alg}[T]^m,\qquad C\in\mathbb R_{\rm alg},\quad C\ge0.
\]
For a positive integer parameter \(t\), the integer observation fibre is
\[
 {\cal F}(t)=\{z\in\mathbb Z^n:\|A(t)z-b(t)\|_\infty\le C\}.
 \tag{1}
\]
Fix \(n\) rows giving a square submatrix \(M(T)\) with nonzero determinant, and let \(b_M\) denote the corresponding subvector. Put \(F=M^{-1}b_M\). Assume \(M(t)^{-1}=O(t^{-1})\) entrywise on the positive tail. For each coordinate assume the following form of its polynomial part:
\[
 F_i(T)=p_i(T)+\theta_i(c_i T+d_i)+e_i(T),\qquad
 p_i\in\mathbb Q[T],\quad c_i,d_i\in\mathbb Q,\quad e_i(t)=O(t^{-1}),
 \tag{2}
\]
where \(\theta_i=\sqrt{D_i}>0\) for squarefree integers \(D_i>1\). Coordinates with \(c_i=d_i=0\) need no field label. The observation matrix itself can involve other real algebraic numbers and arbitrary degrees. The shrinking assumption and (2) can be checked on the supplied fixed minor by degrees and division of rational functions over real algebraic numbers. In (2) each nonrational polynomial coefficient must occur in degree at most one, and the two potentially nonrational coefficients must have the same real quadratic field, if both are nonrational. Conditions on distinct coordinates can involve distinct fields.

**Theorem.** Beyond an effectively computable threshold every fibre is empty or a singleton. Its full eventual description has the following forms.

* **Rational:** If all \(c_i=d_i=0\), the admissible parameters are eventually a computable set of residues modulo a fixed positive integer; these may all be absent. The witness wherever present is \(z=p(t)\).
* **Single active field:** Suppose some \(c_i\ne0\), and all indices with \(c_i\ne0\) have the same \(D_i=D\). If each coordinate with \(c_i=0\) has \(d_i=0\), write \(\theta=\sqrt D\) in all coordinates (inert coordinates have both coefficients zero). Unless \(d=(d_i)\) is a rational scalar multiple of \(c=(c_i)\), all large fibres are empty. If they are aligned, the eventual nonempty fibres are a finite, possibly empty, list of disjoint trace tails
\[
 t=\eta+\operatorname{Tr}(a\epsilon^j),\qquad
 j\ge j_0,\quad j\equiv j_1\pmod h,\quad
 \eta\in\mathbb Q,\ a\in\mathbb Q(\theta),\ a>0,\ h\ge1.
 \tag{3}
\]
Use one fixed positive norm-one unit \(\epsilon>1\) in \(\mathbb Z[\theta]\) throughout. In each tail every witness coordinate is an explicit Laurent polynomial in \(\epsilon^j\) over \(\mathbb Q(\theta)\). Hence the number of admissible parameters up to \(X\) is
\[
 {1\over \log\epsilon}\left(\sum_{\rm tails}{1\over h}\right)\log X+O(1).
 \tag{4}
\]
The finite exceptional parameters are not included in these tail descriptions.
* **Mixed or incompatible:** If some \(c_i=0,d_i\ne0\), or the indices with \(c_i\ne0\) include two distinct fields, all large fibres are empty, with an effective cutoff. In the mixed-field case the cutoff need not be small.

Effectivity is for the fixed data, not a polynomial-time bound in its encoding. For a given sufficiently large binary \(t\), direct membership and the unique witness, if any, can also be computed in time polynomial in \(\log(2+t)\) with the data fixed. This last assertion does not require compiling the trace tails. For small parameters where the chosen minor is singular we make no claim about the size of a fibre. If the minor is nonsingular at every positive integer, these finitely many parameters can be checked by bounded enumeration.

The new issue is whether a shrinking affine observation has infinitely many **integer parameters** with a genuine integer vector witness. A scalar norm-one recurrence is not a new mechanism. The theorem couples the vector coordinates, distinguishes the eventual period from the exact sparse count, and gives an effective mixed-field incompatibility theorem. A bridge example in §5 shows why a constant-versus-logarithmic dichotomy for rational projections does not extend to quadratic projections even with a unimodular bridge.

## 2. Fixed-grid synchrony

For a feasible \(z\),
\[
 \|z-F(t)\|_\infty\le C\|M(t)^{-1}\|_\infty=O(t^{-1}),
 \tag{5}
\]
where the matrix norm can be the induced sup norm. The constants are uniform in \(z\) and effectively bounded on the positive tail using the rational-function leading terms. Take a common bound \(J/t\) for the errors after dropping all \(e_i\) in (2). The sup-norm diameter available to \(z\) tends to zero, so there is at most one integer vector when \(t\) is large enough.

If a coordinate has \(c_i=0\), \(z_i-p_i(t)\) lies in a fixed rational grid \(q^{-1}\mathbb Z\) because the coefficients of \(p_i\) are rational. In the case \(d_i\ne0\) its target constant \(\theta_i d_i\) has positive distance from that grid. A lower bound for this distance is effective by fixed algebraic comparison, so the coordinate is impossible on the tail. If all \(c_i=d_i=0\), (5) and (2) instead force \(z_i=p_i(t)\) exactly for every coordinate. The condition \(p(t)\in\mathbb Z^n\) is a residue test modulo a common coefficient denominator. The residual \(A(t)p(t)-b(t)\) is polynomial, so comparison of each component with the two constant thresholds is effectively constant for large positive \(t\). This gives the rational case.

In the single-field case, fix an index \(i_0\) with \(c_{i_0}\ne0\), put \(c_0=c_{i_0},d_0=d_{i_0},p_0=p_{i_0}\), and write \(r_i=c_i/c_0\). From (5)–(2) one has
\[
 (z_i-p_i(t))-r_i(z_{i_0}-p_0(t))
   =\theta(d_i-r_i d_0)+O(t^{-1}).
 \tag{6}
\]
The left side belongs to a fixed rational grid: clear the denominators of \(p_i,r_i,r_i p_0\) once. If \(d_i-r_i d_0\ne0\), (6) is impossible for all sufficiently large \(t\). Otherwise its left side is exactly zero for all sufficiently large feasible \(t\). In particular, when aligned every actual witness, not just every centre, is determined by the single integer \(y=z_{i_0}\):
\[
 z_i=p_i(t)+r_i\bigl(y-p_0(t)\bigr).
 \tag{7}
\]
The equality is forced on the original integer fibre; it is not merely a rational-space reduction.

## 3. A single norm datum, exact phase tests, and the count

We first use only the one coordinate containing \((c_0,d_0)\). Choose a fixed positive integer \(Q\) clearing the coefficient denominators of \(p_0,c_0,d_0\), and put
\[
 w=Q\bigl(y-p_0(t)-\theta(c_0t+d_0)\bigr)=u+v\theta\in\mathbb Z[\theta].
 \tag{8}
\]
Here \(|w|\le QJ/t\), whereas \(\bar w=w+2Q\theta(c_0t+d_0)\) is \(O(t)\); conjugation is denoted by an overbar. Thus \(k=w\bar w=u^2-Dv^2\) lies among finitely many explicitly bounded integers. If \(k=0\), then \(w=0\), so \(v=0\) and \(c_0t+d_0=0\), which has at most one solution. On the large tail we may exclude it.

Take any fixed \(\epsilon=a_0+b_0\theta>1\), with integers \(a_0,b_0>0\) and norm one, from the classical Pell equation. There is no need for a fundamental unit. For each nonzero norm \(k\) in the bound, use the representatives \(w_*\in\mathbb Z[\theta]\) with
\[
 1\le |w_*|<\epsilon,\qquad w_*\bar w_*=k.
\]
They form an effectively enumerable finite set: \(|\bar w_*|\le |k|\), so both integer coordinates lie in a fixed explicit box. The half-open normalization gives exactly one representative in each orbit under \(\epsilon^{\mathbb Z}\), including its sign. Because \(|w|=O(t^{-1})\), every sufficiently large feasible parameter is generated by \(w=w_*\epsilon^{-j}\) for \(j\to+\infty\). Formula (8) gives
\[
 t=-{d_0\over c_0}-{v\over Qc_0},\qquad
 v=\operatorname{Tr}\!\left({w_*\epsilon^{-j}\over 2\theta}\right),
 \qquad z_i=p_i(t)+{r_i u\over Q}.
 \tag{9}
\]
The last formula uses (7), and \(u=\operatorname{Tr}(w_*\epsilon^{-j})/2\). In particular \(t\) has the form (3) by taking the conjugate of the coefficient of \(\epsilon^{-j}\) inside the trace. Its leading coefficient is nonzero. Discard any tail whose leading coefficient is negative, as it tends to negative infinity. Every remaining real expression increases strictly past a computable cutoff, since it equals \(\eta+a\epsilon^j+\bar a\epsilon^{-j}\) with \(a>0\).

There are two independent exact filters. To see the first, put \(a_1=-Qc_0\ne0\), \(b_1=-Qd_0\), both integral. Then \(v=a_1t+b_1\). If \(W\) clears the coefficients of all \(p_i\) and all constants \(r_i/Q\), checking integrality of \(t\) and the vector in (9) requires only \((u,v)\) modulo \(|a_1|W\). Indeed the residue of \(v\) first tests \(t\in\mathbb Z\), and then gives \(t\bmod W\); the residue of \(u\) and this last residue determine \(Wz_i\bmod W\). Multiplication by \(\epsilon^{-1}\) acts by a fixed integer matrix of determinant one on \(u,v\), so it permutes the states modulo this fixed modulus. The admissible exponents for this integrality filter are an effectively computable union of residue classes for a fixed positive period.

For the second filter, substitute the exact polynomial/Laurent expressions in (9) into the original rows \(A(t)z-b(t)\). Each coordinate comparison with \(C\) and \(-C\) is now the sign of a Laurent polynomial in \(X=\epsilon^j>0\), with fixed real algebraic coefficients. Such a sign is eventually constant with computable cutoff: clear negative powers by a positive power of \(X\), separate the identically zero case, then use an effective positive root bound and the sign of the leading coefficient. Both weak inequalities are included; a threshold equality does not cause any ambiguity. Restrict (3) to the residue classes that pass both filters. Every large genuine solution is generated, and every retained phase is a genuine solution of (1), not just an approximation. In particular one must keep the proper rational tails of the original centre via the full rows; merely checking the first affine asymptote can lose infinite solutions or include spurious ones.

If the parameter from two retained candidates coincides past the cutoff, both produce the same integer witness by (5). Thus \(w\) in (8) also coincides. The representative, the exponent, and its residue class for that representative are all unique. The kept parameter sets are therefore disjoint. A single phase \(j\equiv j_1\bmod h\) contributes \(\log X/(h\log\epsilon)+O(1)\) entries up to \(X\), by the positive leading coefficient in (3). Summation gives (4).

## 4. Effective exclusion with two active real quadratic fields

From every active coordinate separately, irrespective of the other coordinates, the initial estimate in (8) applies with its own \(\theta_i,c_i,d_i,p_i,Q_i\). That coordinate's admissible parameters are *contained* on the positive tail in a finite list as in (3), even without applying either exact filter. Suppose that two active fields \(K_1,K_2\) are distinct. Fix one positive-growth tail candidate from each:
\[
 t=\eta_1+a_1\epsilon_1^{j_1}+\bar a_1\epsilon_1^{-j_1}
  =\eta_2+a_2\epsilon_2^{j_2}+\bar a_2\epsilon_2^{-j_2},
 \quad a_i>0 .
\]
Here bars are conjugation in the individual fields. Discarding finitely many indices to start with, both \(x_i=a_i\epsilon_i^{j_i}\) satisfy \(|x_i-t|\le K_0\) with computable \(K_0\), so both \(x_i\asymp t\) whenever they coincide at large \(t\). Consequently \(j_1,j_2\asymp\log t\) and
\[
 |\Lambda|=\big|\log(a_1/a_2)+j_1\log\epsilon_1-j_2\log\epsilon_2\big|
 =|\log x_1-\log x_2|\le K_1'/t .
 \tag{10}
\]
This estimate compares the two full recurrences at a common parameter, rather than assuming the exponents agree. If \(\Lambda\ne0\), [Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314) for the fixed positive algebraic numbers \(a_1/a_2,\epsilon_1,\epsilon_2\) gives \(|\Lambda|>\exp(-K_2'\log(e\max(1,j_1,j_2)))\), with constant computable from those numbers. Terms equal to \(\log 1\) can be deleted; linear independence is not assumed in this corollary. Let \(J=\max(j_1,j_2)\). From \(x_i\asymp t\) we have \(\log t\ge J\min_i\log\epsilon_i-O(1)\). Thus the upper bound in (10) decreases exponentially in \(J\), and the lower bound decreases only as an inverse power of \(J\). Comparing these two functions past a computable cutoff bounds \(J\) effectively. For example, the ratio is eventually decreasing past the point given by differentiating its logarithm, so an increasing search with certified bounds terminates.

If \(\Lambda=0\), then \(a_1\epsilon_1^{j_1}=a_2\epsilon_2^{j_2}\) belongs to \(K_1\cap K_2=\mathbb Q\). For a fixed \(i\) this is possible for at most one exponent \(j_i\): it requires \(a_i\epsilon_i^{j_i}=\bar a_i\epsilon_i^{-j_i}\), which has no solution if \(\bar a_i<0\) and otherwise bounds \(j_i\) by comparison with the fixed positive ratio \(\bar a_i/a_i\). This covers the zero logarithmic form separately, without applying a nonzero bound to it. Altogether each pair of tails has an effective upper cutoff in \(t\). There are only finitely many pairs, so their maximum excludes any sufficiently large solution of (1). No assertion about arbitrary mixed-field rotations or nonsingular projections with macroscopic-width fibres follows.

For completeness, to test a given sufficiently large binary \(t\) in any case, evaluate \(F(t)\) in the fixed real algebraic data field and use (5) to enclose each coordinate in an interval of length less than one. One can take the nearest integer to \(F_i(t)\) and test the resulting vector in the original rows; a tie cannot be feasible in this size regime. The values to be compared have polynomial binary height in \(\log(2+t)\) because all polynomial degrees and data fields are fixed. Exact sign determination and bisection against integers give the asserted bit bound, without the Pell and logarithmic-form preprocessing.

## 5. A unimodular bridge with genuinely exceptional DFA state growth

Use the fixed three-dimensional forward/backward phase maps
\[
 A=\operatorname{diag}(1/2,1/2,2),\quad
 B^{-1}=U\oplus(2),\quad
 U=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\quad
 P(t)=\begin{pmatrix}1&0&t\\t^2&1&0\\0&0&1\end{pmatrix}.
\]
As in the fixed-data polynomial bridge model, a letter is a phase type and a vector digit from a fixed finite integral set \(D\). Every step applies its phase map then adds its digit. Start and end at zero and require exactly the schedule \(A^*PB^*\). Denote the resulting language by \(L_D(t)\). The real contracting projection of \(A\) fixes the first two coordinates. The stable direction of the dual of \(B^{-1}\) gives the scalar contracted observation \(\ell=(1,\sqrt2,0)\), with eigenvalue \(3-2\sqrt2\). The other two absolute eigenvalues of \(B^{-1}\) exceed one. The determinant of the matrix with rows \(e_1^\top,e_2^\top,\ell P(t)\) is \(t\), nonzero for all positive \(t\). The denominator supports of \(A\) and \(B^{-1}\) are disjoint, and \(P(t)\) is integral unimodular. In particular the fixed-bridge real and finite-place transversality conditions hold for every such \(t\); it is the rationality of the projecting covector that fails.

Write \(z=(x_1,x_2,y)\) for the state entering the bridge. Working backward under the integral matrix \(B^{-1}\) from zero shows the state \(w=P(t)z+d\) after the bridge is integral. Since \(P(t)^{-1}\) is integral, so is \(z\). The \(B\)-phase states are all integral by the same backward argument. In the \(A\) phase the last coordinate is integral from the initial zero, and the first two are integral backwards from \(x_1,x_2\), using their inverse scalar \(2\) on differences of integers. Both \(x_1,x_2\) are bounded by fixed geometric sums of digits. Also \(\ell w\) is bounded by the backward contracting recurrence for \(\ell\) on \(B^{-1}\). Therefore for some constant \(J_D\) one has
\[
 \big|t\,y+(1+\sqrt2\,t^2)x_1+\sqrt2\,x_2\big|\le J_D .
 \tag{11}
\]
When \(x_1=0\), this forces \(y=0\) for all sufficiently large \(t\). The language contributed by such bridge states is then independent of \(t\): \(P(t)(0,x_2,0)=(0,x_2,0)\). Call this fixed language \(L_D^0\).

If \(x_1\ne0\), the finitely many fixed integer pairs \(x_1,x_2\) in (11) give scalar shrinking observations of the single-field type. Their centres are \(-\sqrt2 x_1t-(x_1+\sqrt2 x_2)/t\). Thus the actual exceptional set
\[
 S_D=\{t:\text{some successful word has }x_1\ne0\}
\]
contains at most \(O_D(1+\log X)\) integers up to \(X\), by the upper bound on the enclosing Pell tails. Equality of that enclosing set with \(S_D\) is not asserted: productivity depends on the fixed digits.

For every sufficiently large \(t\), the number of possible integer interface pairs is uniformly bounded, since each \(x_1,x_2\) gives an interval of length \(2J_D/t\) for \(y\), and there are finitely many bridge digits. Also \(\|z\|=O_D(1+t)\) and \(\|w\|=O_D(1+t^2)\). In either phase the productive states for a fixed endpoint remain a uniformly bounded distance from successive backward or forward powers on the corresponding contracting block: in the \(A\) phase these are the \(A^{-m}\)-powers of the expanding part of \(z\), and in the \(B\) phase the \(B^m\)-powers of the contracting part of \(w\). This follows by summing the forced errors in the appropriate stable direction from the two ends. These centres lie in one fixed bounded box after \(O_D(1+\log t)\) steps, and each fixed-radius box has boundedly many integral states. With the phase label and an absorbing sink, the exact evaluator therefore yields a DFA with \(O_D(1+\log t)\) states. If \(t\in S_D\), the second coordinate of \(w\) is \(t^2x_1+x_2+d_2\) of magnitude \(\gg_D t^2\). A shortest successful \(B\)-word from this \(w\) to zero needs \(\Omega_D(1+\log t)\) letters, by reversing the fixed bounded-digit recurrence. Its distinct intermediate states yield pairwise distinct DFA right languages, since a fixed suffix is an invertible affine map and sends at most one carry to zero. This proves the matching lower bound on \(S_D\). Off that set the language is exactly \(L_D^0\), whose fixed finite evaluator follows from the same box argument with constant endpoints.

Finally one fixed sufficiently rich integral \(D_0\) makes \(S_{D_0}\) infinite at the full logarithmic scale. For positive Pell solutions \(s^2-2t^2=1\) set \(z=(1,0,-s)\), \(w=P(t)z=(1-ts,t^2,-s)\). Then
\[
 \ell w=1+t(\sqrt2\,t-s)=1-\frac{t}{s+\sqrt2\,t}
\]
is uniformly bounded. The complementary projection of \(z\) for expansion under \(A\) is likewise bounded. To see that all these endpoints can be used, recall the fixed-matrix expanding-strip construction: for a rational matrix \(T_0\) hyperbolic at the real place choose a fixed \(k\) so \(T_0^{-k}\) contracts its expanding block. Choose an integral ideal clearing the denominators of \(T_0^{-k}\). Given an integral target, choose an integral digit in its residue class modulo that ideal within fixed distance of its contracting projection, by rounding in the full lattice. The backward step \(T_0^{-k}(z-d)\) stays integral, its complementary component stays bounded and its expanding component contracts up to a fixed error. Stop in a fixed finite box. This yields a fixed finite digit alphabet for all endpoints in the strip (pad each macro-step by \(k-1\) zero digits). Apply it to \(A\) and \(B^{-1}\) on \(z,w\), respectively, reverse the second phase, and clear the constant denominators of its transformed digits by multiplying both phases and endpoints by a single fixed positive integer. This operation preserves the state equation, nonzero first coordinate, and zero bridge digit. Include both finite digit sets and zero in \(D_0\). All Pell parameters then belong to \(S_D\) for every fixed \(D\supseteq D_0\). Since the Pell parameters from \((3+2\sqrt2)^j\) grow at a fixed geometric rate, the count of \(S_D\) up to \(X\) is \(\Theta_D(1+\log X)\) for those alphabets. Thus even the eventual-constancy / every-large-parameter logarithmic dichotomy can fail, not the regularity of each individual language.

## 6. A higher-order exact strip and a nontrivial residue phase

Let \(t\ge1\) and search for integers \(s,z\) using the two polynomial observation rows
\[
 \left|t^3s-\sqrt2\,t^4-\frac{t^2}{2\sqrt2}\right|\le \frac1{16},
 \qquad
 \left|t^3(4z-s-4t^2+1)\right|\le\frac1{16}.
 \tag{12}
\]
The minor inverse is \(O(t^{-3})\), and the centre has both coordinates in the aligned single-field shape. Put \(u=\sqrt2\,t\). The first inequality means \(s=u+1/(2u)+\delta\) with \(|\delta|\le1/(16t^3)\). Then
\[
 s^2-2t^2=1+2u\delta+(1/(2u)+\delta)^2.
\]
For \(t\ge1\) the last two terms have total absolute value less than \(1/2\): the first is at most \(\sqrt2/(8t^2)<1/(4t^2)\), and the second is at most \((1/(2\sqrt2)+1/16)^2/t^2<1/(4t^2)\). Integrality forces \(s^2-2t^2=1\). Conversely for a positive solution of this Pell equation,
\[
 0<\frac1{2u}-(s-u)=\frac{1}{2u(s+u)^2}\le\frac1{8u^3}.
\]
After multiplication by \(t^3\) this is at most \(1/(16\sqrt2)<1/16\), so the first inequality holds. The second demands \(z=t^2+(s-1)/4\). All \(s,t>0\) with norm one arise from \((3+2\sqrt2)^j\), \(j\ge1\): it is the least positive unit exceeding one, and multiplying by its powers reduces any other positive unit to \([1,3+2\sqrt2)\). In this strip the integer second coordinate is in \([0,2)\), because \((\epsilon-\epsilon^{-1})/(2\sqrt2)=2\); coordinate 1 would give \(s^2=3\), and coordinate 0 gives the unit 1. The recurrence gives \(s_j\equiv3^j\bmod4\), since \(s_{j+1}=3s_j+4t_j\). Exactly the even \(j\) survive, with count \(\log X/(2\log(3+2\sqrt2))+O(1)\). In contrast replacing the centre by its affine asymptote \(u\) in the first row admits no large \(t\): \(|s-u|=O(t^{-3})\) would give a nonzero integer norm tending to zero. It is the precise lower-order observation, not just the limiting slope, that selects the infinite fibre.
