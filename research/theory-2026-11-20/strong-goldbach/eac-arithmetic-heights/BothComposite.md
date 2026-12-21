# A two-sided composite formula at a prescribed even integer

**Theorem 20 (unconditional).** Let $N$ be a sufficiently large even integer, $L=\log N$, $I=[N/3,2N/3]$. Use ordered pairs $n+r=N$ with $n,r\in I$ and $(n,N)=1$, so $(n,r)=1$. Let $G(N)$ be the number of **actual prime pairs** in this range. The unit condition excludes only the possible central prime pair $n=r=N/2$. We count only unit pairs in $G$. Put
$$
 \mathfrak S(N)=\prod_p \frac{1-\nu_p/p}{(1-1/p)^2},
 \qquad \nu_p=\begin{cases}1&p\mid N,\\2&p\nmid N,\end{cases}
 \qquad U_N=\frac{N\mathfrak S(N)}{L^2}.
$$

Take two real smooth functions $f,g$ on $[0,\infty)$, each identically 1 near 0 and identically 0 from some fixed $\theta<1/2$ onwards. They need not coincide. Suppose, with $C_0$ fixed, for $s\ge1$,
$$
       \|f^{(s)}\|_\infty+\|g^{(s)}\|_\infty
                \le C_0^{s+1}s!\log^{2s}(2s+2).
$$
Such functions exist, as shown below. For $a>1$ put
$$
       S_f(a)=\sum_{d\mid a}\mu(d)f(\log d/L),\qquad k(a)=\omega(a).
$$
In particular a prime in $I$ has score one. For every fixed $A>0$,
$$
       G(N)=\sum_{\substack{n+r=N\ \text{as above}\\n,r\ \text{both composite}}}
                          S_f(n)S_g(r)+O_{f,g,A}(NL^{-A}).           \tag{1}
$$
The following bounds on absolute values hold even if prime rows are included. There is a constant $C$ depending only on the two functions such that for $R\ge1$,
$$
 \sum_{\max(k(n),k(r))=R}|S_f(n)S_g(r)|
      \le U_N\left(\frac{C\log\log(10R)}{R}\right)^R.                \tag{2}
$$
If one also requires $P^-(n)\le N^\sigma$ with $0<\sigma\le1$, multiply the right side of (2) by $\sigma$, enlarging $C$ once. A simultaneous restriction $P^-(r)\le N^\tau$ gains the additional factor $\tau$. Either factor may be used separately. The contribution from pairs with either member nonsquarefree is $O_{f,g}(U_N/L)$.

Thus, for $K$ sufficiently large and $0<\sigma\le1$, define $D_{K,\sigma}(N)$ by the sum in (1) restricted to
$$
       n,r\ \text{squarefree},\qquad
       2\le k(n),k(r)<K,\qquad P^-(nr)>N^\sigma .
