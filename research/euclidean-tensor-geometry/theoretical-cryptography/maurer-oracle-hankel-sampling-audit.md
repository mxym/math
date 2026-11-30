# Maurer's Boolean-oracle budget and an exact two-point sampling limit

This note audits Sections 2, 4–5 of [Maurer, *On the Oracle Complexity of Factoring Integers*](https://crypto.ethz.ch/publications/files/Maurer96.pdf), using the author's posted version. It separates an oracle budget, a non-oracle arithmetic charge, and a conditional probability estimate. The new result concerns a fixed synthetic finite-field sampling law. No oracle implementation or modification of a factorization procedure is provided.

## 1. Which resources are bounded?

Fix $N$, the composite input, with binary length parameter $n$ in the paper's convention, and then fix a positive constant $\epsilon<1/2$. The paper bounds the number of answers to arbitrary Boolean oracle questions by $\lfloor\epsilon n\rfloor$ for its one-proper-divisor objective. The index and the zero sentinel in §4 fit in exactly that many bits because the positive indices are strictly less than $2^{\lfloor\epsilon n\rfloor}$. The oracle is not a polynomial-time subroutine; the local computation in Theorem 2 is polynomial in $n$ for fixed $\epsilon$ and the associated fixed exponent. A guarantee for every fixed $\epsilon$ is not a uniform polynomial-time statement with $\epsilon$ chosen to vanish with $n$. It is also not a bound with the same budget for a complete prime decomposition or a statement about average inputs.

Theorem 2 describes the successful nonzero-answer case. In the separate Theorem 4, the paper's uniform short-interval smoothness Conjecture 3 supplies the quantitative failure bound: the random variable is the seed at fixed $N$, not the input $N$. The displayed lower bound for the favorable-set density is first proved for sufficiently large smallest prime factor $p$. In that part of the argument the expected hit count is at least a constant times $N^\epsilon p^{-\epsilon+\delta/2}/\log p$, at the fixed constants of the proof. This is at least of order $N^{\epsilon/2+\delta/4}/\log N$ when $p\le\sqrt N$. The calculation explains the margin in the stated $N^{-\epsilon/2}$ result on that range. An asymptotic in $p$ alone does not cover a sequence of unbounded $N$ with bounded $p$; this note does not infer that regime from the displayed density estimate. Nor does it establish the conjecture, the arithmetic favorable-set count, or an end-to-end implementation.

There is a local size-bookkeeping issue in Theorem 2's proof. At (2) the auxiliary integer $h$ is a product of the highest powers of primes $r\le w$ not exceeding a bound $B$, where $\log B\sim\tfrac12\log N$ and $w=(\log N)^c$ for a fixed $c>2$. The displayed $\log_2 h\le w\log_2 w$ need not hold. The correct elementary inequalities (using natural logs here) are
$$
 \pi(w)\log B-\vartheta(w)\ \le\ \log h\ \le\
             \pi(w)\log B,\qquad \vartheta(w)=\sum_{r\le w,\ r\ {\rm prime}}\log r.
\tag{1}
$$
They follow by bounding the error of each rounded exponent by less than one. In particular $\log h\le w\log B=O((\log N)^{c+1})$, so the original claim of a polynomial local bit charge is not affected by this displayed misbound. The prime number theorem also gives $\log h\sim w\log B/\log w$ at these scales; the ratio to $w\log w$ tends to infinity. A fixed arithmetic toy $w=3,B=2^{10}$ already gives $h=2^{10}3^6>3^3$.

## 2. The inverse-mean miss order holds even for the exact affine family

The probabilistic component is an instance of [Chor–Goldreich two-point sampling](https://doi.org/10.1016/0885-064X(89)90015-0). In a finite field $K$, let $s,t\in K$ be independent uniform choices and $A(x)=sx+t$. For any two distinct list indices $x,x'\in K$, the map from $(s,t)$ to $(A(x),A(x'))$ is a bijection, so these two outputs are independent uniform. For a fixed index set of size $L$ and a target set of density $\rho$, the hit count $H$ has $\mu=\mathbb EH=L\rho$ and variance $\mu(1-\rho)$. Thus
$$
                 \Pr(H=0)\le\frac{1-\rho}{\mu+1-\rho}.
\tag{2}
$$
Indeed Cauchy–Schwarz on $H1_{\{H>0\}}$ gives $\mu^2\le\Pr(H>0)\mathbb EH^2$. This yields the weaker inverse-mean form used in the source. Independent draws would instead give $(1-\rho)^L$, and substituting that value for the affine family is not justified.

**Exact example.** Let $q$ be a prime power, $K=\mathbb F_{q^D}$, and choose $\theta$ giving a power basis over $\mathbb F_q$. Fix $a\ge b\ge1$ with $a+b-1\le D$. Use the synthetic index and target sets
$$
 I=\operatorname{span}_{\mathbb F_q}(1,\theta,\ldots,\theta^{a-1}),
 \qquad
 S=\{y\in K:\operatorname{Tr}_{K/\mathbb F_q}(\theta^j y)=0
                               \text{ for }0\le j<b\}.
\tag{3}
$$
Then $L=q^a,\ \rho=q^{-b},\ \mu=q^{a-b}$, and the actual no-hit probability under the two independent field seed elements is
$$
                 \Pr(H=0)=
                 \frac{q(1-q^{-3b})}{q^2+q+1}\,\frac1\mu .
\tag{4}
$$
For fixed $q$ and growing $b$ the coefficient tends to a positive constant. For instance $q=2,a=2b,D=3b-1$ gives density $2^{-b}$, $\mu=2^b$, and miss probability asymptotic to $2/(7\mu)$. Both sets are specified with dimensions linear in the field degree. So the inverse-mean *order* cannot be improved uniformly for arbitrary targets even with this precise affine family, rather than merely for unspecified pairwise-independent sources. This is not a claim about the particular arithmetic target in Maurer's theorem.

**Proof.** Nondegeneracy of the finite-field trace pairing and linear independence of the first $a+b-1$ powers imply that
$$
                         Z_i=\operatorname{Tr}(s\theta^i),
                       \quad 0\le i<a+b-1
$$
are independent uniform field elements in $\mathbb F_q$. Also $V=(-\operatorname{Tr}(t\theta^j))_{0\le j<b}$ is an independent uniform vector in $\mathbb F_q^b$. The probe $A(x)$ for an index $x=\sum_{i<a}u_i\theta^i$ is in $S$ exactly when $Mu=V$, with $M=(Z_{i+j})_{0\le j<b,\ 0\le i<a}$ a uniform Hankel matrix. Given rank $r$, the right side is attainable with probability $q^{r-b}$, and every nonempty fibre then contains $q^{a-r}$ indices.

The classical rectangular Hankel rank distribution, as stated in [Grinberg, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2109.05415) and credited there to Daykin and others, counts exactly $q^{2r}$ anti-diagonal lists of rank at most $r<b$. Hence for $J=b-\operatorname{rank}M$,
$$
                 \Pr(J\ge j)=\mu^{-1}q^{1-2j},
                     \qquad 1\le j\le b .
\tag{5}
$$
Conditional on $J$, the hit count is zero with probability $1-q^{-J}$, and otherwise equals $\mu q^J$. This gives its entire distribution. To obtain (4), sum the tail increments of $1-q^{-J}$:
$$
 \mathbb E(1-q^{-J})
   =\sum_{j=1}^b (q-1)q^{-j}\Pr(J\ge j)
   =\mu^{-1}\frac{q(q-1)(1-q^{-3b})}{q^3-1}.
$$

### A fixed-prefix refinement

Suppose $Z_0,\ldots,Z_{k-1}$ are fixed to any specified values, where $0\le k<b$, with $t$ still independent. Grinberg's Theorem 1.5 counts $q^{2r-k}$ completions of rank at most $r$ when $k\le r<b$. Thus (5) holds unchanged conditionally for $1\le j\le b-k$. Put $u=b-k$. In the tail sum for (4), all terms up to $u$ are therefore equal before and after conditioning. In either model the remainder is nonnegative and at most $q^{-u}\Pr(J\ge u)=\mu^{-1}q^{1-3u}$, by monotonicity of the tails and the sum of the remaining increments. In particular the conditional no-hit probability differs from (4) by at most this amount, uniformly over the fixed prefix. This refinement is only about the stated trace-coordinate observation and does not preserve general independence after conditioning.

## 3. Checks and limits

Exact finite checks covered 33 binary-field index/target examples with 60,192 seed pairs. Separately, over small prime fields, 25,030 Hankel lists and 194 fixed-prefix tail counts matched the quoted rank distributions and the expression for the miss probability. The checks were for declared toy fields and a fixed arithmetic bit-length example, not for unknown factors or any system. The source citations supply the prior two-point and Hankel counting facts; the proof here is the finite-field realization of the miss distribution and its prefix bound. It gives no new factoring, oracle, or number-theoretic density estimate.
