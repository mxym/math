# Effective height bound for sporadic solutions on bounded divisor layers

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $A,B$ be fixed positive integers and $C$ an integer. Consider the classical divisor-sum fibers
$$
                       A\sigma(n)=Bn+C.
 \tag{1}
$$
Call a solution **regular** if $n=dp$ with $p$ prime, $p\nmid d$, and $A\sigma(d)=Bd=C$; otherwise call it sporadic. These regular families arise from multiplication by a new prime. For $n\ge2$, write $\omega(n)$ for the count of distinct primes, $\Omega(n)$ for the count with multiplicity, and $\tau(n)$ for the count of divisors.

**Theorem.** Every sporadic solution $n\ge2$ of (1) satisfies the uniform height bound
$$
       n\le \bigl(6\,\omega(n)(B+|C|+1)\bigr)^{\,\tau(n)-1}.
 \tag{2}
$$
In particular, for a fixed $R\ge1$, every solution with $\Omega(n)\le R$ lies below
$$
       \bigl(6R(B+|C|+1)\bigr)^{2^R-1}
 \tag{3}
$$
or belongs to the single regular family $n=(C/B)p$ when $C/B$ is a positive integer satisfying $A\sigma(C/B)=C$, and the prime is coprime to the core. Separately $n=1$ is a solution exactly when $A=B+C$. The same bounded-height conclusion holds under a bound on $\tau(n)$, with the smaller exponent $\tau(n)-1$. Equivalently (2) provides the necessary lower bound
$$
 \tau(n)\ge1+\frac{\log n}{\log(6\omega(n)(B+|C|+1))}
$$
for sporadic solutions. This is not a sharpness claim and does not imply finiteness for unrestricted $\Omega(n)$, or for bounded $\omega(n)$ alone.

## Proof

Order the complete prime powers in $n$ as $p_1^{e_1},\ldots,p_t^{e_t}$ with $p_1<\cdots<p_t$, $t=\omega(n)$. Fix any proper prefix $d=\prod_{i<j}p_i^{e_i}$, including $d=1$; its complementary factor $m=n/d>1$ is coprime to $d$. Let $p=p_j$ be the least prime factor of $m$, and $r=\omega(m)\ge1$. Set $U=A\sigma(d)$, $V=Bd$. Multiplicativity gives
$$
 U\sigma(m)=Vm+C,\qquad
 U\le V+|C|,\qquad
 V-U=U\bigl(\sigma(m)/m-1\bigr)-C/m .
 \tag{4}
$$
The second inequality follows from $\sigma(m)\ge m$. For nonzero $V-U$, it is a nonzero integer, so by (4)
$$
 1\le |V-U|\le U\bigl(\sigma(m)/m-1\bigr)+|C|/m .
 \tag{5}
$$
We have $\sigma(m)/m\le(1-1/p)^{-r}$ because each of the $r$ prime powers contributes at most its infinite geometric sum, and all bases are at least $p$. If $p>4r+2$, then $w=-r\log(1-1/p)\le r/(p-1)\le 2r/p<1/2$. On this range $e^w-1\le 2w$. Hence (5), and $m\ge p$, give
$$
 p\le 4rU+|C|\le 4r(Bd+|C|)+|C|.
$$
If $p\le4r+2$, this is already bounded by $6r(B+|C|+1)d$. The preceding displayed upper bound is also at most $6r(B+|C|+1)d$, using $d,r\ge1$.

If $V=U$, equation (4) becomes $C=U(\sigma(m)-m)$. When $m$ is prime this makes $n=dm$ regular, excluded by hypothesis. Otherwise $1$ and $p$ are distinct proper divisors of $m$, so $\sigma(m)-m\ge1+p$, and $p\le C/U-1\le |C|$ (this case is impossible if $C\le0$). Thus the identical prefix-prime bound holds also in the only nonregular remaining case. Notably, it does not assume anything about the exponents other than completion of each prefix prime power.

Put $M=6t(B+|C|+1)$. Writing $d_j=\prod_{i\le j}p_i^{e_i}$, we have proved for every proper prefix that $p_j\le M d_{j-1}$. Therefore
$$
 d_j \le M^{e_j}\,d_{j-1}^{1+e_j}
      \le M^{\prod_{i\le j}(1+e_i)-1},
$$
the last inequality by induction from $d_0=1$. At $j=t$, the exponent is exactly $\tau(n)-1$, proving (2). Since $e+1\le2^e$ for integers $e\ge1$, we obtain (3). If $n=dp$ is regular, the coefficient equality forces the unique possible core $d=C/B$; conversely every new prime on such a core is a solution by multiplicativity. This proves the claimed description of all potentially unbounded solutions at fixed $\Omega$.

The distinction between $\omega$ and $\Omega$ cannot be removed in general in (3): at $A=1,B=2,C=-1$, every $2^a$, $a\ge1$, is sporadic and has $\omega=1$. For fixed $A,B,C$, (3) gives the lower bound $\Omega(n)\ge(\log\log n)/\log 2-O_{B,C}(1+\log\log\log\log n)$ along sporadic solutions of large height. Indeed when $\Omega(n)>2\log_2\log n$ it is immediate; otherwise $\log(6\Omega(n)(B+|C|+1))=O_{B,C}(1+\log\log\log n)$, and taking two logarithms in (3) gives the assertion. In particular the qualitative finiteness statement at each fixed $\Omega$ is uniform in the slope coefficients in the stronger explicit form (2)–(3).

## Nearest sources and scope

- [Pollack–Shevelev, On perfect and near-perfect numbers](https://pollack.uga.edu/pnp-4.pdf), Eq. (3.1), and [Pollack–Pomerance–Thompson, Divisor-sum fibers](https://math.dartmouth.edu/~carlp/divisor-sum-fibers-5.3.pdf), §4 and Theorem 4.1, give the classical regular/sporadic split and unrestricted counting estimates. Their regular family and two-largest-prime identities are not new here. A sublinear count up to $x$ is different from a global height ceiling in bounded $\Omega$.
- [Alekseyev, Computing bounded solutions to linear Diophantine equations with the sum of divisors, arXiv:2601.17832v2](https://arxiv.org/abs/2601.17832), §§3.1–3.3, 4.4, is a direct algorithmic neighbor: it traverses the same ordered prime-power prefixes, uses abundancy and residual pruning, and accepts a prescribed maximum $\Omega$ or $\omega$. Its stated search takes an input cap $U$; no claim is made here to a novel search framework or improved search running time. The contribution is a priori, on every sporadic solution and without a supplied height cap: the elementary expanding recurrence and the explicit exponent $\tau(n)-1$.
- [Chen–Luo, Bounds for odd $k$-perfect numbers](https://doi.org/10.1017/S0004972711002462) reviews earlier global bounds of a different type for $C=0$ and fixed $\omega$, with special treatment of multiperfect numbers. This note does not improve such bounds for that homogeneous problem.
- At fixed $k$, [Tripathi, A note on products of primes that differ by a fixed integer](https://web.iitd.ac.in/~atripath/publications/prod_primes.pdf), Theorem 3 and the final section, discusses in particular $A=1,B=2,C=2k$. This note does not settle its unrestricted equations or whether additional unbounded families occur with growing $\Omega$; the claim is restricted to the layer bounds displayed above.
- A targeted search for a global sporadic height estimate stated in terms of $\tau$ or $\Omega$ did not locate (2). This is not an exhaustive claim of priority.
