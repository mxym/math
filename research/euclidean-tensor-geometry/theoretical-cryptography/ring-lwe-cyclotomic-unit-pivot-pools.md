# Compressing the public unit-pivot pool in a Gaussian Ring-LWE forward law

The normal-form comparison of [Lyubashevsky--Peikert--Regev, Toolkit
Lemma 2.24 and Claim 2.25](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf)
uses one invertible public coefficient, aborting with the complement of
the unit probability. We isolate that **public preprocessing**. A short
pool of genuinely independent input rows supplies many pairwise independent
low-weight candidates. Choosing a candidate and discarding the pool
gives an exact conditional law. A different, clipped count bias lets us
retain **the entire pool** with exponentially small joint-law error.
The Gaussian width tradeoff is explicit.

This is a comparison of given forward experiments. It neither derives a
label from the responses nor gives a decision procedure, and it does not
improve the worst-case consequence of any existing reduction at its
original unchanged width. There is no specific scheme or deployment.

## 1. Distributional setup and results

Let $A$ be a finite commutative ring with $1\ne0$, let
$\rho=|A^\times|/|A|$, and let $a_1,\ldots,a_m$ be independent uniform
elements of $A$. In a forward experiment let
\[
             Y_i=L(a_i)+E_i\quad\text{on }\mathcal T=\mathbb R^d/\Lambda,
                                                                         \tag{1}
\]
where $L:A\to\mathcal T$ is a stipulated additive signal map and the
$E_i$ are independent of the designs and each other, with wrapped
$N(0,\sigma^2I_d)$ law for a specified $\sigma^2>0$. The conclusions
hold conditionally on any such $L$, and hence also after averaging a
stipulated prior independent of the designs. The continuous torus
Ring-LWE definition uses $A=\mathcal O_K/q\mathcal O_K$,
$\mathcal T=K_{\mathbb R}/\mathcal O_K^\vee$, and the linear signal
map $a\mapsto a s/q$ for the declared signal value $s$ modulo
$q\mathcal O_K^\vee$. We also consider the Haar reference, in which the
$Y_i$ are iid Haar independent of the designs.

For a weight $1\le w\le m$, write $\mathcal U=\binom{[m]}w$,
$N=|\mathcal U|$, and $\mu=N\rho$. A candidate uses the sum of the
designs in $U\in\mathcal U$.

**Theorem A (discarding the pool).** There is a public-only selection
test with success probability at least $\mu/(1+\mu)$. On success it
emits one uniformly unit design and its response with Gaussian
standard deviation $\sqrt w\,\sigma$, independent of any additional
outside rows. The conditional output is **exactly** the stipulated
forward law with this changed pivot width, or has exactly Haar
response in the Haar reference. In particular, for fixed $w$,
$O_w(\rho^{-1/w})$ input rows suffice for constant success. The exponent
$1/w$ is optimal for constant success among selectors restricted to
weight-$w$ subset sums. This statement holds over every such finite
ring and needs no factorization for the mathematical test.

**Theorem B (retaining the pool).** Let $A=\mathbb Z[\zeta_M]/q$ for
a cyclotomic conductor $M$ and any integer $q\ge2$. Let
$4\le j\le\lfloor M/2\rfloor-1$ and suppose a public rational $p_0$
satisfies $p_0\le\rho\le2p_0$. For any pool with $Np_0\ge j$ we can
retain all $m$ outputs with success probability at least $1/600$.
Conditional on success, their joint law is within $2^{-j}$ in total
variation of:
* one uniform unit public design followed by $m-1$ independent uniform
  public designs;
* conditional on the designs, independent forward errors with a
  **common** standard deviation $\sqrt{w+1}\,\sigma$.

The statement includes the Haar reference, with the same public
unit conditioning and independent Haar responses. If $q$ is odd and
$w$ is a power of two the common factor may be $\sqrt w$, which is
minimal when the pivot is that subset sum and one only compensates
by adding independent Gaussian noise. With $w=1$ no widening is needed.
No assumption of a unit among the original rows is made. If one
retains only the pivot and rows outside its selected support, the
outside rows can instead **keep** standard deviation $\sigma$,
within the same statistical error.

The selected candidate and only its public pool may determine the
selection. In particular no signal or response is needed to run any
of the tests or decide to keep the result.

## 2. Exact isolated selection

