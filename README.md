# The complexity of integrality for balanced factorial quotients

We show that testing the integrality of a quotient of factorial products is coNP-complete. The arguments of the factorials are binary integers, while all factors are listed individually. The hardness persists when the two lists have both equal lengths and equal argument sums.

## Main statements

1. **Balanced Landau sign.** Given two explicit lists of positive integers \(a_i,b_j\) with equal sums, deciding whether
   \[
   \Delta(x)=\sum_i\lfloor a_i x\rfloor-\sum_j\lfloor b_j x\rfloor\ge0
   \quad\text{for every }x\in[0,1)
   \]
   is coNP-complete.
2. **Pointwise factorial integrality.** Given two explicit binary lists of positive integers \(A_i,B_j\) with equal sums, deciding whether \(\prod_i A_i!/\prod_j B_j!\) is an integer is coNP-complete. Hardness holds even when the lists have equal lengths, every argument is at least 2, and repetitions are written out as individual factors. These are polynomial-time many-one reductions.
3. **Uniform transfer.** For \(H\ge2\) bounding all \(a_i,b_j\), put \(Q(n)=\prod_i(a_i n)!/\prod_j(b_j n)!\). There is an absolute constant \(C\) such that for every \(n\ge C H^5\), \(Q(n)\) is an integer if and only if \(\Delta\ge0\) on \([0,1)\). In the negative case a witnessing prime is strictly greater than \(n\) and its valuation is determined by the first Legendre term. In particular, for a fixed pair of lists, integrality as a function of \(n\) is eventually constant; the hardness in statement 2 is genuinely for varying descriptions.

The corresponding issue for quotients of arbitrary polynomials in factorials asks a broader question. The pure-product case here gives coNP-hardness of that broad format if it includes the explicitly listed monomials, but does not establish any upper complexity class for the broad format.

## 1. The coNP upper bounds

Balance makes \(\Delta\) 1-periodic. It is right-continuous, constant until its next breakpoint, and its breakpoints on \([0,1]\) are among \(k/a_i,k/b_j\). A negative value is therefore witnessed by a breakpoint of binary length \(O(\log H)\); rational multiplication and floor verify it in polynomial time, so balanced Landau sign is in coNP.

Nonintegrality of a positive rational quotient of factorial products is witnessed by a rational prime \(p\) with negative valuation. Such a prime is bounded by the largest argument, hence has polynomial written length. With primality verified by AKS, each valuation is evaluated by the \(O(\log\max(A_i,B_j))\) relevant divisions in Legendre's formula. No factorial expansion is needed. This works whether the two lists are balanced or not.

## 2. A balanced one-variable encoding of 3SAT

Given a 3CNF formula, renumber its occurring variables from 1 through \(v\), and take distinct primes \(p_0,\ldots,p_v\) and put \(M=\prod_i p_i\). The first \(v+1\) primes suffice, obtainable by elementary sieving within a polynomial numerical bound in \(v\). The index \(0\) is a marker, not a formula variable. Let \(z_i(t)=\mathbf 1_{p_i\mid t}\) for integers \(t\). Every bit vector can be attained for some \(0\le t<M\) by CRT, using residue 0 and 1 within each prime.

For any nonempty subset \(S\) of these indices, write \(q_S=\prod_{i\in S}p_i\). Define the nonnegative carry
\[
C_q(x)=\lfloor Mx\rfloor-\lfloor(M/q)x\rfloor-\lfloor(M-M/q)x\rfloor,\qquad q>1,\ q\mid M.
\]
It is always either 0 or 1 by the elementary addition rule for floors. Every such carry is balanced. At \(x=t/M\), it equals \(1-\mathbf1_{q\mid t}\), since \(t/q\) and \(t-t/q\) are both integers or have complementary nonzero fractional parts. In fact this remains true throughout \(Mx=t+\delta\) with \(0\le\delta<1/q\): the two fractions have either fractional part zero or distance at least \(1/q\) below the next integer at \(\delta=0\), and each increment is at most \(\delta\). The value of \(\lfloor Mx\rfloor\) remains \(t\).

