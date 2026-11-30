# The AKS prime-power boundary at full coefficient precision

This is an audit of the **decision** theorem and a mathematical note on its polynomial identity for inputs already specified to be prime powers. It gives no procedure for finding factors or classifying an unknown integer from its congruence transcript.

## 1. The original interface and the step where it loses information

[Agrawal–Kayal–Saxena, *PRIMES is in P*, Annals of Mathematics 160 (2004), 781–793](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p12.pdf), Theorems 4.1, 5.1 and 5.3, is a deterministic yes/no theorem for general binary $n\ge2$. The latter two give unconditional worst-case bit bounds $\widetilde O((\log n)^{21/2})$ and $\widetilde O((\log n)^{15/2})$ for the published algorithm. The second bound appeals to Fouvry's unconditional theorem about large prime divisors of $q-1$; it is not the paper's separate conditional $\widetilde O((\log n)^6)$ discussion. There is no prime-factorization oracle in this decision theorem, and the output is not a factorization. A supplied factorization can separately be checked by product equality and primality of the supplied labels. The fact that this verification is polynomial does not assert that the labels can be found in polynomial time.

The test in step 5 uses coefficients **modulo $n$**. The proof in equations (3)–(5) reduces this information **modulo a prime $p\mid n$**. For the modulus-polynomial $X^r-1$ with $(p,r)=1$, the resulting algebra over $\mathbb F_p$ is reduced: the polynomial and its derivative have no common root. Thus Frobenius is injective. This is precisely what licenses the inference from the exponent $n$ to $n/p$ in (5), not injectivity of Frobenius in the original coefficient ring. The size argument of Lemmas 4.7–4.9 then forces $n$ to be a power of $p$; it combines with the separate perfect-power check to certify primality. When $n=p^e$, **every** shift passes modulo $p$ by characteristic-$p$ Frobenius. It does not follow that these shifts pass modulo $p^e$; nor does this prove that the published perfect-power check can be removed.

A rounding detail in the published proof is harmless: step 5 uses $\ell=\lfloor\sqrt{\phi(r)}\log_2 n\rfloor$, whereas the first line of the proof of Lemma 4.9 writes a ceiling. With $t=|\langle p,n\rangle\bmod r|$ from Lemma 4.7, set $u=\lfloor\sqrt t\log_2 n\rfloor$. Then $t-1\ge u$ and $\ell\ge u$, so
$$
 \binom{t+\ell}{t-1}\ge \binom{2u+1}{u}>2^{u+1}>n^{\sqrt t}
$$
when $n\ge3$ and the proof reaches this branch. Here $u\ge2$ since $t>\log_2^2 n$; the central binomial inequality starts at $u=2$, and its successive ratios exceed 2. This uses the actual floor and not the potentially invalid inference $t-1\ge\lceil\sqrt t\log_2 n\rceil$. This detail is separate from the authors' [2019 erratum to Lemma 4.3](https://doi.org/10.4007/annals.2019.189.1.6), which concerns coprimality in the existence proof for $r$.