Set
\[
  C=C(a)=\#\{U\in\mathcal U:\sum_{i\in U} a_i\in A^\times\}.
\]
Each candidate sum is uniform because it contains a uniform row with
coefficient one. For any distinct equal-size supports $U,V$, pick a
row from each of $U\setminus V$ and $V\setminus U$. With all other
rows held fixed, these give two independent additive shifts of the
two sums. This proves pairwise independence over every ring, even
in characteristic two, and therefore
\[
    \mathbb E C=\mu,\qquad
    \operatorname{Var} C=N\rho(1-\rho),\qquad
    \mathbb P(C>0)\ge \frac{\mu}{1+\mu}.                              \tag{2}
\]
The last inequality is Cauchy--Schwarz applied to $C\boldsymbol1_{C>0}$.

Select the first valid support in a fixed ordering and fail if none
exists. Multiplying *every* original public design by the same unit
preserves its joint law and preserves which supports are valid.
The emitted design is multiplied by that unit. Thus on success it is
invariant under the transitive units action on itself, i.e. exactly
uniform on $A^\times$. For each counted support the sum of the
corresponding errors is an independent $N(0,w\sigma^2 I_d)$ before
wrapping, conditionally on all public designs and the selected support.
Its law does not vary with that conditioning. The signal sums by
additivity, while any outside rows are independent of the whole pool.
For Haar responses a nonempty subset sum is Haar and independent of
the wholly outside rows. These prove Theorem A. Union bounding $C>0$
by $\mu$ proves the lower bound for this selector class and does not
claim a lower bound for other public transforms.

## 3. Higher moments of the public count across cyclotomic factors

We use the usual cyclotomic residue-degree formula, also underlying
Toolkit Claim 2.25. For $p\mid q$ put $M_p=M/p^{v_p(M)}$,
$f_p=\operatorname{ord}_{M_p}(p)$, with $f_p=1$ when $M_p=1$, and
$Q_p=p^{f_p}$. There are $\varphi(M_p)/f_p$ maximal-ideal factors at
$p$, with residue fields of size $Q_p$. An element is a unit just when
all its residue-field images are nonzero. The map to their product is
onto by CRT; thus their images are independent uniform fields under
a uniform input, regardless of multiplicities or ramification.

Write $\rho_{\rm ram}$ for the product of the unit-density factors
at primes also dividing $M$, and $\rho_{\rm un}$ for the rest. We need
two simple uniform estimates. First, for a conductor prime put
$b_p=\log(p^{v_p(M)})/\log M$, so the $b_p$ sum to 1 over $p\mid M$.
The local negative log-density is at most
\[
 \frac{\varphi(M_p)}{f_p(Q_p-1)}
   \ \le\ \frac1{f_p}
   \ \le\ \min\{1,b_p/(1-b_p)\}                                       \tag{3}
\]
where at $b_p=1$ we interpret the last bound as one. The two separate
bounds use $M_p\mid Q_p-1$ and, when $M_p>1$,
$f_p\log p\ge\log M_p$. If all $b_p\le1/2$ their sum in (3) is at most
2; if one $b_p>1/2$ charge it at most 1 and charge the others at most
twice their sum. It follows that $\rho_{\rm ram}\ge e^{-2}$. This
elementary conductor budget already appears in the earlier
[unit-density analysis](./ring-lwe-cyclotomic-unit-density.md).

For all unramified primes, $Q_p=1+M k_p$ with $k_p\ge1$ an integer.
Distinct rational primes yield distinct $k_p$, by uniqueness of the
prime base of a prime power. Counting all residue-field slots,
\[
 S_2=\sum_{\mathfrak p\ {\rm unram.\ slot}}Q_{\mathfrak p}^{-2}
       \le\varphi(M)\sum_{k\ge1}(1+Mk)^{-2}
       \le\frac{\pi^2}{6M}.                                         \tag{4}
\]
This upper bound has no dependence on the number of primes in $q$.

Take any $r$ distinct candidate supports, $1\le r\le\lfloor M/2\rfloor$.
They need not be jointly independent in a residue field. In an
unramified slot of size $Q$ their zero events have probabilities $1/Q$
and their pair intersections have probability $1/Q^2$, by the same
exclusive-row argument. The first two union terms give the upper
bound $1-r/Q+\binom r2/Q^2$ for all the candidates to be nonzero.
Because $(1-1/Q)^r\ge1-r/Q\ge1/2$, this upper bound is at most
\[
                        (1-1/Q)^r(1+r^2/Q^2).
\]
Use merely the bound 1 for the event at all conductor slots. Independence
of the CRT inputs, (3), and (4) yield
\[
 \mathbb P(\text{all }r\text{ candidates units})
      \le \rho^r e^{2r+r^2S_2}\le (32\rho)^r.                        \tag{5}
\]
The second inequality follows from $r^2 S_2\le(\pi^2/12)r<r$,
since $r\le M/2$. In particular the falling factorial of $C$ satisfies
\[
                    \mathbb E[(C)_r]\le(32\mu)^r.                    \tag{6}
\]
No sign of a higher-order intersection or independence of three or
more distinct forms is assumed. In the dyadic case the same proof even
gives $4^r$ in place of $32^r$ throughout $r\le M/2$, since
$\rho_{\rm ram}\ge1/2$ and $\varphi(M)=M/2$. We use the uniform version.