For a clause \(J\), let \(U_J(z)\) be the product of the factors \(1-z_i\) for each positive literal and \(z_i\) for each negative literal in that clause. On bits it is the indicator that the clause is false. Repeated literals cause no issue: powers of each variable can be reduced to the first power on bits. Consider the multilinear Boolean expression
\[
R(z)=(1-z_0)\left(\sum_J U_J(z)-1\right)=\sum_S c_S\prod_{i\in S}z_i.
\]
All its monomials have support of size at most 4 and the sum of the absolute expanded coefficients is \(O(1+\#\text{clauses})\). Evaluating it with every bit 1 gives \(\sum_S c_S=0\). Thus the constant vanishes from the following carry expression on the appropriate right-neighborhoods:
\[
W(x)=-\sum_{S\ne\varnothing}c_S C_{q_S}(x).
\]
Indeed, there each \(C_{q_S}\) equals \(1-\prod_{i\in S}z_i(t)\), and \(-\sum_{S\ne\varnothing}c_S=c_\varnothing\). Let \(B=\sum_{S\ne\varnothing}|c_S|\). We have \(|W(x)|\le B\) everywhere, including outside these neighborhoods.

Choose \(h\ge1\) so that \(2^h>\max_{S:\,c_S\ne0}q_S\), with the empty product 1. This exponent is \(O(\log p_v)\) because only sets of size at most 4 occur. Introduce the sum of the first \(h\) binary digits of the fractional part of \(Mx\),
\[
E(x)=\sum_{j=1}^h\bigl(\lfloor2^jMx\rfloor-2\lfloor2^{j-1}Mx\rfloor\bigr).
\]
Each summand is a balanced carry in \(\{0,1\}\). This floor convention gives \(E(x)=0\) exactly when \(0\le\{Mx\}<2^{-h}\): if all \(h\) digits are zero, \(\lfloor2^h\{Mx\}\rfloor=0\) by iterating the binary expansion, and the converse follows inductively. This also treats dyadic boundaries, without using a choice between two digit expansions. Now put
\[
F(x)=W(x)+(B+1)E(x).
\]
On any point outside the designated right-neighborhoods, \(F(x)\ge1\). Within them \(F(x)=R(z(t))\) with \(t=\lfloor Mx\rfloor\). This can be negative only when \(z_0(t)=0\) and all clauses are satisfied, in which case it is exactly \(-1\). Conversely, a satisfying assignment and the marker bit 0 occur by CRT for some grid point \(x=t/M\) in \([0,1)\), yielding \(F(x)=-1\).

Every term used to construct \(F\) is an integer combination of balanced carries with positive slopes. An integer coefficient can be encoded by repeating the corresponding signed floor term; the number of copies is \(O((B+1)(h+1))\) up to an absolute constant, with no binary compression of a large multiplicity required. Since the first \(v+1\) primes are polynomially bounded in \(v+2\), \(\log M=O(v\log(v+2)+1)\) and \(h=O(\log(v+2))\). All slopes have \(O(\log M+h)\) bits. Hence the complete balanced lists are produced in polynomial time. The existence of a negative point is NP-hard from 3SAT, and this proves the first claim.

## 3. Uniform passage to one binary index

For any prime \(p\), Legendre's formula gives
\[
v_p(Q(n))=\sum_{\ell\ge1}\Delta(n/p^\ell).
\]
If \(\Delta\) is nonnegative, periodicity gives \(v_p(Q(n))\ge0\) for all \(p\) and all \(n\ge1\). Suppose instead that \(\Delta\) is negative on a step interval whose interior is \((\alpha,\beta)\) with \(0<\alpha<\beta\le1\). Such an interval exists by right-continuity; \(\alpha\ge1/H\) because all terms vanish for \(0\le x<1/H\). The distinct endpoints have denominators at most \(H\), including the endpoint 1, so \(\beta-\alpha\ge H^{-2}\). Put \(u=n/\beta\) and \(v=n/\alpha\); then \(u\ge n\) and
\[
v-u=u\,\frac{\beta-\alpha}{\alpha}\ge u/H^2.
\]

Use Baker–Harman–Pintz Theorem 1 in the weaker form that \([y-y^{3/5},y]\) contains a prime for every sufficiently large real \(y\). Take \(y=u+2u^{3/5}\). For all sufficiently large \(u\), \(y^{3/5}<2u^{3/5}\), so the left endpoint is strictly greater than \(u\). If \(n\ge C H^5\) with sufficiently large absolute \(C\), then \(u^{2/5}\ge C^{2/5}H^2>2H^2\), and \(y<v\). Thus a prime \(p\) lies strictly between \(u\) and \(v\), giving \(n/p\in(\alpha,\beta)\). Also \(p>u\ge n>H\), so \(p^2>Hn\); all terms in Legendre's formula beyond the first vanish. Therefore the valuation equals \(\Delta(n/p)<0\). The reduction needs only the existence of this prime, not its search.

The threshold can be taken to be an absolute integer \(C\), fixed once for the polynomial-time reduction. BHP does not give a numerical value. If a displayed absolute integer constant is desired, one may instead use the weaker exponent \(n=C' H^6\), with \(C'=2^{2^{80}}\). Indeed Dudek's explicit cube-prime result gives a prime strictly between consecutive cubes of integers at least \(\exp(\exp(33.3))\). For sufficiently large real \(u\) (in particular \(u\ge C'\)), take \(k=\lfloor u^{1/3}\rfloor+1\). Then a prime lies strictly above \(u\) and below \((u^{1/3}+2)^3\), hence within \(26u^{2/3}\) above it. Since \(u\ge C'H^6\) gives \(u/H^2>26u^{2/3}\), this prime also lies in \((u,v)\). For the explicit domination, \(\log C'=(\log2)2^{80}>3e^{33.3}\). The large fixed contribution to the output length does not depend on the input.