$$
Uniformly in these parameters,
$$
 \left|G(N)-D_{K,\sigma}(N)\right|
      \ll_{f,g} U_N\left(\sigma+\frac1L+
                  \left(\frac{C'\log\log(10K)}{K}\right)^K\right).    \tag{3}
$$
The same absolute bounds give a one-sided version with the second number required prime and with its score replaced by 1. The sign in the one-sided representation of $G$ is negative, as in the [earlier one-sided reduction](../zero_offset_finite_rank/Proof.md), which gave a geometric tail and a square-root saving in $\sigma$. A [bilateral smooth calculation](../BilateralSmoothRoughReduction.md) in a different equation previously used a prime multiplier on one side.

All terms in $D_{K,\sigma}$ are evaluated at **the same prescribed $N$**. A counterexample would force its absolute value to be bounded by the error in (3), simultaneously for every admissible fixed choice of the kernels with the corresponding constants. No strict lower bound exceeding the error has been established.

## 1. Producing the kernels

Given $0<\gamma<\theta<1/2$, take independent random variables uniform on $[0,a_j]$ with
$$
               a_j=\frac{c}{j\log^2(2j+2)},\qquad
               \sum_{j\ge1}a_j=\theta-\gamma .
$$
Let $f(t)$ be the probability that $\gamma$ plus their sum exceeds $t$. This is the convolution of a step with the uniform probability measures, with $f=1$ up to $\gamma$ and $f=0$ from $\theta$ onwards. Its derivative of order $s$ is obtained by differentiating each of the first $s$ uniform densities once, giving signed measures of total variation $2/a_j$. One further uniform convolution makes the remaining step continuous. The resulting derivative is continuous with norm at most $\prod_{j\le s}2/a_j$, as required. This argument can equivalently be read in distributions. It gives a concrete nonincreasing choice.

## 2. Cancellation of the three unrestricted moments

Write $V$ for the prime indicator and $\langle F,H\rangle$ for the sum of $F(n)H(r)$ over the unit pairs specified above. For $Q\le N^2$, the two estimates
$$
 \sum_{(d,Q)=1}\frac{\mu(d)}{d} f(\log d/L)\ll_{f,A} L^{-A},
 \qquad
 \sum_{(d,Q)=1}\frac{\mu(d)}{\phi(d)} f(\log d/L)\ll_{f,A} L^{-A}    \tag{4}
$$
are uniform. Here is one justification. Start with the coefficients $\mu(d)/d$. Their partial sums to $t\ge2$ are $O_A((\log t)^{-A})$ by the classical prime number theorem with zero-free-region error and partial summation, including $\sum \mu(d)/d=0$. To remove primes dividing $Q$, convolve at those primes with coefficients $p^{-j}$ at $p^j$, $j\ge0$. For the second estimate the additional local correction at $p\nmid Q$ has coefficients $-1/(p^j(p-1))$ at $p^j$, $j\ge1$, and constant term one. This follows by dividing $1-X/(p-1)$ by $1-X/p$.

The correcting convolution has absolute mass $\ll (\log N)^{O(1)}$ by Mertens and a moment with weight $d^{1/2}$ bounded by $\exp(O(\sqrt L))$. For the latter, the product away from $Q$ converges and $\sum_{p\mid Q}p^{-1/2}\ll\sqrt L$ by ordering the at most $O(L)$ prime divisors. Split the correcting index at $N^{\gamma/2}$, with $f=1$ up to $\gamma$. Above it the moment bound beats every log power, including the $O(L)$ harmonic mass left over. Below it partial summation against $f$ needs the Möbius partial sums only from $N^{\gamma/2}$ onwards. This proves (4).

The [Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf) for the prime in $I$ opposite $d\mid n$ evaluates $\langle S_f,V\rangle$ to $O_A(NL^{-A})$: the moduli are at most $N^\theta$, the reduced residue is $N\bmod d$, and the main term vanishes to this precision by the second estimate in (4). For prime $r$ only the possible prime divisor $r=N/2$ of $N$ needs omission, costing $N^{o(1)}$ even after the divisor expansion. The same holds for $\langle V,S_g\rangle$.

For $\langle S_f,S_g\rangle$, open both divisors $d,e$. The unit condition needs $(de,N)=(d,e)=1$. Conversely for these moduli CRT and inclusion-exclusion on $N$ give
$$
       \#\{n\in I:d\mid n,\ e\mid N-n,\ (n,N)=1\}
            =\frac{\phi(N)}{3de}+O(\tau(N)).
$$
The total error is $N^{2\theta+o(1)}$. Apply the first estimate in (4) to $e$ with $Q=dN$ and bound the outer harmonic sum by $O_f(L)$. This yields the same arbitrary-log error. Now $(S_f-V)(S_g-V)$ selects precisely the two-composite moment, and expanding it proves (1). Using just $\langle S_f,V\rangle$ gives the one-sided version.

## 3. Uniform sieve after fixing some factors

For $R\ge1$ put
$$
       b=\log(4R),\qquad D=A_0 R b^2,\qquad z=N^{1/D}
$$
with a sufficiently large absolute constant $A_0$. Let $d$ be a modulus built from prescribed factors assigned to $n$ or $r$, with no prime assigned to both. Allow also prescribed squares. Suppose
$$
                     d\le N^{1-1/(2b)}.
$$
The assignments specify a single residue for $n\bmod d$. For $n$ in this progression, exclude $\ell\mid n(N-n)$ at all primes $\ell\le z$ outside $d$. The number left is at most
$$
                 \ll 3^{\omega(d)} \frac{U_N D^2}{d}.              \tag{5}
$$
For $z<2$ this follows by counting the progression since $D>L/\log2$, $d\le N$ and $\mathfrak S(N)$ is bounded below.

For clarity we give the argument for $z\ge2$ using the [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/). At the allowed sieve primes let $a(\ell)=\nu_\ell/\ell$ and $b_1(\ell)=a(\ell)/(1-a(\ell))$, extended multiplicatively on squarefree products. Put $w=z^{A_1}$, with $A_1$ a sufficiently large absolute constant, and $H=\sum_{s\le w} b_1(s)$ on these products. The sum without the size restriction is $\prod(1-a(\ell))^{-1}$. Under its normalized weights the average $\log s$ is $\sum a(\ell)\log\ell\ll\log z$ by Mertens, so $H$ is at least half the full product.

Take weights supported on the same products through $w$ given by
$$
        \lambda_d' a(d)=\sum_{\substack{s\le w\\d\mid s}}
                  \mu(s/d)\frac{\mu(s)b_1(s)}{H}.
$$
Here the subscript $d$ in this display is a dummy sieve index, independent of the progression modulus. We have $\lambda_1'=1$ and $|\lambda_d'|\le1$. Indeed the absolute numerator factors as $b_1(d)\sum_{t\le w/d,(t,d)=1} b_1(t)$, while $H$ includes every product of such a $t$ with every divisor of $d$. Squaring the divisor sum of the weights over divisors of $n(N-n)$ majorizes the indicator of survival. The main quadratic form is
$$
 \sum_{a_1,a_2}\lambda_{a_1}'\lambda_{a_2}'a([a_1,a_2])
 =\sum_s\frac1{b_1(s)}\left(\sum_{s\mid j}\lambda_j'a(j)\right)^2
 =1/H
$$
by Möbius inversion, where brackets denote the lcm. The total counting error is $O(w^4)$ since each pair of indices introduces at most $w^2$ residue classes within the progression parameter. Choosing $A_0$ large after $A_1$ gives $4A_1/D\le1/(4b)$. Hence $w^4\le(N/d)z^{-1}$ and the error is $\ll (N/d)/(\log z)^2$. Finally
$$
           \prod_{\ell\le z,\ \ell\nmid d}(1-\nu_\ell/\ell)
            \ll 3^{\omega(d)}\mathfrak S(N)/(\log z)^2.
$$
This follows from Mertens, the bound $(1-\nu_\ell/\ell)^{-1}\le3$, and the absolute convergence of the factors for $\ell\nmid N$ in the normalized product. This proves (5).

## 4. Exposing the small primes on both sides

By symmetry take $k(n)=R$, $k(r)=k\le R$. Let $s,t$ count their respective distinct prime divisors up to $z$. For a fixed set of $s$ such primes of $n$, finite differences give
$$
 |S_f(n)|\le 2^{R-s} C_0^{s+1}s!\log^{2s}(2s+2)
                     \prod_{p\mid n,\ p\le z}\frac{\log p}{L}.        \tag{6}
$$
Indeed each of the other $R-s$ primes can be included or omitted. The alternating sum over the $s$ primes is an iterated integral of the $s$-th derivative over their log lengths. This remains valid with prime powers in $n$ since $\mu$ removes nonsquarefree divisors. For $s=0$ increase $C_0$ to cover the sup norm. Use the analogous inequality for $r$.

Of the $R-s$ primes of $n$ above $z$, also prescribe the smallest
$$
                     m=\lfloor(1-1/b)(R-s)\rfloor .
$$
When $R=s$ take $m=0$. Their product is at most $N^{1-1/b}$ by averaging ordered logarithms. Together with all small primes from both sides (even if one is taken twice to test a square), their product is at most $N^{1-1/b+(2R+1)/D}\le N^{1-1/(2b)}$. Thus the sieve (5) applies. No ordering among omitted factors has to be imposed on this upper bound. Each original unit pair is covered by its prescribed subsets, even if an unrestricted upper count covers other pairs several times.

In units of $U_N D^2$, absorb the powers of 2 and 3 and fixed sup norms into $C^R$. The sum of the $s$ small weights in (6) with the harmonic denominators of (5) is at most
$$
 s!\log^{2s}(2s+2)\frac1{s!}
    \left(\sum_{p\le z}\frac{\log p}{pL}\right)^s
           \le \left(\frac{C b^2}{D}\right)^s
           \le (C/R)^s.                                              \tag{7}
$$
The same estimate for $t$ introduces $(C/R)^t$. If a least prime at most $N^\sigma$ is required on the first side and $\sigma\le1/D$, take one of the $s$ small primes up to that bound. This replaces one harmonic bound $C/D$ by $C\sigma$, at a cost of at most $s$ choices. If $s=0$ there are then no terms. For $\sigma>1/D$ the factor $D\sigma$ costs nothing in an upper bound. The same reasoning applies to the second side independently. These polynomial losses in $R$ are absorbed by enlarging $C^R$.

For a square of a small prime on either side, prescribe the square instead, gaining $1/p$ in its harmonic sum in (5). Then $\sum_{p\le z}\log p/(p^2 L)\ll1/L$. This gives an extra factor $1/L$ instead of $\sigma$, again up to polynomial losses in $R$.

## 5. Large primes and summation

For the $m$ selected primes above $z$, their product is at most $N$. Insert $e^R\prod p^{-R/L}\ge1$ in the harmonic upper bound. The total is at most
$$
              \frac{e^R}{m!}
              \left(\sum_{z<p\le N}\frac{\exp(-R\log p/L)}p\right)^m
          \le \frac{e^R}{m!}\big(C\log\log(10R)\big)^m.                \tag{8}
$$
For the last step split $\log p/L$ at $1/R$. Below the split, Mertens gives $O(1+\log(D/R))$ including when $z<2$. Above it use intervals $(2^j/R,2^{j+1}/R]$ on the same log scale. Each has bounded prime reciprocal mass, and the weights are at most $\exp(-2^j)$. Here $D/R=A_0 b^2$.

Combine (5)–(8) and use $R^m/m!\le e^R$. The polynomial number of choices for $k,s,t$, the orientation and the prefactor $D^2$ fit into a further $C^R$. Since
$$
                 s+m\ge R-R/b-1,\qquad R^{R/b+1}\le C^R,
$$
we obtain (2), as well as the small-factor versions and the small-square estimate. To estimate squares with base greater than $z$, first sum (2) on $R>L^{1/3}$, giving $o(U_N/L)$. On the remaining ranks $z\ge\exp(L^{1/2})$ for all sufficiently large $N$. There are $O(N/z)$ integers divisible by any such square, by summing $N/a^2$ over integers $a>z$. The two scores cost at most $O(4^R)$ together. Summing over these ranks is still $o(U_N/L)$.

Finally the bases $C\log\log(10R)/R$ decrease and are below $1/2$ for large enough $R$. The tail from $K$ is bounded by twice its first displayed bound. Summing the small-prime and square costs and using (1) proves (3).

## 6. A stronger signed estimate for every set of small prime divisors

**Theorem 21 (unconditional).** Fix $\gamma>0$ so both kernels equal 1 on $[0,\gamma]$. Choose
$$
                 0<\eta<\min(\gamma,1/2-\theta).
$$
For any integer $K\ge2$ put $z_0=N^{\eta/K}$ and let $T(a)$ be the set of **all distinct primes** up to $z_0$ dividing $a$. Form the table
$$
 B(A,B')=\sum_{\substack{n+r=N\ \text{as above}\\
              n,r\ \text{squarefree composites}\\
              T(n)=A,\ T(r)=B'}} S_f(n)S_g(r).
$$
For each fixed $M>0$, uniformly in $K$ and the even target, there is a constant $C_1$ depending only on $f,g,\eta$ such that
$$
 \sum_{A,B'}\left|B(A,B')-G(N){\bf1}_{A=B'=\varnothing}\right|
   \ll_{f,g,\eta,M}
        NL^{-M}+U_N\left(\frac{C_1\log\log(10K)}{K}\right)^K.        \tag{9}
$$
The absolute values here are **outside** each signed sum. In particular
$$
       \boxed{\ \left|G(N)-D_{K,\eta/K}(N)\right|
              \ll_{f,g,\eta,M} NL^{-M}
                   +U_N\left(\frac{C_1\log\log(10K)}{K}\right)^K .\ } \tag{10}
$$
There is no $1/K$ or $1/L$ loss on the right of (10) relative to $U_N$ apart from the arbitrary-log term. One can take $K$ fixed at any desired precision, or take $K=\lceil(M+3)\log L/\log\log L\rceil$ for sufficiently large $N$ to make the whole error $O_{f,g,\eta,M}(NL^{-M})$. In that latter range all surviving prime factors exceed $\exp(\eta L/K)$.

For comparison, the [joint marked estimate](../double_tag/Proof.md) concerns two nonempty sets of prime labels on an odd-rank covariance with a different weight. Here arbitrary profiles on the full initial prime interval, including empty profiles, are covered at once, and the prime-pair count is isolated in one entry.

### 6.1. From arbitrary sets to short additional divisors

Use any real $F(A,B')$ of absolute value at most one, allowed to depend on $N,K$. Multiplying by $F(T(n),T(r))$ is equivalent to inserting
$$
             \sum_{d\mid n,\ e\mid r} c(d,e)
$$
where $d,e$ are squarefree products of primes $\le z_0$ and $|c(d,e)|\le2^{\omega(d)+\omega(e)}$. This follows by subset Möbius inversion in both arguments. In particular $c(1,1)=F(\varnothing,\varnothing)$. Truncate **separately** to $\omega(d),\omega(e)\le K$, and write $F_0(n,r)$ for the resulting weight. Each external divisor is at most $N^\eta$. On a pair with $\max(k(n),k(r))\le K$ nothing changes. On the other pairs the error in the weight is at most $1+3^{k(n)+k(r)}$. Thus for the composite table, (2) absorbs this error into the second term of (9), with an enlarged constant. The same estimate holds with prime indicators in place of either score because a prime in $I$ has score one.

### 6.2. Cancellation with external divisors and squarefree restrictions

In the rest of the proof every sum has weight $F_0(n,r)\mu^2(n)\mu^2(r)$. We show that the three unrestricted moments in §2 still vanish to error $O_M(NL^{-M})$, uniformly in the weight. We give details since the moduli and the number of profiles are not fixed.

Expand each squarefree condition by $\mu^2(n)=\sum_{a^2\mid n}\mu(a)$, stopping at $a\le L^J$ for a sufficiently large fixed $J=J(M)$. A prime leg can omit its squarefree expansion. The error for either cutoff has support on at most $O(NL^{-J})$ integers by the union bound for squares. The unexpanded scores, absolute external divisor sums and truncated square sums are each bounded by fixed powers of $\tau(n)\tau(r)$ with constants independent of $K,J$. By Cauchy and the elementary fixed divisor moments $\sum_{j\le N}\tau(j)^b\ll_b NL^{2^b}$ this error is acceptable. For the moment bound use $\tau^b\le\tau_{2^b}$ for positive integral $b$, by comparing successive ratios at prime powers, followed by the elementary divisor sum.

On the side $n$ put $D_1=[d,a^2]$. On the side $r$ write $D_2=[e,b^2]$ with $b\le L^J$. With a score divisor $q$ on the first side let $m=[D_1,q]$; use $m'=[D_2,q']$ on the second side. All moduli in the unit sum must be coprime to $N$. Each is $\le N^{\theta+\eta}L^{2J}$. At fixed $m$ the triples $d,a,q$ are each divisors of $m$ and their total absolute weight, including the part $2^{\omega(d)}$ of the external bound, is $\ll_f \tau(m)^4$. The corresponding estimate holds on the other side and does not require that $c(d,e)$ factor.

With a prime on the second side we have $e=1$ because this prime exceeds $z_0$. The progression errors for the first side sum to $O_M(NL^{-M})$ by divisor-weighted Bombieri–Vinogradov. Explicitly, for moduli in the above range, the maximum error $E(m)$ in a reduced class is $\ll N/\phi(m)$ by trivial counting, and
$$
 \sum_m \tau(m)^4 E(m)
 \le\left(\sum_m E(m)\right)^{1/2}
      \left(\sum_m\tau(m)^8 E(m)\right)^{1/2}.
$$
The first sum has arbitrary logarithmic saving since $\theta+\eta<1/2$. The second sum is at most $N$ times a fixed log power using $m/\phi(m)\le\tau(m)$. The possible central prime divisor of $N$ again costs $N^{o(1)}$.

In its main term fix $d,a$ and split the squarefree $q=u v$ with $u\mid\operatorname{rad}(D_1)$ and $(v,D_1N)=1$. Then $m=D_1 v$. The inner harmonic sum equals
$$
 \frac1{\phi(D_1)}
   \sum_{u\mid\operatorname{rad}(D_1)}\!\!\mu(u)
   \sum_{(v,D_1N)=1}\frac{\mu(v)}{\phi(v)}
               f\left(\frac{\log u+\log v}{L}\right).
$$
The estimate (4) applies with arbitrary accuracy **uniformly** in $u$: $\log u/L\le\eta+2J\log L/L$ leaves a fixed positive flat width, for example $(\gamma-\eta)/2$. Also $D_1N\le N^2$. The remaining sums cost at most a fixed log power by the divisor bounds above, so this proves the mixed moment estimate in both orientations.

With both scores, CRT gives the main coefficient $\phi(N)/(3mm')$ when $(m,m')=1$ and zero otherwise, with total error $N^{2(\theta+\eta)+o(1)}$ by the same multiplicity bounds. Fix the first side and $e,b$, requiring $(D_2,mN)=1$. Split $q'=uv$ with $u\mid\operatorname{rad}(D_2)$ and $(v,D_2mN)=1$. Now use the first estimate of (4) with $g$ shifted by $\log u/L$. The new removed modulus satisfies $D_2mN\le N^{1+\theta+2\eta} L^{4J}\le N^2$ for large $N$. The rest costs only a fixed log power, since the remaining harmonic denominators are $m D_2$ and the multiplicities and the number of choices for $u$ are divisor-bounded. This proves cancellation of the third moment.

### 6.3. Recovering the table

Expand the product $(S_f-V)(S_g-V)$ with the weight of §6.2. The three moments just bounded leave exactly $G(N)F(\varnothing,\varnothing)$ up to the arbitrary-log error, since both prime profiles are empty. Restore $F$ by §6.1. The bound is independent of its values, so choose the signs of the individual table errors to get (9). Retaining the empty entry and removing ranks at least $K$ by (2) gives (10). The claimed choice of growing $K$ follows by taking logs of the error base.

This argument gives a test for all prescribed even targets simultaneously in the sense of a uniform error bound. It supplies no positive sign on the empty entry. In particular taking $K$ large only makes the error small. It increases the number of retained factor patterns too.