For neighboring results, see [Bernstein, *Proving primality after Agrawal–Kayal–Saxena*, §2](https://cr.yp.to/papers/aks.pdf), for other hypotheses that imply a *prime-power* conclusion, and [*Feasibility of primality in bounded arithmetic*, §3](https://doi.org/10.1017/fms.2026.10194) for formalization of the characteristic-$p$ counting proof. The note below concerns neither those general acceptance criteria nor the separate single-congruence conjecture in the original §6.

## 2. Exact local boundary theorem

Let $p$ be any prime, let $r\ge2$ with $p\nmid r$, and write $R=\mathbb Z_p[X]/(X^r-1)$. For $v\in R$ let $v_p(v)$ denote its coefficientwise divisibility order, with $v_p(0)=+\infty$. Let $\sigma$ fix $\mathbb Z_p$ and send $X$ to $X^p$. For a given $V\in R$ and $j\ge1$ put
$$
 D_j(V)=V^{p^j}-\sigma^j(V).
$$
Then $v_p(D_j(V))=v_p(D_1(V))$ for **every** $j$. More precisely, when the latter valuation is $s<\infty$,
$$
 D_j(V)\equiv\sigma^{j-1}D_1(V)\pmod{p^{s+1}R}. \tag{1}
$$
For the AKS expression at the declared $n=p^e$ and shift $a$, this says exactly that $D_e(X+a)=0\bmod p^e$ if and only if $D_1(X+a)=0\bmod p^e$.

Let $A_e$ be the set of passing shifts modulo $p^e$ for this full AKS expression. Then:

1. $A_1=\mathbb F_p$. For every $e\ge2$ there is **at most one** lift of each residue in $\mathbb F_p$ into $A_e$, and the residue 0 has exactly the lift 0.
2. Put $d=\gcd(r,p-1)$ and, for $1\le b\le\min(r-1,p-1)$, define
$$
 H_b(T)=\sum_{\substack{1\le i<p\\i\equiv b\bmod r}}\frac{(-1)^{i-1}}{i}T^{(i-b)/r}
      \quad \text{in }\mathbb F_p[T].
$$
At coefficient precision $p^2$ one has the exact count
$$
 |A_2|=1+d\,\deg\gcd\!\left(T^{(p-1)/d}-1,\ (H_b(T))_b\right). \tag{2}
$$
For all $e\ge2$, $1\le |A_e|\le |A_2|\le1+d\max(0,\lfloor p/r\rfloor-1)$. In particular, when $2r>p$ the only passing shift is 0. These are counts over *all* residues mod $p^e$, not statements about the fixed positive interval of shifts used by the published test.
3. For each fixed $p,r$, $A_e=\{0\}$ for all sufficiently large $e$. An explicit sufficient bound is: for any divisor $t>1$ of $r$, put $f=\operatorname{ord}_t(p)$ and $M=p^f-1$. If
$$
 e>\frac{\phi(M)}{f}\log_p4,                 \tag{3}
$$
then $A_e=\{0\}$. This is a bound on the coefficient precision of a given prime-power identity, not a time bound for a primality or factoring algorithm.

## 3. Proof: precision and the exact count

The substitution $\sigma$ is an automorphism permuting the basis monomials since $p\nmid r$, and it reduces to Frobenius on $R/pR$. If $B-C\in p^sR$ for $s\ge1$, then $B^p-C^p\in p^{s+1}R$: the mixed binomial terms have an extra $p$ and the final $(B-C)^p$ is at least as divisible. This uses no unit hypothesis, including for $p=2$. For $j\ge2$ write
$$
 D_j(V)=\big((V^{p^{j-1}})^p-(\sigma^{j-1}V)^p\big)+\sigma^{j-1}D_1(V).
$$
The first term is in $p^{s+1}R$ by induction and gives (1), since the last term has exact order $s$. If $D_1(V)=0$, exact equality follows inductively.

For a passing shift, evaluating $D_1(X+a)$ at $X=1$ gives $(1+a)^p=1+a\bmod p^e$. The derivative of $Z^p-Z$ is $-1\bmod p$, so every residue has a unique candidate lift. In particular, if $a\equiv0\bmod p$, only $a\equiv0\bmod p^e$ is possible, and it indeed passes.

For $\bar a\ne0$ and $e=2$, the coefficient at any nonzero degree $b<r$ of $D_1(X+a)$, divided by $p$ and reduced modulo $p$, is $\bar a^{p-b}H_b(\bar a^{-r})$. The cases $b>p-1$ have coefficient zero. This follows from $\binom pi/p\equiv(-1)^{i-1}/i$ for $1\le i<p$ and folding by $X^r=1$. If all nonconstant coefficients vanish at precision $p^2$, the unique candidate lift from $X=1$ makes the remaining constant vanish too. The map $\bar a\mapsto\bar a^{-r}$ on $\mathbb F_p^\times$ has fibers of size $d$ and image the roots of $T^{(p-1)/d}-1$. These are simple roots, so their common-root count is the degree of the gcd in (2). With $b=\min(r-1,p-1)$, the displayed $H_b$ is nonzero and has degree $\max(0,\lfloor p/r\rfloor-1)$. Passing at precision $p^e$ implies passing at $p^2$ for the *same* one-step defect, and the uniqueness of lifts proves the upper bound.

## 4. Proof: the last possible lift at fixed $p,r$

Let $t,f,M$ be as in (3). Work in the unramified extension of $\mathbb Q_p$ of degree $f$, with integer ring $\mathcal O$ and residue field $\mathbb F_{p^f}$. For a residue $w$ write $\tau(w)$ for its Teichmüller representative (the unique root of $Z^{p^f}-Z$ with residue $w$). It is zero or an $M$th root of unity. These properties and compatibility with the Frobenius automorphism $\varphi$ follow, for example, by Hensel uniqueness since the derivative of $Z^{p^f}-Z$ is $-1\bmod p$. For $y\in\mathcal O$, one has
$$
 y^p-\varphi(y)=0\bmod p^e \quad\Longleftrightarrow\quad y=\tau(\bar y)\bmod p^e.
 \tag{4}
$$
Indeed the Teichmüller term has zero defect. If $y-\tau(\bar y)$ has finite valuation $s\ge1$, the $p$th-power change has valuation at least $s+1$ and the $\varphi$ change has exact valuation $s$.

A passing $a$ is congruent modulo $p^e$ to $\alpha=\tau(1+\bar a)-1\in\mathbb Z_p$ from the $X=1$ check. If $\bar a\ne0$ this $\alpha$ is nonzero. For every $\omega\in\mu_t$, evaluating at $X=\omega$ in $\mathcal O$ is permitted because $t\mid r$. The value of $\sigma(X+a)$ there is $\varphi(\omega+a)$. Equation (4) therefore forces $\omega+\alpha\equiv\eta_\omega\bmod p^e$ for the corresponding Teichmüller element $\eta_\omega$. All of $\omega,\alpha,\eta_\omega$ are algebraic integers in $K=\mathbb Q(\mu_M)$, embedded into the stated unramified local field. In fact $K$ has residue degree $f$ at the chosen place: the order of $p$ modulo $M$ divides $f$ and is a multiple of $\operatorname{ord}_t(p)=f$ because $t\mid M$.

Under any complex embedding of $K$, the mean of $|\omega+\alpha|^2$ over the $t$ roots is $1+|\alpha|^2>1$, using $\sum\omega=0$. Thus some $\omega$ has $|\omega+\alpha|>1$, whereas every $\eta_\omega$ has absolute value 0 or 1. For that $\omega$, the algebraic integer $\beta=\omega+\alpha-\eta_\omega$ is nonzero. It has all conjugate absolute values at most 4. Since its local valuation is at least $e$, the nonzero integer norm of $\beta$ is divisible by $p^{ef}$ and has absolute value at most $4^{\phi(M)}$. This proves (3). This argument starts with the already fixed, supplied prime $p$, not with an unspecified integer $n$.

## 5. Fixtures and nonextensions

- In the full quotient for the given toy $p=11,r=3$, $a=2$ passes at precision $11^2$. The unique candidate above this residue for precision $11^3$ is $123$, but its one-step defect has coefficient vector $(605,242,484)\bmod1331$. Thus passing at the first nontrivial precision need not persist. These parameters are not those of the full AKS test.
- Coprimality in (1) is essential. In the toy quotient $X^2=1$ with $p=2$ and $V=X-1$, the first defect is $2(1-X)$ and the second is $8(1-X)$. The valuations are 1 and 3, not equal.
- The full quotient in the shift count and in (3) is essential. For odd $p\ne3$, in the smaller quotient by $\Phi_3(X)$, the fixed shift $a=1$ gives $X+1=-X^2$ and has zero defect for every power $p^j$. That quotient does not contain the $X=1$ evaluation. Thus a single characteristic-$p$ field factor, useful for the source's counting proof, cannot stand in for this full-coefficient-precision assertion.

Synthetic checks used only fixed small $p,r$, declared polynomials and finite rings: 2,736 iterated-defect comparisons, 28,315 shift residues across 105 squared-precision quotients, and 222 higher-precision candidate-lift comparisons, plus the exact counterexamples above. They do not replace the mathematical proofs or assert anything about prime-power elimination for the actual order-selected $r$ and finite shift interval in the general test.