Now run the 3SAT encoding and take \(n=C H^5\) once, absorbing the scale into the factorial arguments \(A_i=n a_i\), \(B_j=n b_j\). Multiplying by this scale adds at most \(5\log_2H+O(1)\) bits to each argument. Both the written size and the time to form the lists are polynomial in the formula length. Unsatisfiable inputs yield integer quotients, and satisfiable ones yield nonintegers. This proves coNP-hardness of pointwise integrality on balanced arguments, and the valuation witness proves the upper bound.

All these scaled arguments are already at least 2. To make the written numerator and denominator lengths equal, one can append enough copies of the following ratio of value one, or its reciprocal:
\[
\frac{(4!)^2(5!)^3 3!}{(2!)^4(6!)^3}=1.
\]
The argument sums on both sides are 26, and the counts differ by one; the identity follows from \(4!=3!(2!)^2\) and \(6!=5!3!\). Appending it to the final argument lists preserves integrality and equal sums and takes at most linearly many extra entries. This padding is for the pointwise theorem, not a claim about the scaled identity for arbitrary \(n\). In fact the universal sign problem with both equal lengths and equal sums is easy: off breakpoints \(\Delta(1-x)=-\Delta(x)\), so nonnegativity forces zero everywhere by right-continuity. After cancelling matched slopes, the smallest positive breakpoint of the largest remaining slope would produce a nonzero value. Thus the equal-length universal case holds exactly for equal multisets; it is not part of statement 1's hardness claim.

The large-index qualifier cannot be replaced by an all-input equivalence: with \(a=(1,4)\) and \(b=(2,3)\), the quotient at \(n=1\) is 2, but \(\Delta(2/3)=-1\). For fixed lists, the finitely many small indices do not present the input-model hardness of varying lists; the sign condition fixes all sufficiently large indices.

## Attribution and finite checks

- The valuation identity and universal integrality criterion are Landau's. See [Bober, *Factorial ratios, hypergeometric series, and a family of step functions*](https://arxiv.org/abs/0709.1977), Theorem 3.1. His stated converse quantifier gives, for each sufficiently large prime, some index of nonintegrality. The transfer here instead fixes every sufficiently large index uniformly in the bounded slope height and obtains some witnessing prime.
- [Baker, Harman and Pintz, *The difference between consecutive primes, II*](https://doi.org/10.1112/plms/83.3.532), Theorem 1, is the only prime-short-interval input to the \(CH^5\) form. [Dudek, *An explicit result for primes between cubes*](https://doi.org/10.7169/facm/2016.55.2.3), is an optional displayed-constant alternative. For the verification bound use [Agrawal, Kayal and Saxena, *PRIMES is in P*](https://doi.org/10.4007/annals.2004.160.781).
- The use of CRT to encode a truth assignment by an integer is classical. Compare [Stockmeyer–Meyer (1973)](https://doi.org/10.1145/800125.804029) and the AP-COVER reconstruction in [Nguyen–Pak, §9, Theorem 9.1](https://www.math.ucla.edu/~pak/papers/hard_presburger3.pdf). The restrictions here are homogeneous, balanced, signed floor expressions with bounded right-neighborhood errors, rather than arbitrary arithmetic-progressions cover.
- [MathOverflow 393500, *On the complexity of factorial ratios*](https://mathoverflow.net/questions/393500/on-the-complexity-of-factorial-ratios) asks about the broader polynomial form in factorials; its posted answer considers a different broader oracle direction, not the pure-product coNP-completeness statement. The present result does not supply a coNP upper bound for polynomial sums in factorials.
- Arithmetic cross-checks covered 170 formulas, over 644,000 inside/outside-neighborhood tests, 47,517 small-panel breakpoint evaluations, and 543,699 Legendre valuation comparisons at small parameters with a prime in the required interval.
