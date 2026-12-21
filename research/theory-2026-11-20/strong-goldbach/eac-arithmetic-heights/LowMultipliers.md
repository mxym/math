# A four-prime criterion on just prime and semiprime multipliers

Use the symmetric central weight $W=w^2$ and the scale $M=SN\int W/L^2$ of [Theorem 45](FourPrimeVariance.md). In this note **there is no shrinking roughness parameter**. Fix
$$
                        z=1/10,\qquad y=23/100.
$$
For $k=2,3$ let $\mathcal C_k$ consist of squarefree $a$ coprime to $N$, with $k-1$ prime factors all $>N^z$ and
$$
                     t_a=1-\log a/L\ \ge\ \log P^+(a)/L .
$$
Thus $a$ is a prime $\le N^{1/2}$ or a product of two distinct primes $\le N^{2/3}$ (the bound is on the product). The completed list $\mathbf t(a)$ contains the $k-1$ prime logarithms divided by $L$, followed by $t_a$. For any such list define
$$
       H(\mathbf t)=\left(1-\tfrac12\#\{i:t_i<y\}\right)_+,\qquad
                       v_a=H(\mathbf t(a))/t_a .
$$
Write $c_a(q)$ and $X_a$ as in Theorem 45 with $\eta=z$, using genuine primes $q,p=N-aq$. In particular $q\ge N^{1/3}/3$. Define
$$
 \begin{split}
  A_k &=\int_{\min t_i\ge z} H(\mathbf t)\,d\lambda_k(\mathbf t),\\
  Y_k &=\sum_{a\in\mathcal C_k} v_a X_a/a,\\
  Z_k &=\frac1{M^2}\sum_{a\in\mathcal C_k} a v_a\sum_{q\ne q'} c_a(q)c_a(q').
 \end{split}                                                        \tag{1}
$$
Here $\lambda_k$ is the simplex measure of Theorem 45. Thus $A_k$ is a fixed explicit number. All four prime variables of a term of $Z_k$ are distinct. Only the multipliers of the two specified ranks occur. In particular testing $Z_2,Z_3$ does not require finding any prime pair at $a=1$.

**Theorem 52.** For all sufficiently large even $N$,
$$
       g_N+Y_2+Y_3>2.8768,\qquad A_2+A_3<2.4183.                    \tag{2}
$$
On every sequence with $g_N\to0$, the following stronger relative statements hold:
$$
 \liminf_N\frac{Y_2+Y_3}{A_2+A_3}>1.1896,\qquad
 \liminf_N\frac{Z_2+Z_3}{A_2+A_3}>1.4152,\qquad
                 \liminf_N(Z_2+Z_3)>3.4222.                         \tag{3}
$$
Consequently for each sufficiently large member of such a sequence at least one of $Z_2/A_2,Z_3/A_3$ exceeds $1.4152$. Uniformly bounding their weighted average by $1.4152+o(1)$ would imply a positive lower limit for $g_N$. The upper bound we can prove directly is $Z_k\le4Y_k+o(1)$. Under the stronger parity saturation condition of [Theorem 31](ShiftRigidity.md),
$$
          (Y_2,Y_3,Z_2,Z_3)=(2A_2,0,4A_2,0)+o(1).                   \tag{4}
$$
The results do not exclude either alternative of Theorem 30.

## 1. Recombining by the largest prime

Define an auxiliary $\mathcal C_4$ and $Y_4,A_4$ by the same rule with three prime factors in $a$. In all three cases
$$
       \sum_{a\in\mathcal C_k} v_a/a=A_k+o(1),\qquad
                            Y_k\le4A_k+o(1).                        \tag{5}
$$
For the first identity apply prime harmonic summation to the unordered $k-1$ factors. The measure before ordering the last coordinate above all others is $kt_k\,d\lambda_k$, by (4) of Theorem 45. Dividing by $t_k$ and selecting the last coordinate as largest gives exactly $d\lambda_k$ on symmetric tests. Ties and the cut at $y$ have measure zero. The second inequality follows from (6) of [Theorem 47](FiniteFourPrime.md), since $v_a\le k$ and $z$ is fixed. One can apply it at $\eta=.005$ and restrict to $\mathcal C_k$. There $q\ge N^{1/k}/3$ automatically.

The actual sum $Y_k$ equals, up to $o(1)$,
$$
     \frac1M\sum_{\substack{n+p=N,\ p\ {\rm prime}\\
                      \mu^2(n)=1,\ \omega(n)=k,\ P^-(n)>N^z\\(n,N)=1}}
            W(n/N)\frac{\log p}L
              \left(1-\frac12\#\{\ell\mid n:\ell\ {\rm prime},\
                                              \ell<N^y\}\right)_+.   \tag{6}
$$
Indeed in each term choose the largest factor $q$ of $n$. Its true exponent differs from $t_a$ by $O(1/L)$, so its log weight cancels $1/t_a$ with relative error $O(1/L)$. Its exponent is above $y$ for large $N$ since $1/k\ge1/4$. An extra choice of $q$ allowed by the completed list is within $O(1/L)$ of a tie for largest. For any fixed strip of width $\epsilon$ about a tie, (5) with the additional strip bounds its mass by four times the corresponding simplex integral plus $o_\epsilon(1)$. Sending $\epsilon$ down to zero removes these terms. This also permits harmless endpoint conventions in the fixed cuts.

## 2. A lower sieve and one switched rank