## 4. Clipping exactly the needed size bias

Let $\mathbb Q$ be the law of drawing an independent uniform support
$U$ and a uniform design batch, and conditioning on this **marked**
support being good. Under $\mathbb Q$ the design marginal is the
size-biased original law $C/\mu$. Given a design with $C>0$, choose a
uniform valid support and keep it with probability $\min(1,C/B)$ for
the integer
\[
                            B=j+\lceil512 Np_0\rceil .               \tag{7}
\]
If $C=0$, report a failure. For each valid pair $(a,U)$ the original
design law is weighted by $\min(1/B,1/C)$. The entire resulting
subprobability law is therefore
\[
                    \frac{\mu}{B}\min(1,B/C)\,\mathbb Q.             \tag{8}
\]
In particular this compares the *joint* law, not the marginal
unit-pivot distribution or separate response rows.

Under the size bias, for $B>j$, inequality (6) gives
\[
 \mathbb Q(C>B)=\frac{\mathbb E[C\,\boldsymbol1_{C>B}]}{\mu}
  \le\frac{\mathbb E[(C)_{j+1}]}{\mu(B-j)^j}
  \le32\left(\frac{32\mu}{B-j}\right)^j
  \le32\cdot 8^{-j}\le 2^{-j}.                                     \tag{9}
\]
The first inequality holds because on $C>B$ each of $C-1,\ldots,C-j$
is at least $B-j$. At (7), $B-j\ge256\mu$ and $B\le514\mu$ since
$p_0\le\rho\le2p_0$ and $j\le\mu$. Thus the success mass in (8)
is at least $(1-2^{-j})/514>1/600$. When restricted to its accepted
event, (8) differs in TV from $\mathbb Q$ by at most the discarded
$\mathbb Q$ mass, which is at most (9). This last assertion follows
by writing $\mathbb Q$ as the convex combination of its conditional
accepted and conditional discarded laws under the indicated thinning.
The clipping is essential to the resource estimate: exact uncapped
acceptance proportional to $C$ would have to pay for the maximum
possible count rather than its high-probability range.

## 5. Known row transform and true Gaussian covariance

Fix a marked support $U$. Under $\mathbb Q$ conditional on $U$ the
original design vector is uniform subject only to its $U$-sum being
a unit. Complete the subset-sum row to an integral unimodular $m\times m$
matrix $P_U$ by keeping all coordinate rows except that of one member
of $U$, taking the sum first. Its induced map on $A^m$ is a bijection.
Consequently under $\mathbb Q$ its output is a uniform first unit
and independent uniform remaining rows, with that law not depending
on $U$. If desired the unmarked rows outside $U$ can be taken intact,
dropping the other rows of the completion: they then receive no extra
noise. The statement about all rows uses the following compensation.

For the unimodular completion, up to a permutation the only nontrivial
block of $P_U P_U^{\mathsf T}$ is the span of the sum row and the
normalized indicator on the other $w-1$ members of the support.
Its trace and determinant are $w+1$ and 1. The other eigenvalues
are 1. Thus for $w>1$ it is strictly smaller than $(w+1)I$ as a
quadratic form. Its largest eigenvalue is at most
$w+1-1/(w+1)$ (the two eigenvalues have product 1, and the larger is
at most $w+1$). Apply $P_U$ to the torus responses and add independent,
wrapped Gaussian with covariance
\[
      \sigma^2\big((w+1)I-P_UP_U^{\mathsf T}\big)\otimes I_d             \tag{10}
\]
in the unwrapped row coordinates. The resulting conditional error
covariance is exactly $(w+1)\sigma^2 I_{md}$. It is independent
of the chosen support in law, even after the public selection; no
noise is used to condition the input rows. For $w=1$ simply permute.

If $q$ is odd and $w$ is a power of two, use the Sylvester Hadamard
matrix on the selected support and identity on the other rows,
then move the all-one row to the first slot. On that block the
Gram matrix is $wI$ and the determinant is a power of two up to sign,
hence the transformation on $A^m$ is again bijective. Replace
$(w+1)I$ by $wI$ in (10); the correction may be singular, as there
is no need to smooth the Hadamard block further. The first noise
coordinate already has variance $w\sigma^2$, so a smaller common
factor is impossible for this stated additive-compensation class.
Neither this claim nor (2) is an unrestricted optimality statement.

