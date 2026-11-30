# Evaluation-slice irreducibility in the Lee–Venkatesan proof

This note audits the publicly linked [Lee–Venkatesan, *Rigorous Analysis of a Randomised Number Field Sieve*, arXiv:1805.08873v1](https://arxiv.org/pdf/1805.08873v1), Eq. (4.3), Lemma 5.1 and Claim 5.2 (PDF pp. 15–17). The arXiv HTML renumbers these as Lemma 5.32 and Claim 5.33. It corrects the local finite-field count, independently recovers the stated exponential scale for **rational** reducibility (including loss of degree), and separates it from a different integral content condition. This is an audit of a polynomial probability and a ring-map prerequisite, not a change to a factoring algorithm or an end-to-end correctness audit.

## 1. The nonzero evaluation count

Let $\mathbb F_q$ be a finite field, $d\ge 2$, $m\in\mathbb F_q$, and $i\in\mathbb F_q^\times$. Let $A_{d,i}(q)$ count monic irreducibles of degree $d$ whose value at $m$ is $i$. Put $c=(-1)^d i$, and write $s_e(c)=|\{u\in\mathbb F_q^\times:u^e=c\}|$. Then
\[
 A_{d,i}(q)=\frac1d\sum_{e\mid d}\mu(e)\,
                \frac{q^{d/e}-1}{q-1}\,s_e(c).
 \tag{1}
\]
Indeed, translation by $m$ reduces the specification to the constant coefficient. A full-degree root $z\in\mathbb F_{q^d}$ then has norm $c$, and each monic polynomial contributes $d$ distinct conjugates. On the subfield $\mathbb F_{q^{d/e}}$, the full norm is the subfield-to-base norm raised to the $e$th power. Surjectivity and equal fibers of the norm on nonzero elements give the $e$th term before inclusion–exclusion. Möbius inversion removes the proper subfields. Prescribed constant-coefficient enumeration is classical; see [Yucas (2006)](https://www.sciencedirect.com/science/article/pii/S1071579705000304). Equation (1) is included to make the source comparison self-contained.

In particular the main term is $(q^d-1)/(d(q-1))$, with nonpositive correction of absolute value at most $2q^{d/2-1}$. To see the bound, cover all proper subfields by the maximal proper subfields indexed by prime $e\mid d$, use $s_e(c)\le e$ in each, and sum. The sum of distinct prime divisors of $d$ is at most $d$, since their sum is at most their product when there are at least two of them. Thus the printed $q^{d-1}/(d(d-1))$ main term in Claim 5.2 is not correct, already for fixed $d=3$ and $q\to\infty$. The use of $d(d-1)$ rather than $d(q-1)$ in the last line of the printed proof also cannot be a character-orthogonality normalization.

For the actual sample space, a simpler exact count applies. In the **nonmonic** affine slice $\{g\in\mathbb F_q[X]:\deg g\le d,\ g(m)=i\}$ there are $q^d$ elements. If $i\ne0$, every monic degree-$d$ irreducible has nonzero value at $m$, and exactly one of its nonzero scalar multiples is in this slice. Therefore the exact probability of a degree-$d$ irreducible under uniform sampling on this slice is
\[
 p_q=\frac{I_d(q)}{q^d},\qquad
 I_d(q)=\frac{1}{d}\sum_{e\mid d}\mu(e)q^{d/e},
 \tag{2}
\]
independent of $m$ and $i\ne0$. If $i=0$, that probability is zero. In particular the leading density in the actual nonzero slice is $1/d$, not $1/(d(d-1))$. No prescribed-coefficient asymptotic is needed for (2).

## 2. The source-shaped probability bound

Fix $N\ge2$, an integer $m$, and $F_0\in\mathbb Z[X]$ of degree at most $d$ with $F_0(m)=N$. Let $R$ have $d$ independent coefficients, each uniform on an interval of $H$ consecutive integers, and set $F=F_0+(X-m)R$. The intervals can have arbitrary fixed shifts. We count failure as $\deg F<d$ or reducibility of $F$ over $\mathbb Q$ as a polynomial of degree $d$.

For an integer modulus $M$, multiplication by $X-m$ identifies the coefficient vectors for $R\bmod M$ with the zero-evaluation submodule of polynomials of degree at most $d$. This holds because division by the **monic** $X-m$ gives quotient and evaluation remainder over any ring. Hence the induced map to the affine slice of fixed $F(m)$ is bijective. Every coefficient residue has probability between $(1-M/H)/M$ and $(1+M/H)/M$. For $dM/H\le1/2$, it follows that the probability of **any** event on the residue vector is its uniform probability times $1+O(dM/H)$, with an absolute implied constant. This keeps the relative error also for a sparse event.

Take the set of primes $\ell$ in $(z,2z]$ not dividing $N$, and let $K$ be its size. Assume $z\ge4$, $K>0$ and $4dz^2/H\le1/2$. Let $J_\ell$ indicate that the reduction of $F$ is irreducible **and has degree exactly $d$**. If any $J_\ell=1$, then $F$ has degree $d$ and is irreducible over $\mathbb Q$. In fact a rational factorization into positive-degree factors gives integral factors up to content by Gauss's lemma; a nonvanishing leading coefficient mod $\ell$ makes their degrees survive, and the content is a unit mod $\ell$. Degree preservation is essential to this implication.

By (2) and the relative box error, $\mathbb E J_\ell=p_\ell(1+O(dz/H))$. For distinct primes the uniform law modulo $\ell\ell'$ gives exact independence by CRT, so
\[
 \mathbb E(J_\ell J_{\ell'})=p_\ell p_{\ell'}(1+O(dz^2/H)).
\]
Also $1/(2d)\le p_\ell\le1/d$: the union of proper subfields has at most $d\ell^{d/2}$ elements, and $d\ell^{-d/2}\le1/2$ for $\ell\ge4$, $d\ge2$. Thus $S=\sum_\ell J_\ell$ has mean $\asymp K/d$ and variance at most $O(K/d+(dz^2/H)(K/d)^2)$. Chebyshev gives
\[
 \Pr\{\deg F<d\ \text{or $F$ reducible over $\mathbb Q$}\}
 \le \Pr\{S=0\}
 \ll \frac{d}{K}+\frac{dz^2}{H}.
 \tag{3}
\]
The primes dividing $N$ have been excluded in the proof, not supplied as inputs to a computational routine. Their number in the interval is at most $\log N/\log z$ by size alone.

In the source regime $d\asymp(\log N/\log\log N)^{1/3}$ and $H=L_N[2/3,\kappa-\delta^{-1}+o(1)]$ with fixed positive slack, take $z=\lfloor H^{1/3}\rfloor$. The prime number theorem and the exclusion bound give $K\asymp z/\log z$ uniformly for each fixed $N,m$ as $N$ grows. Then (3) is $O(d\log H\,H^{-1/3})$, namely the leading scale $L_N[2/3,(\kappa-\delta^{-1})/3+o(1)]^{-1}$ of Lemma 5.1. This is not a claim about reproducing the exact polylog factor printed there. The argument treats $F_0,m$ as fixed and uses neither a random choice of $N$ nor an oracle.

## 3. A different condition for the integral evaluation map

For a degree-$d$ polynomial $F$ irreducible over $\mathbb Q$, let $c_F>0$ be its content and $P=F/c_F$ its primitive part. If $\alpha$ is a root of $F$, the kernel of $\mathbb Z[X]\to\mathbb Z[\alpha]$ is $(P)$, by primitivity and Gauss's lemma. Thus a unital map $\mathbb Z[\alpha]\to\mathbb Z/N\mathbb Z$ taking $\alpha$ to $m$ exists exactly when $N\mid P(m)$, **not** simply when $N\mid F(m)$. In the exact-evaluation slice $F(m)=N>0$ this is equivalent to $c_F=1$, since $P(m)=N/c_F$.

The content distinction matters at the scale of Lemma 5.1. For any prime $\ell\mid N$, the zero polynomial belongs to the residue slice, and its coefficient-vector fiber for $R$ is a single residue vector. Consequently
\[
 \max(0,1/\ell-1/H)^d \ \le\ \Pr\{\ell\mid c_F\}
 \ \le\ (1/\ell+1/H)^d,
\]
and the probability is exactly $\ell^{-d}$ if $\ell\mid H$. For a fixed prime dividing $N$ along a sequence, this is $\ell^{-d}(1+o(1))$ in the source regime, much larger than (3). Thus a reading of Lemma 5.1 as bounding failure of irreducibility **in $\mathbb Z[X]$ including nonunit content** is false on those slices. Even removing all rationally reducible polynomials changes the nonprimitive probability by at most (3) in that regime. This does not audit how content is treated in an end-to-end implementation or assert that the main result is false; it identifies the prerequisite in the evaluation map immediately before Lemma 5.1 and again in §7.

A fixed small example is $F=3(X^3-2X^2+X-1)$, $m=3$, $N=33$. It is in the slice with $F_0=X^3+2X$, since $F-F_0=(X-3)(2X^2+1)$. The primitive cubic has no rational root and is irreducible over $\mathbb Q$, but its value at $m$ is $11$, nonzero modulo $33$. No integral evaluation map with the specified image of $\alpha$ exists in this example.

## 4. What the source claims

The finite-field counts and probability bound above concern a single proof prerequisite. [The original journal abstract](https://www.sciencedirect.com/science/article/pii/S0022314X17304110) and PDF Theorem 2.1 state an expected-time result with each integer $N$ fixed and internal randomness averaged, at scale $L_N[1/3,(64/9)^{1/3}+o(1)]$ for producing a congruence of squares. That output may be trivial. Theorem 2.3 instead has a distinct, restricted input (two primes both $3\bmod4$) and a distinct condition (Conjecture 7.1) for a nontrivial congruence. Neither is an unconditional bound for complete prime factorization of each $N$ at that scale. Equations (1)–(3) do not change those output or time claims, do not verify Theorem 2.3's conjecture, and are not an algorithm or bit-complexity guarantee for finding an integer divisor.

**Fixed mathematical checks.** Direct polynomial-divisibility enumeration over prime fields of sizes $2,3,5,7$ and degrees $2,\ldots,5$ examined 23,920 monic polynomials, checked 280 nonzero evaluation counts against (1), and checked 348 full-slice counts (including zero evaluations) for scalar multiples. An independent exact tally over six coefficient boxes of side $3,4,5,6,10,15$ for the displayed $F_0,m,N$ checked the content fiber and one- and two-prime residue box inequalities, with 4,807 vectors in total. No samples from an integer-factorization procedure were used.
