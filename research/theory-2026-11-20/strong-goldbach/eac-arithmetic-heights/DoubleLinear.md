# Two positive linear sieve weights and a common Goldbach target

Use $N,L,W,M_1,P_1$ from [Theorem 72](CoupledQuarter.md) at $a=1$ with $W$ symmetric. Thus $M_1=\mathfrak S(N)N\int W/L^2$ and $P_1$ is the actual weighted count of ordered central prime pairs. Let $\epsilon>0$ be fixed, arbitrarily small.

**Proposition 73.** Use the uniform residue estimates in [Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*](https://arxiv.org/pdf/2309.08522), specifically Propositions 3.2 and 5.2 with $\theta=7/32$ and the associated steps of the proof of Proposition 3.1. With these inputs, for all sufficiently large even $N$ there are explicit nonnegative multiplicative-side weights $U(n)U(m)$, $m=N-n$, with the following properties.

* $U$ is determined by which primes less than $N^{2/11}$ divide the input. It is 1 at primes in the central interval.
* Under the probability proportional to $W(n/N)U(n)U(m)$ the two prime probabilities are equal and exceed $3/11-\epsilon$.
* If $P_1=0$, the correlation coefficient of the two prime indicators is at most $-3/8+\epsilon$. At most $5/11+\epsilon$ of the probability can then be on pairs of composites.

Here we use distribution results in the cited paper, with no Dirichlet zero hypothesis. The conclusion is an implication from those inputs, whose spectral and dispersion estimates we have not reconstructed. The additional estimate proved below for the product of the two sieve weights does not use the prime distribution result. The old one-sided upper bound on Goldbach representations in that paper alone would not give the two prime probabilities.

## 1. The weights and the quantities to estimate

Fix $.54<d<6/11$ close to the upper endpoint. Write $D=N^d$, $y=D^{1/3}$, and $z=N^\delta$ for a sufficiently small fixed $\delta>0$. Work with primes $z<\ell<y$ not dividing $N$. Put $\lambda_1=1$ and on products of distinct such primes $p_1>\cdots>p_j$ put
$$
       \lambda_{p_1\cdots p_j}=(-1)^j
         1_{\{p_1\cdots p_{i-1}p_i^3<D\text{ for odd }i\le j\}} .
$$
Set all remaining coefficients to zero. Use
$$
          U(v)=1_{P^-(v)>z}\,B(v),\qquad B(v)=\sum_{t\mid v}\lambda_t .
$$
The large-prime part $B$ is a Rosser upper weight, so it is nonnegative. Indeed in the inclusion-exclusion tree with primes decreasing, an entire branch is first omitted at an odd step and has nonpositive total, by completing with the smaller primes. For every allowed product,
$$
                  p_1\cdots p_{i-1}p_i^2\le D\qquad (i\le j),       \tag{1}
$$
by the preceding odd condition for even $i$. This gives $t\le D$. There are at most $d/\delta$ prime entries.

Let $V_z=\prod_{p\le z}(1-1/p)$ and put
$$
                 C_N=L V_z\sum_t\lambda_t/t .
$$
For fixed $\delta$ and $N$ tending to infinity,
$$
      3 e^{-\gamma_E}/d-o(1)\ \le\ C_N\ \le\ 2/d+o(1) .              \tag{2}
$$
For the lower bound take independent probabilities $1/p$ on the primes in $(z,y)$ missing $N$ and use the upper weight on the event of no divisor. For the upper bound apply the [Rosser–Iwaniec linear sieve](https://www.suzuyu1729.com/notes/NagoyaSeminar2022/RosserIwaniec.pdf) to the same model, at $s=\log D/\log y=3$. The local products satisfy the dimension-one bound by Mertens even with primes deleted. The sieve coefficient at 3 is $F(3)=2e^{\gamma_E}/3$. More explicitly the excess of the upper weight over the survival probability, divided by that probability, is a sum of nonnegative omitted-branch terms. For a first failed list the term is $\prod_i(1/p_i)$ divided by the survival product on the allowed primes in $[p_j,y)$. Deleting primes decreases this normalized excess. Thus the usual upper coefficient on all primes through $y$ suffices. The omitted primes of $N$ above $z$ have reciprocal sum $O(L/z)$. This proves (2).

We show that with an arbitrarily small fixed relative tolerance $\eta>0$ by choice of $\delta$,
$$
\begin{split}
       \sum_{n+m=N} W(n/N)U(n)U(m)&=(1+O(\eta)+o(1))C_N^2 M_1,\\
       \sum_{n+m=N,\ n\ {\rm prime}}W(n/N)U(m)
                                  &=(1+O(\eta)+o(1))C_N M_1.        \tag{3}
\end{split}
$$
In these formulas the $O(\eta)$ coefficients can be bounded absolutely. The orders of choice are $d$, then a small power $\omega$ depending on the margins below, then $\eta$, then $\delta$ sufficiently small relative to $\omega,\eta$. One may use a smaller $\eta$ in the second line if needed.

## 2. Dividing a list of primes into groups

Dyadically partition the primes in a list. Write $t_i$ for the base-$N$ logarithms of the dyadic lower endpoints. One may retain only boxes containing a contributing list. Then $t_1\le d/3$, $t_i\ge0$, and
$$
                 \sum_{i<h}t_i+2t_h\le d .
$$
Thus for any $0\le b\le d$ the list can be split into two groups of sums at most $b,d-b$. Insert the primes in order. If $t_h$ fitted in neither remaining capacity, the sum of the capacities would be less than $2t_h$, a contradiction. This also works on a suffix after removing a prefix of sum $v$, with total capacity $d-v$. Passing to actual lengths costs $O_\delta(1/L)$ in the exponents.

The inequalities of the list may all be separated *after* making the grouping decisions. For example use truncated Perron for integer products with a half-integer endpoint, using the integer cutoff implementing $<D$ before shifting to a half-integer. For $p_i<p_{i-1}$ one may use $p_i/(p_{i-1}-1/2)<1$. Heights $N^{100}$ and real part $1/L$ suffice, since the arguments are bounded by fixed powers and a nonzero log distance is at least a constant times $N^{-4}$ in these boxes. Each comparison costs $O(L)$ in integral norm. There are boundedly many for fixed $\delta$. The dyadic factors and the separated coefficients of an individual group are bounded by $O_\delta(1)$ up to the bounded constants in the integral representation: an integer has at most $j!$ ordered representations by $j$ primes with repetitions allowed. The restrictions $(p_i,N)=1$ are separate. The negligible truncation errors can be summed using the product sizes. The same argument permits extra dyadic restrictions on a group product.

## 3. The two-sided estimate

For the first line of (3) apply the upper and lower [fundamental lemma](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/superscars-for-arithmetic-point-scatters-ii/3CCB969E058792C1803466AE0EF29136) at level $N^\omega$ to the small primes of $nm$. This use is legitimate before opening the two $B$ weights, since their product is nonnegative. There are $2-1_{p\mid N}$ forbidden classes modulo each $p\le z$. Each resulting squarefree modulus $c\le N^\omega$ gives at most $2^{\omega(c)}$ residue classes on $n$ (here $\omega(c)$ counts distinct prime factors). The modulus $c$ is coprime to both large labels $q,r$. Since primes of $N$ were excluded, the two large divisibility conditions are incompatible unless $(q,r)=1$.

For a given extra class use the Poisson argument of [Theorem 72, part 1.3](CoupledQuarter.md). We detail the change in exponents since it determines $6/11$. Write $\alpha,\beta$ for the logarithms of the short and long dyadic scales, $\Gamma=\alpha+\beta$, $\alpha\le\beta\le d+O(1/L)$. If $\Gamma<1-2\xi$ the floor errors are $O(N^{1-2\xi+o(1)})$. In the remaining boxes choose dyadic frequency length $H$ as there with
$$
             \nu=\log_N H\le\Gamma-1+4\xi,\qquad \omega<\xi .
$$
Partition the longer list into two groups using capacities $d/2,d/2$. Their exponents $u,v$ satisfy
$$
             u+v=\beta+O_\delta(1/L),\qquad
             \min(u,v)\ge\beta-d/2-O_\delta(1/L).
$$
Consequently $3\nu<\min(u,v)$ with fixed margin by
$$
     3(\alpha+\beta-1)-\beta+d/2\le 11d/2-3<0 .
$$
Likewise $4\nu<\alpha$ by $3\alpha+4\beta-4\le7d-4<0$. Take $\xi$ sufficiently small depending only on $d$. These are exactly the four strict savings needed in part 1.3 there, with $j=0$. The two separated long groups have coefficients bounded in terms of $\delta$, while the shorter label may have arbitrary bounded coefficients. In the CRT phase split the two groups into residue classes modulo $c$ to separate the extra factor, losing at most $N^{2\omega}$. The other costs from all residue classes and the small sieve are at most $N^{\omega+o(1)}$. Thus $\omega$ can be chosen small enough that the power savings still hold after these losses, independently of $\delta$.

This gives the usual local main terms. The restriction $(q,r)=1$ may be dropped in the harmonic main term at a cost $O(L^2/z)$ by summing over common prime divisors. The small-prime product is $(1+O(L/z))\mathfrak S(N)V_z^2$, with the fundamental lemma giving a relative error at most $\eta$ for $\omega/\delta$ sufficiently large. This proves the first line of (3).

## 4. One genuine prime against the other weight

Apply the two fundamental-lemma weights to the small primes of $N-n$ on the prime source $n$, again using $B(N-n)\ge0$ first. The small sieve excludes only primes not dividing $N$, with density $1/(p-1)$. The omitted primes dividing $N$ cannot divide a central prime $n$ and $N-n$ together, apart from the possible $n=N/2$, which has negligible cost. Write $\sigma_c$ for either sequence of small sieve coefficients, $c\le N^\omega$. We need, for every $A$, an estimate $\ll_A NL^{-A}$ for
$$
 \sum_{c,t}\sigma_c\lambda_t
       \left(\sum_{n\ {\rm prime},\ n\equiv N\bmod ct}
                 W(n/N)\log n
                   -\frac{N\int W}{\phi(ct)}\right).             \tag{4}
$$
Here $c$ and $t$ have disjoint prime supports, both off $N$.

We explain precisely how the prime-distribution inputs are used. Work on dyadic intervals $[X,2X]$ with $X\asymp N$ containing the support, using partial summation for the weight. The argument of [Lichtman, proof of Theorem 1.7, pp. 9–11](https://arxiv.org/pdf/2309.08522#page=9) uses its smallest-prime cutoff $z_0=X^{1/(\log\log X)^3}$ on the von Mangoldt variable and the Heath-Brown identity with three pairs of variables. The prime-power error at our moduli is negligible: a prime power $n$ in our range differs from $N$, and the moduli $ct\mid N-n$ have at most divisor multiplicity, while the total number of powers is $O(\sqrt N L)$. For the principal congruence term with the restriction $(n,ct)=1$, the cost of primes dividing $ct$ and their powers is also negligible. For terms where no variable lies between $X^e$ and $X^{1/3+e}$ the proof uses Lemma 3.4 or Proposition 3.2 in that paper, with $e>0$ a sufficiently small constant. Neither requires factorization of the coefficients of the modulus. In the latter case the remaining product has length $\ll X^{4e}$ and our level $N^{d+\omega}$ is strictly below the permitted $(X/X^{4e})^{2/3-3e}$ in exponent. In the one-long-variable case the remaining product is $\ll X^{5e}$ and Lemma 3.4 has a power reserve. The small variables and the supported residue conditions are those of that proof.

The only change is the Type II step. After choosing a variable of scale $V$ in the indicated range, use the same preliminary reduction as in the proof of Proposition 3.1 up to (5.19), including the Siegel–Walfisz condition on the selected variable, truncation of divisor coefficients, and separation of the product interval. Instead of invoking general triple well-factorability in (5.20), use the following grouping, separately for each $V$. The estimate used after grouping is [Proposition 5.2, p. 20](https://arxiv.org/pdf/2309.08522#page=20). We take $0<e<10^{-5}$ and $\omega<10^{-5}$, decreasing them if needed.

* A box with sum of the $t_i$ less than $.095$ has modulus $ct\le N^{.10}$ and can be treated in (4) directly by prime Bombieri–Vinogradov before decomposition. Summing such boxes costs at most logarithmic factors, with bounded multiplicity of the modulus. This case includes $t=1$.
* Otherwise choose the shortest **prefix** of the list whose sum $b$ reaches $.095$. Then $.095\le b\le .190$. A one-prime prefix has size at most $d/3$, and for longer prefixes each prime after the first has size below $.095$ in logarithmic units. Assign this prefix to the second coefficient of Proposition 5.2.
* Write $\ell=\log_N V$ and $a_*=\max(0,\ell-2e)$. Divide the suffix with capacities $a_*, d-b-a_*$, possible by (1). Both capacities are nonnegative since $d>.54$, $b\le.190$ and $\ell\le1/3+e+o(1)$. Assign these groups to the first and third coefficients, attaching $c$ to the third. Use the separation in part 2. The third coefficient remains bounded, since its small-prime part $c$ is determined by its value. After dividing by constants depending only on $\delta$, all three coefficients are 1-bounded. Empty groups give the coefficient supported on 1.

For clarity let $Q_i$ denote the dyadic scales of the three groups. The first requirement in Proposition 5.2 is $Q_1<V/X^e$. At the bottom use the singleton 1 on the dyad $(1/2,1]$ when $a_*=0$; otherwise there is an exponent margin. Up to $o(1)$ the exponents to base $N$ of the other three left sides in that proposition are bounded as follows, with $\theta=7/32$:
$$
\begin{split}
 \log_N(V^2 Q_2 Q_3^2)
       &\le 2d-b+4e+2\omega,\\
 \log_N(N^\theta V Q_1 Q_2^5 Q_3^2)
       &\le \theta+2d+3b+2e+2\omega,\\
 \log_N((VQ_3/Q_2)^{2\theta}VQ_1Q_2^5Q_3^2)
       &\le 2\theta(d-2b+2e+\omega)+2d+3b+2e+2\omega .
\end{split}
$$
The first is $<1-8e$ since $12/11-.095<.996$, and the other two are $<2-15e$. An upper bound for the last one can equivalently be obtained by writing out the positive exponents on each $Q_i$ first, including $5-4\theta$ on $Q_2$. These checks use the **large** residue $N$, not a bounded-residue estimate. The power slack absorbs all dyadic constants. The separated sums of Proposition 5.2 therefore give (5.19) with arbitrary logarithmic saving, after increasing the requested accuracy to cover the finite number of Mellin integrations and dyadic factors. This establishes (4) from the cited inputs. We have not assumed that the original unmodified Rosser coefficients form a triply well-factorable sequence at their own level.

The small-prime survival product in the principal term is
$$
 \prod_{p\le z,\ p\nmid N}(1-1/(p-1))
                 =(1+o(1))V_z\mathfrak S(N).
$$
The approximation error is relative $O(\eta)$ by the fundamental lemma. Moreover $\sum_t\lambda_t/\phi(t)=\sum_t\lambda_t/t+o(1)$ since $P^-(t)>z$ and $\sum|\lambda_t|/t\ll L$. Removing the logarithm of the actual prime costs a factor $(1+O(1/L))/L$ by positivity. This gives the second line of (3).

## 5. From the two estimates to a correlation

If $p_N$ is either marginal probability, (3) and (2) yield
$$
         p_N=(1+O(\eta)+o(1))/C_N
                \ge (1-O(\eta)-o(1))d/2.
$$
In particular the upper bound for the density on the prime source has been used through the **same coefficient** as in the product estimate. The probability of two primes is exactly $P_1$ divided by the first sum in (3). Hence when $P_1=0$ the covariance is $-p_N^2$ and the correlation coefficient is $-p_N/(1-p_N)$. Choosing the parameters gives the assertion. The normalization is meaningful because of the lower bound in (2).

The bound on $d$ comes from the two-sided frequency comparison, at $3(2d-1)<d/2$. Even at the limiting marginal $3/11$, two disjoint events with those probabilities fit inside a probability space. To obtain actual prime pairs from this calculation one would still need, for example, a lower bound for the weighted mass of two composites strictly exceeding the total weight minus twice the prime margin.