For the continuous Haar reference an integral matrix of nonzero
determinant gives a surjective torus map and sends Haar to Haar.
The additional Gaussian does not change Haar. Finally (8) and
data processing apply to the entire labeled design/response law:
both accepted and ideal public pairs use exactly the same conditional
kernel on independent errors. This proves Theorem B in both models.

## 6. Resource and precision guarantees

No ring factorization is needed by the constructions. The conductor
bound does not hide another large parameter: $\varphi(M)^2\ge M/2$
by the prime-power product, since every odd-prime factor of
$\varphi(M)^2/M$ is at least one and the factor at two is at least
one half. In the usual
integer basis representation of $\mathbb Z[\zeta_M]/q$, unit
membership is just solvability of the integer linear congruence
$a x=1\bmod q$ in additive coordinates; a solution is automatically
an inverse. Integer Hermite/Smith normal form gives a polynomial-bit
test, or one may use polynomial arithmetic in the defining quotient.
The selector enumerates its $N$ public candidates and only the chosen
linear response map is retained. No oracle or label is used. The CRT
analysis calculates a bound, not a required factorization step.

At each fixed $w$, choosing the smallest $m$ with $\binom m w p_0\ge j$
gives $m=O_w((j/\rho)^{1/w})$ and $N=O_w(j/\rho)$. One can alternatively
take $m=2w$ and the least positive integer $w$ with
$\binom{2w}w p_0\ge j$. Since the central binomial coefficient is
at least $4^w/(2w+1)$ and consecutive central coefficients grow by
less than four, this gives
\[
     m=O(\log(2+j/\rho)),\quad N=O(j/\rho),\quad
     \sigma_{\rm out}=O\!\big(\sigma\sqrt{\log(2+j/\rho)}\big).        \tag{11}
\]
If desired take only powers of two for $w$ at odd modulus: the previous
allowed binomial coefficient (when $w>1$) is
$\binom{w}{w/2}\ge 2^w/(w+1)$, which bounds the new candidate count by
$((w+1)j/p_0)^2$ and still gives polynomial arithmetic and (11)
for the pool and width. For Theorem A replace $j$ by a constant.

The mild information about $\rho$ can be obtained **without using
any noisy rows**. From (3), and from $Q_p-1=Mk_p$ at the unramified
primes with distinct $k_p$, one already gets
$\rho\ge e^{-3}/\max(1,s)$ for $s$ distinct unramified rational primes
dividing $q$: sum the elementary bound
$\varphi(M)/(f_p(Q_p-1))\le1/k_p$ over the $s$ slots indexed by
rational primes. In particular $s\le\log_2 q$. Can use a rational
lower bound smaller by a fixed factor. With $O(j(1+\log q))$
independent public-only uniform unit tests, a multiplicative
Chernoff bound gives a relative-$1/4$ estimate except with probability
$e^{-\Omega(j)}$ (with any chosen constant exponent in that bound).
Multiplying this estimate by $2/3$ gives a valid $p_0$ on that
event. All subsequent parameter choices can be capped by the
deterministic lower bound on $\rho$. The selection theorem may be
used conditionally on such a valid estimate; if incorporating this
planning into a single algorithm, use additional guard in $j$ to
budget its small error, including conditioning on a success of
constant probability. This is a reduction of the number of needed
**forward rows**, not a claim that inspecting $N$ public candidates
beats the arithmetic of a single pivot test.

The continuous law above specifies an exact Markov comparison.
A finite-precision version of its compensated all-row part follows
with a public rational variance guard $\gamma\sigma^2>0$ if (10)
is singular: add this to the target covariance as well. Suppose
the torus is given in coordinates by a bit-computable basis $B_0$
with bounds on its norm and inverse norm, and inputs are rounded
on a common coordinate mesh $\Delta$. The change of unwrapped
center after row transformation is at most
\[
           \|P_U\|_{\rm op}\,\|B_0\|_{\rm op}\sqrt{md}\,\Delta/2 .
\]
Condition on a continuous input and its rounded copy, and compare
the shifted correction laws. If its least unwrapped standard
deviation is at least $\sigma\sqrt\gamma$, the shift TV distance is
at most the displayed change divided by $2\sigma\sqrt\gamma$, by
Gaussian relative entropy and Pinsker, followed by wrapping.
The unimodular $w>1$ case needs no extra guard and can take
$\gamma=1/(w+1)$ using (10). A positive-variance guard can
also be used at $w=1$ if a continuous comparison from rounded input
is desired. For the uncompensated exact $w=1$ permutation, rounding
already commutes with the transform.

