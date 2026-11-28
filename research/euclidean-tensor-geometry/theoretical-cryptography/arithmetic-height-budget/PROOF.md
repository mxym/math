# Sharp maximum arithmetic height under positive-cost exponential-polynomial budgets

## 1. Model and principal result

Fix a number field \(K\). An input sector is a finite list of nonzero bases \(\alpha_{ij}\in K^*\), polynomials \(P_i\in K[X_1,\ldots,X_k]\), positive integer weights \(w_j\), and a nonnegative integer offset \(d\). For \(n\in\mathbb Z_{\ge0}^k\) define
\[
 f(n)=\sum_i P_i(n)\prod_{j=1}^k \alpha_{ij}^{n_j},
 \qquad c(n)=d+\sum_j w_j n_j .
 \tag{1}
\]
A finite union of sectors may have different parameter dimensions, polynomials, bases and costs. The empty sum is zero. The output statistic is the **maximum** absolute multiplicative Weil height, not the number of different outputs:
\[
 M(N)=\max\big(\{1\}\cup\{H(f(n)):n\text{ in a supplied sector},\ c(n)\le N\}\big).
\]
In particular \(H(0)=1\). Use the convention \(n\) is an integer vector even when the coefficients are not rational integers.

**Theorem.** There are an effectively computable positive real algebraic number \(\Gamma\ge1\), a nonnegative rational number \(E\), and effective constants \(c,C>0,N_0\) such that
\[
 c(1+N)^E\Gamma^N\le M(N)\le C(1+N)^E\Gamma^N
 \quad (N\ge N_0).
 \tag{2}
\]
The pair \((\Gamma,E)\) is given by finite rules in §2. Except when the estimate is the trivial bounded \(\Gamma=1,E=0\) case, a single actual affine integer ray in one sector (with a fixed offset in the other variables) achieves the lower estimate on ray indices with bounded gaps. Hence the lower bound for the **budget maximum** is valid at all large budgets, not just along a subsequence. We give no bit-complexity claim or every-index lower bound for any given output sequence. This includes polynomial weights and arbitrary signs or complex embeddings.

A single matrix power combined with a fixed readout is an instance. More generally, a fixed commuting family of invertible algebraic matrices and a fixed linear readout over any supplied semilinear Parikh domain with positive letter costs reduce to (1) by joint primary decomposition and the commuting binomial expansion (§6). The statement only concerns the arithmetic height of the scalar observation, not spectral radii of general noncommutative or branching systems, and not the distinct-value count of an exponential sum.

## 2. The finite rate and degree rules