Use the genuine prime $p$ as source for $n=N-p$ with weight $W(n/N)(\log p/L)/M$. Let $T_0$ be the total on $P^-(n)>N^z$, $T_1$ the total there with one mark for each prime divisor below $N^y$. Impose the unit condition in both. The lower and upper linear sieve at levels $D=N^{1/2}\exp(-\sqrt L)$ and $D/\ell$ for a mark $\ell$, respectively, give
$$
 T_0-\tfrac12T_1\ge D_* -o(1),\qquad
 D_*=\frac{e^{-\gamma_E}}z\left(f(5)-\frac12
               \int_z^y F((1/2-x)/z)\frac{dx}{x}\right).             \tag{7}
$$
Here $f,F$ are the dimension-one sieve functions. This is the direct term of [Theorem 44, section 2](MultiplierChen.md#2-retaining-all-coefficient-weights-in-the-switch), on the prime source with $a=1$ and the present weight and cuts. Indeed the mark has density $1/(\ell-1)$ off $N$, the other densities are $1/(p'-1)$ off $N$, and repeated occurrences of the marking prime need no separate condition since it exceeds $N^z$. The actual moduli $\ell d\le D$ have divisor multiplicity, covered by maximal prime Bombieri–Vinogradov and partial summation. The endpoint ratios are between $2.7$ and $5$, so the logarithmic reserve has no effect on the displayed main term.

Nonsquarefree survivors have a square divisor of a prime above $N^z$, hence cost $o(1)$. If $n$ has at least five factors and at most one mark then $n\ge N^{z+4y}>N$. Thus only ranks 1 through 4 have positive weight. Replacing the negative weights by zero and using (6) gives
$$
          g_N+Y_2+Y_3+Y_4 \ge D_* -o(1).
$$
On rank 1 inserting the additional $\log n/L$ costs $o(1)$ by the upper sieve. Applying (5) only to rank 4 now gives
$$
                   g_N+Y_2+Y_3 \ge D_*-4A_4-o(1).                  \tag{8}
$$

## 3. Directed constants and the four-prime conclusion

By the [delay equations evaluated in Theorem 44](MultiplierChen.md#3-a-directed-evaluation), (7) simplifies to
$$
       D_*=2\log(108/23)-2\int_2^3
            \frac{\log(v-1)}v\log\frac{(v+1)(4-v)}4\,dv .            \tag{9}
$$
For the constant in (9) the initial lower term is $4\log4$, and the first marked integral costs $2\log(92/27)$. For the integral correction to the upper term, at fixed $2\le v\le3$ the mark runs from $.1$ to $(4-v)/10\le y$. The cost inside the integral is then $2\log(4(4-v)/(v+1))$ against $\log(v-1)/v$. Subtract this from the lower correction $4\log(4/(v+1))$.

Write $I_k(t)=\int_{\min t_i\ge t}d\lambda_k$, taking $I_1(t)=1$ for $0<t\le1$. By choosing the smallest coordinate and rescaling the others,
$$
 I_k(t)=\int_t^{1/k}\frac{I_{k-1}(x/(1-x))}{x(1-x)}\,dx
       \quad (t\le1/k),
 \qquad I_k(t)=0\quad(t>1/k).
$$
Our weight is 1 when all coordinates exceed $y$, and $1/2$ when exactly one is below $y$. Thus
$$
      A_k=I_k(y)+\frac12\int_z^y\frac{I_{k-1}(y/(1-x))}{x(1-x)}\,dx .
$$
The [integer and rational calculation](check_low_multipliers.py) gives
$$
 \begin{split}
     D_*&\ge 3.033722158118026,\\
     A_2&\le 1.70282978637704,\quad A_3\le .71539499054712,\quad
                                      A_4\le .039225783518765 .
 \end{split}                                                        \tag{10}
$$
For (9) the two logarithms in the integrand are nonnegative with arguments in $[1,2]$. The absolute second derivative of their product divided by $v$ is bounded by 20 there by the product rule. Use the upper midpoint rule with this remainder and the same directed odd series as in Theorem 44, writing $108/23=2\cdot54/23$. For the other integrals use mesh $1/100000$. Both integrands decrease on their ranges. Use the left endpoint and round the argument of the previously tabulated $I_{k-1}$ down to the mesh. Round each mass increment upward in units of $10^{-14}$, allowing a full last interval at $1/k$. Only entries at or above $y$ are needed for the recursion. This gives the displayed enclosures without numerical assumptions on the prime counts.

In particular $D_*-4A_4>2.8768$, and the ratio $(D_*-4A_4)/(A_2+A_3)$ exceeds $1.1896$ with **square exceeding $1.4152$**, using the rational bounds before shortening the constants. On each of the two multiplier sets $X_a$ is uniformly bounded by the individual sieve of Theorem 46. The diagonal in $\sum v_a X_a^2/a$ has normalized cost $o(1)$ since $a\le N^{2/3}$, $v_a\le3$ and the first moments are bounded. Thus Cauchy and (5) give
$$
       (Y_2+Y_3)^2\le(A_2+A_3+o(1))(Z_2+Z_3+o(1)).
$$
Together with (8) this proves (2) and (3). The unconditional upper follows by (7) of Theorem 47. Under saturation [Theorem 41](AllPrimeMultipliers.md) gives the approximation $X_a=1-\mu(a)$ in summed absolute error with weight $1/a$. The weights $v_a$ and $X_a$ are bounded here, so both moments converge to the claimed limits in (4). $\square$

The reference $A_k$ is a simplex integral, not a fitted average over targets. In particular (3) is a necessary excess at a prescribed exceptional target relative to an explicit model.