It suffices to compute and round the auxiliary Gaussian with
polynomially many guard bits. One justification is to couple
high-precision independent standard-normal approximations via
ordinary one-dimensional Gaussian sampling and a certified matrix
square root of the known positive covariance. For any coordinate
in the torus chart the wrapped auxiliary Gaussian density is bounded
by $C(1+\|B_0\|/(\sigma\sqrt\gamma))$, since the unwrapped coordinate
variance is at least $\gamma\sigma^2/\|B_0\|^2$ and one can bound
the scalar periodized Gaussian sum by an integral and its maximum.
A perturbation of at most $h$ per coordinate can only change its
rounded value if it lies within $h$ of a cell boundary, with
probability at most $2h\Delta^{-1}$ times that density bound; add
over all $md$ coordinates. This establishes polynomial guard in
input bit bounds and the logarithm of the desired statistical
precision. For an exactly uniform discretized Haar reference one
can use a common mesh with odd denominator: both integer
completions are invertible on that grid, and rounding with a
grid-translation invariant tie rule commutes with grid shifts.
The small extra variance for a singular correction is explicit,
not silently ignored.

## 7. Comparison with an unmodified-row reservoir

Here is a sharp distinction from finding an existing unit by just
permuting rows. Let $\eta>0$ be a required success probability, and
consider any rule which on success only permutes its $m$ public rows.
If the first output is always a unit, then $\mu_1=m\rho\ge\eta$,
by a union bound on the source. Assume $0<\rho\le\eta/4$.
The target law of Theorem B has unit count distributed as the
size-biased $\operatorname{Binom}(m,\rho)$, since prescribing a
uniformly marked row to be unit gives the same count. Denote the
original count law by $p$ and the target one by $p_*(k)=kp(k)/\mu_1$.
For every count $k$, a rule preserving count and having success
probability at least $\eta$ can have conditional probability at most
$p(k)/\eta$. Put $k=\lceil2\mu_1/\eta\rceil$, so
$k\le3\mu_1/\eta\le3m/4$ and the conditional probability at $k$
is at most $p_*(k)/2$. Now
\[
 p(k)=\binom mk\rho^k(1-\rho)^{m-k}
     \ge(\mu_1/k)^k e^{-2\mu_1}
     \ge \exp[-(2+(3/\eta)\log(3/\eta))\mu_1].                       \tag{12}
\]
Here $\binom mk\ge(m/k)^k$ follows from its factorwise product, and
$\log(1-\rho)\ge-2\rho$ since $\rho\le1/4$. Thus such a rule
has TV at least half the right side of (12), even if it uses extra
randomness or also looks at responses before deciding to accept.
For fixed $\eta$, achieving target error $2^{-j}$ by this restricted
no-mixture method requires $m=\Omega_\eta((j-1)/\rho)$.
This makes the reduction to $O_w((j/\rho)^{1/w})$ (or the growing-weight
choice (11)) meaningful in the low-unit-density regime. It is not a
lower bound on other changes of the design or on broadening the noise.

The Toolkit lemma first takes one public coefficient and aborts if it
is noninvertible. Our comparison reaches the corresponding *public unit
conditioning* from natural iid full-ring input designs. The exact
isolated construction only changes the pivot width and uses a separate
pool; the approximate construction has stated joint error and can keep
its entire pool after known compensation. When $\rho$ is already an
acceptable success probability, testing a single row gives the exact
conditioned law with no widening, and there is no need to use this
tradeoff. In particular no speedup is claimed in that regime.
Observations, actual parameter sets, and independent unknown widths
are not part of the comparison; the Gaussian input width is supplied.
We do not claim to remove the decision oracle, the outer quantum step,
the discretization hypothesis in Toolkit Lemma 2.24, or the remaining
hypotheses of any reduction at unchanged parameters.

Pairwise independence of subset sums and the first two union terms
are classical ingredients. Related higher-moment work on random
subset sums, e.g. [Ma--Tang, §3](https://arxiv.org/abs/2602.05768),
counts representations of target sums in finite groups. Here the
predicate is being a unit in every residue field, and the clipped
size bias is needed to produce the *entire conditioned design law*,
not simply to hit some unit. The earlier repository unit-density bound
only addresses one coefficient. The added claims here are the
pool-size versus Gaussian-width comparison and the cyclotomic
joint-law control under recycling. The adjacent standard-library
checker uses only small synthetic rings, exact integer or rational
counts, and covariance identities, not any noisy-input inference.