For each original sector choose \(q\ge1\) divisible by the orders of all roots of unity that occur as a ratio \(\alpha_{ij}/\alpha_{i'j}\) on a common coordinate. For each residue vector \(r\) modulo \(q\), write original \(n=r+q x\) with \(x\ge0\). The new weights are \(W_j=q w_j\) and the offset is \(D=d+w\cdot r\). Replace the bases by \(\beta_{ij}=\alpha_{ij}^q\) and the polynomial by \(P_i(r+q x)\prod_j\alpha_{ij}^{r_j}\). If two whole base vectors agree, add their new polynomials and then drop any identically zero polynomial. We call each resulting sector a phase. In a phase the whole base vectors of surviving indices are distinct, and on each coordinate the quotient of two entries is either \(1\) or not a root of unity. Zero phases may be ignored. Each phase is a true subset of the original domain; cancellations when changing residues have not been postponed to the height bound.

Use standard absolute values \(|\cdot|_v\) on \(K\) extending those of \(\mathbb Q\). Put \(\lambda_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]\), with the usual real or complex local degree at infinity. Then \(H(a)=\prod_v \max(1,|a|_v)^{\lambda_v}\). Choose a finite set \(S\) of places including all Archimedean ones and every place where some base or input polynomial coefficient is not integral. If \(v\notin S\), every value in (1) has absolute value at most one, since integers have non-Archimedean absolute value at most one there. The extra fixed coefficients from phase reduction have no new negative valuations outside \(S\). Including further finite places does not change any of the formulas below.

For each phase add a formal term of index \(0\), with base vector identically \(1\) and polynomial \(1\), **only for computing the height maxima**. It is not added to the scalar series. For each tuple \({\bf i}=(i_v)_{v\in S}\) of term choices (one per place), put
\[
 R_{{\bf i},j}=\prod_{v\in S}|\beta_{i_vj}|_v^{\lambda_v},\qquad
 \Gamma=\max\Big(1,\ \max_{\text{phases},{\bf i},j} R_{{\bf i},j}^{1/W_j}\Big).
 \tag{3}
\]
Here and below a phase with no varying coordinate contributes only finitely many constants. For each phase and tuple let
\[
 J_{\bf i}=\{j:R_{{\bf i},j}=\Gamma^{W_j}\}.
\tag{4}
\]
If \(P\) is a nonzero polynomial and \(J\) a subset of variables, \(\deg_J P\) is the total degree in those variables with coefficients in the remaining variables. Set
\[
 E=\max\left(0,\ \max_{\text{phases},{\bf i}:J_{\bf i}\ne\varnothing}
                 \sum_{v\mid\infty}\lambda_v \deg_{J_{\bf i}} P_{i_v}\right).
 \tag{5}
\]
All cells and tuples are finite; (3)–(5) use comparisons of positive real algebraic numbers, not linear-independence assumptions on logarithms. At a finite place a base absolute value is a rational power of a rational prime; at an Archimedean place it is the modulus of an algebraic complex number and so is positive algebraic. Usual exact arithmetic in number fields (embedding isolation, ideal arithmetic to find finitely many relevant places, and calculation of local valuations) computes them. The root-of-unity test is effective by a finite order bound in a field of known degree, for example \(\varphi(m)^2\ge m/2\) for the order \(m\) and the cyclotomic degree. Rational exponents preserve algebraicity. If there are no nonconstant-parameter surviving phases the input is bounded and \((\Gamma,E)=(1,0)\).

The polynomial degree in (5) involves **all the tied cost-optimal variables** on a face, not just the degree along a coordinate axis. The formula handles the arithmetic-neutral case too: if \(\Gamma=1\), every \(|\beta_{ij}|_v\le1\), because one can select that root at one place and the dummy at all others. The product formula and Kronecker's theorem then force each nonzero such base to be a root of unity; on each phase their surviving common root-of-unity factor does not change height, leaving ordinary polynomial heights. This observation is not needed for the general proof.

## 3. Effective simultaneous windows for one genuine recurrence

The lower bound will use the following elementary arithmetic synchronization fact. Let
\[
 a(m)=\sum_{i=1}^\ell Q_i(m)\gamma_i^m,\quad m\ge0,\quad Q_i\ne0,\quad
 \gamma_i\in K^*,
 \tag{6}
\]
where \(\gamma_i/\gamma_{i'}\) is not a root of unity for \(i\ne i'\). Allow repeated characteristic roots in the usual recurrence terminology, represented here by polynomial \(Q_i\). For \(v\in S\) write
\[
 \rho_v=\max_i|\gamma_i|_v,\qquad
 k_v=\max_{\{i:|\gamma_i|_v=\rho_v\}}\deg Q_i\quad(v\mid\infty).
\]
There are effective \(B,C,c_1>0\) and \(m_0\) with:
* All \(m\) satisfy
\[
 H(a(m))\le C(1+m)^{\kappa}\,R^m,\quad
 R=\prod_v\max(1,\rho_v)^{\lambda_v},\quad
 \kappa=\sum_{\substack{v\mid\infty\\\rho_v\ge1}}\lambda_v k_v .
 \tag{7}
\]
* For every \(m\ge m_0\), at least one index \(m'\in[m,m+B]\) satisfies
\(H(a(m'))\ge c_1(1+m')^{\kappa} R^{m'}\).
One may choose these indices in an effective fixed arithmetic progression. The finite set \(S\) contains all nonintegral bases and coefficients, as before.

**Upper bound.** At a finite place every \(Q_i(m)\) is bounded uniformly in \(m\) by the maximum coefficient modulus. The ultrametric inequality gives \(|a(m)|_v\le C_v\rho_v^m\). At an Archimedean place the dominant terms are \(O((1+m)^{k_v}\rho_v^m)\); all strictly subdominant exponential terms times any fixed power of \(m\) satisfy the same upper bound, effectively. If \(\rho_v<1\) the local value is bounded even before taking the maximum with one. This proves (7).

**Finite places: an effective common progression.** It is enough for the lower bound to constrain places with \(\rho_v>1\). For each such finite \(v\), choose one dominant root \(\gamma_{j_v}\), divide by its \(m\)-th power and consider the leading non-Archimedean sum
\[
 L_v(m)=\sum_{\{i:|\gamma_i|_v=\rho_v\}}Q_i(m)(\gamma_i/\gamma_{j_v})^m.
 \tag{8}
\]
This is a nonzero, nondegenerate linear recurrence over \(K\). Independence of the polynomial exponentials with distinct bases follows, for example, by applying successive powers of the forward shift minus a base to annihilate the other bases; on a different base that operator is invertible on the bounded-degree polynomial part. We use the classical Skolem–Mahler–Lech theorem only in its qualitative form: a nonzero such recurrence has finitely many zeros. Thus direct search finds an integer \(a_0\ge0\) with \(L_v(a_0)\ne0\) for every one of these finitely many \(v\); this does not require calculating any last zero or testing general Skolem zero existence.

Every ratio in (8) is a unit at that \(v\). Fix a precision beyond the valuation of \(L_v(a_0)\), with extra room for the coefficients of \(Q_i\). A common positive integer \(T\) may be found such that, whenever \(m\equiv a_0\pmod T\), each relevant ratio to the power \(m-a_0\) is \(1\) to that precision, and \(m-a_0\) itself is zero to the coefficient precision. Indeed the required unit residue groups are finite and the latter demand is divisibility by a suitable rational prime power. Take a common multiple of their orders and these prime powers; it is also enough to search for a suitable \(T\) by exact local tests. This guarantees
\[
 |L_v(m)-L_v(a_0)|_v<|L_v(a_0)|_v .
\]
The subdominant terms after division by \(\gamma_{j_v}^m\) are effectively exponentially small, because their base ratios have strictly smaller modulus and the polynomials are uniformly bounded at that place. For all large \(m\equiv a_0\pmod T\), the strict ultrametric inequality yields
\[
 |a(m)|_v=\rho_v^m |L_v(a_0)|_v
\]
simultaneously at all selected places. When there are none take \(T=1,a_0=0\). The proof used continuity on finite residue rings, not any independence between different places.

**Archimedean places: one finite window, not independent picks.** On \(m=a_0+T u\), for each Archimedean \(v\) with \(\rho_v\ge1\), after division by \(m^{k_v}\rho_v^m\) the leading term is
\[
 A_v(u)=\sum_{\substack{i:|\gamma_i|_v=\rho_v\\\deg Q_i=k_v}}
 q_{v,i}\,(\sigma_v(\gamma_i)/\rho_v)^{a_0}
       \left((\sigma_v(\gamma_i)/\rho_v)^T\right)^u ,
 \tag{9}
\]
where \(q_{v,i}\ne0\) are the leading coefficients at the embedding. The omitted remainder tends to zero effectively (lower degree factors contribute \(O(1/m)\); lower bases give geometric decay times a fixed polynomial). Each \(A_v\) is a nonzero nondegenerate recurrence of algebraic unit-modulus bases, so it vanishes only finitely often by the same qualitative theorem. Taking their product \(A(u)=\prod_v A_v(u)\) across those places (one representative of each complex place) gives a nonzero exponential sum even though **its** bases can have coincidences or root-of-unity ratios. Expand the finite product, merge exactly equal bases and remove zero coefficients. After this the remaining \(\theta_1,\ldots,\theta_b\) are distinct of modulus \(1\) with nonzero coefficients \(c_1,\ldots,c_b\); \(b\ge1\). For every \(u\), the vector \((A(u),\ldots,A(u+b-1))\) equals a fixed invertible Vandermonde matrix times \((c_j\theta_j^u)_j\), whose largest absolute coefficient is constant. Thus at least one of the \(b\) values has absolute value at least an effective positive constant. All individual factors of the product are uniformly bounded above by their coefficient sums. At the *same* index in each such window, every factor \(|A_v|\) therefore has an effective strictly positive lower bound. Subtract the small remainders in (9), and combine with the fixed finite-place progression. This gives (7)'s simultaneous lower window for the height with an additive index gap at most \(Tb+T\), after a computable threshold. If no Archimedean factor is needed the product is \(1\) and the same conclusion follows from the finite-place progression. Every constant can be found by exact comparisons or rigorously bounded using algebraic approximations, despite using a qualitative zero theorem for termination of the preliminary nonzero search.

## 4. Upper bound on a budget, including the optimal polynomial exponent

Fix one phase. By the triangle inequality or its ultrametric version, at each place the height factor is at most a fixed constant times the maximum of \(1\) and the term absolute values. For a finite place absorb the bounded polynomial factors into that constant. Multiplying the local maxima is the same as taking the maximum over the independent finite term choices \({\bf i}\), up to those constants. The choice \({\bf i}\) then contributes an exponential factor \(\prod_j R_{{\bf i},j}^{x_j}\) and Archimedean polynomial factors bounded by
\[
 C_{\bf i}(1+\textstyle\sum_j x_j)^{D_0}\quad\text{in general}.
\]
More precisely, splitting variables into \(J_{\bf i}\) and its complement, each nonzero polynomial \(\sigma_v(P_{i_v})\) is bounded by a fixed constant times
\[
 (1+\textstyle\sum_{j\in J_{\bf i}}x_j)^{\deg_{J_{\bf i}}P_{i_v}}
 (1+\textstyle\sum_{j\notin J_{\bf i}}x_j)^{\deg P_{i_v}} .
\]
Dividing the exponential factor by \(\Gamma^N\), and using \(D+\sum_jW_jx_j\le N\), leaves at most
\[
 \prod_{j\notin J_{\bf i}}\left(R_{{\bf i},j}/\Gamma^{W_j}\right)^{x_j}.
\]
All factors here have ratio strictly smaller than one and absorb the powers of the inactive variables into a bounded effective constant. This holds also when \(J_{\bf i}\) is empty, in which case no power of \(N\) is left. The remaining power is at most (5); sum over the finite phase list or take its maximum. This proves the upper bound in (2) and is why measuring degree in the entire parameter list would generally overestimate the answer.

## 5. A real affine ray attaining both rates

If \(\Gamma=1,E=0\) the lower bound follows from \(M(N)\ge1\). Otherwise select a phase and tuple realizing both \(\Gamma\) and the maximum in (5), with nonempty \(J=J_{\bf i}\). Such a tuple always exists when \(\Gamma>1\): one attains (3), so the set used in (5) is nonempty and its elements have nonnegative degree. For each \(j\in J\), the selected base at each place is individually maximal on coordinate \(j\) among all indices including the dummy. If another base had larger modulus there, changing just that single place would increase \(R_{{\bf i},j}\) and contradict (3).

We construct a ray \(x_J=a m\), \(x_{J^c}=b\) with \(a\) a vector of positive integers and \(b\) fixed nonnegative integers, such that the values on this ray are a nondegenerate one-variable sum (6) retaining the correct maximal local degree. Group genuine indices by **equality of their base vectors restricted to \(J\)**. Distinct groups have a quotient that is not a root of unity in at least one of their \(J\) coordinates. Choose \(a\) so the products of their restricted bases along \(a\) have all pairwise ratios not roots of unity. This excludes finitely many proper rational subspaces: in each finitely generated multiplicative group modulo its finite-order elements, a nontrivial ratio generates a nonzero integer homomorphism on the direction lattice. Simultaneously choose \(a\) so in each group, at least one polynomial of maximal \(\deg_J\) has its highest homogeneous \(J\)-part at \(a\) still nonzero as a polynomial of the transverse variables. This excludes a finite family of nonzero polynomial zero sets (choose one suitable coefficient of that highest homogeneous part per group). Positive integer vectors outside all those sets exist because a nonzero polynomial cannot vanish on the entire positive integer grid; an exact search is effective.

Now take the leading coefficient in \(m\) at degree \(d_G=\max_{i\in G}\deg_J P_i\) in each group. As a function of \(b\), it is a nontrivial sum of transverse polynomial exponentials: the base vectors restricted to \(J^c\) are distinct within this group, with some non-torsion ratio in every distinct pair, and at least one leading polynomial remains nonzero by the choice of \(a\). If the complement is empty there is no specialization to make, and the groups are singletons. Otherwise choose a positive integer direction in \(J^c\) by the same finite-subspace and polynomial avoidance, so every such transverse leading-coefficient function becomes a nonzero nondegenerate univariate recurrence on that direction. The qualitative no-infinite-zeros theorem then ensures that at some integer step all these leading coefficients are nonzero. Evaluate directly until one such step is found; the corresponding \(b\) is fixed. This ensures every group occurs on the ray with **its actual maximal degree \(d_G\)** after sums and cancellations. The procedure is an effective nonzero search, not a general zero test.

The cost on this ray is \(B_0+Wm\), where \(W=\sum_{j\in J}W_j a_j>0\). At each place, all selected bases are pointwise maximal on \(J\), so their products on the ray are maximal among genuine groups and the dummy. If a genuine term was selected, its group is present and has at least its selected degree. Consequently the rate \(R\) of the genuine ray from (7) satisfies
\[
 R=\prod_{j\in J} R_{{\bf i},j}^{a_j}=\Gamma^W,
\]
including a dummy local choice when all actual moduli are \(\le1\). Its polynomial exponent \(\kappa\) is at least \(E\): an Archimedean genuinely chosen base has modulus at least \(1\) on every \(J\) coordinate, lies at \(\rho_v\) after taking the product, and its group's retained degree is at least the term's degree in (5). Dummy terms require only degree zero. By §3 there are effective bounded gaps between indices \(m\) with height at least \(c'(1+m)^\kappa\,\Gamma^{Wm}\). At every sufficiently large budget choose one of those indices no larger than \(\lfloor(N-B_0)/W\rfloor\) and within the fixed gap of it. The constant lost in the exponent is bounded; \(1+m\) is comparable to \(1+N\). This proves the lower bound in (2). In fact this ray has \(\kappa=E\), since otherwise its recurring lower heights would contradict the uniform upper bound of §4. Exact exponential and polynomial rates both follow.

## 6. Two separations and matrix use

**Torsion phases are essential.** The rational recurrence
\[
 f(n)=2^n(1+(-1)^n)/2 + 3^{-n}(1-(-1)^n)/2
\]
has maximal height comparable to \(3^N\) for \(0\le n\le N\). Its even and odd phases expose the bases \(2\) and \(1/3\) separately. Reading the largest Archimedean and 3-adic moduli before this phase split would give the false rate \(6\).

**Different places may legitimately choose different terms; a face can matter.** On \(x+y\le N\), the rational observation
\[
 f(x,y)=(x+1)(y+1) 2^{x+y}+3^{-(x+y)}
\]
has denominator \(3^{x+y}\) in lowest terms because the numerator is \(6^{x+y}(x+1)(y+1)+1\), coprime to \(3\). Its exact budget height maximum is
\[
 6^N\left\lfloor (N+2)^2/4\right\rfloor+1.
\]
No individual term has exponential base \(6\) in height, and fixing either variable to a constant achieves only polynomial degree \(1\), not \(2\), at that exponential rate. In another direction, the polynomial exponent of height can be fractional: for \(f(n)=n(1+\sqrt2)^n\) over \(\mathbb Q(\sqrt2)\), exactly one real place has growing modulus, finite places give no denominator, and \((\Gamma,E)=(\sqrt{1+\sqrt2},1/2)\).

For a single matrix, the primary block with eigenvalue zero vanishes beyond a fixed finite prefix, leaving the same formula after an index shift. For a commuting family \(M_j\) of invertible matrices, extend the coefficient field to split their eigenvalues. Over the resulting number field, decompose the state space by the common generalized eigencharacters of the commutative algebra they generate (or successively by invariant primary summands for each matrix). On each summand \(M_j=\alpha_j I+N_j\), with \(\alpha_j\ne0\) and \(N_j\) commuting nilpotents. Then
\[
 M_j^{n_j}=\alpha_j^{n_j}\sum_{r=0}^{s-1}\binom{n_j}{r}\alpha_j^{-r}N_j^r
\]
for a fixed sufficiently large \(s\), and any fixed scalar readout of the product is of form (1). A supplied semilinear Parikh component is an affine substitution by nonnegative integer direction vectors. A zero direction can be removed; with positive letter costs all remaining parameter costs are positive. This gives finitely many sectors. The absolute height does not change on extending \(K\). We state no counterpart for arbitrary noncommuting inputs or for joint height maximization across all freely shaped trees.

The primary inputs are the normalized Weil height formula, classical nondegenerate recurrence zero finiteness, finite residue groups, and a Vandermonde window. The new formula coordinates those ingredients across places and optimizes over genuine cost-optimal phase faces while keeping the exact polynomial correction; it does not claim new estimates for the finest small values or primitive prime factors of recurrences. See UPSTREAM for the literature comparison.
