# Four genuine primes with one marked prime in the modulus

Keep $L,W,M,g_N$ and the definitions (1) of [Theorem 52](LowMultipliers.md), now using $z=.12$ and either $y=.228$ or $y=.220$. Include $k=4$ by the identical rule when specified. Thus the multiplier $a$ has $k-1$ prime factors above $N^z$, $a\le N^{1-1/k}$ and its largest factor has exponent at most $1-\log_N a$. The two completions
$$
                    aq+p=aq'+p'=N,\qquad q\ne q'
$$
in $Z_k$ require four distinct primes. All the statistics here exclude $a=1$ except for the explicit $g_N$ term. Define $A,Y,Z$ by adding the corresponding $A_k,Y_k,Z_k$ over the indicated ranks.

**Proposition 74.** Use the distribution inputs of [Proposition 73, part 4](DoubleLinear.md#4-one-genuine-prime-against-the-other-weight), in particular [Lichtman, Propositions 3.2 and 5.2](https://arxiv.org/pdf/2309.08522#page=20) with $\theta=7/32$ and large residue. Then the following strict bounds hold. The first column of inequalities is uniform over sufficiently large even $N$. The last three columns refer to any sequence on which $g_N\to0$.

| $y$ | ranks | $g_N+Y$ | $\liminf Y/A$ | $\liminf Z/A$ | $\liminf Z$ |
|---|---|---:|---:|---:|---:|
| .228 | 2, 3 | $>2.89394$ | $>1.30184$ | $>1.69480$ | $>3.76746$ |
| .220 | 2, 3, 4 | $>3.12153$ | $>1.34240$ | $>1.80204$ | $>4.19036$ |

In particular it would suffice to prove an upper bound $Z\le1.69480 A+o(1)$ in the first row, or $Z\le1.80204 A+o(1)$ in the second, to get $\liminf g_N>0$. These upper bounds are open here. The measure $A$ is a fixed simplex integral for each row.

## 1. Two levels

Use $T_0,T_1$ from Theorem 52 with the new cuts. The source consists of genuine primes $p$ with weight $W((N-p)/N)(\log p/L)/M$ and $(p,N)=1$. Sieve $n=N-p$ by primes through $N^z$. In $T_1$ mark one divisor prime of exponent $x\in(z,y)$ in every possible way. Put
$$
 d_0=.554,\quad
 h(x)=\min\left(\frac{1+x}2,1-\frac{\theta+3x}2,
                       \frac53-\theta-4x\right)-.0002.
$$
Partition the marked range into cells $[u,v]$ of length $1/20000$ assigning endpoints just once. Write $d=\min(h(u),h(v))$ in a cell. We claim
$$
\begin{split}
 T_0&\ge \frac{e^{-\gamma_E}}z f(d_0/z)-o(1),\\
 T_1&\le \frac{e^{-\gamma_E}}z
              \sum_{[u,v]}\int_u^v F((d-x)/z)\,\frac{dx}x+o(1).
\end{split}                                                     \tag{1}
$$
Here $f,F$ are the lower and upper linear sieve functions. We give the grouping proof, since the average over the mark is essential for the improvement in (1).

Use primes between $N^\delta$ and $N^z$ missing $N$ in the decreasing Rosser lists of Proposition 73. For $T_0$ use the lower weight at level $N^{d_0}$, with the cube test at **even** positions. At the first position $p_1^2<N^{d_0}$ holds automatically. For $T_1$ with mark $r$ use the upper weight at level $N^d/r$, with the cube test at odd positions. The actual modulus includes $r$. In the second weight the comparisons involving $r$ are separated together with the comparisons on the list. The sign of the first omitted branch gives the required inequalities for both weights.

As in Proposition 73 the logarithmic lengths $t_i$ of the dyadic lower endpoints of a contributing box satisfy
$$
                 \sum_{i<j} t_i+2t_j\le D
$$
at every step, where $D=d_0$ in the first case and $D=d-b$ with $b$ the dyadic mark exponent in the second. One may truncate the dyads at the mark cell boundaries and use the truncated lower endpoints. After removing any prefix the remaining list can be divided into two groups of any prescribed nonnegative capacities summing to the remaining budget.

For the small primes $\le N^\delta$ first expand the signed list, then apply the fundamental lemma at level $N^\omega$ separately to each term with the appropriate sign. This introduces a coefficient on $c\le N^\omega$ disjoint in prime support from the lists and the mark. The principal-term errors are bounded in absolute value, in units of our normalized count, by
$$
              O\left(\delta^{-2}\exp(-\omega/\delta)\right)+o_\delta(1)
$$
for sufficiently large $\omega/\delta$. Indeed the product on small primes, times $L/\mathfrak S(N)$, is $O(1/\delta)$, and the sum of absolute list densities is bounded by $\prod_{N^\delta<p\le N^z}(1+1/(p-1))\ll1/\delta$. The total harmonic mark mass is bounded. We keep $\omega$ fixed and let $\delta$ decrease after the large $N$ limit. In the main terms the full local product through $N^z$ is $(1+o(1))\mathfrak S(N)e^{-\gamma_E}/(zL)$. Deleting primes from the Rosser lists decreases their normalized omitted-branch excess or deficit, as in Proposition 73, part 1, for the respective sign. This allows the usual linear sieve coefficients on the full interval. Summation of $1/(r-1)$ by Mertens gives the integral in (1), since the ratios lie in a fixed compact subinterval of $(1,\infty)$. Primes dividing $N$ above the small cut have negligible harmonic mass.

## 2. Distribution for the composite moduli

It remains to justify the replacement by principal terms. Use the prime decomposition and coefficient separation of Proposition 73, parts 2 and 4. The list lengths are bounded in terms of $\delta$, the small part $c$ is recoverable in each coefficient, and a mark is distinguished by its size. The Type I and two-long-variable steps there apply since the total level exponent is $<.60$ for $\omega$ small. For the use of Proposition 5.2 let $\ell=\log_N V$ be the selected variable exponent, $e>0$ sufficiently small as in Proposition 73. We have $\ell\le1/3+e+o(1)$.

* For $T_0$ treat boxes of total list exponent $<.109$ directly by Bombieri–Vinogradov before decomposing the primes. Otherwise choose the shortest prefix of sum $b\ge.109$, so $b\le.218$ by decreasing order and $t_1\le .12$. Give the prefix to $Q_2$ and put $d=d_0$.
* For $T_1$ give the mark alone to $Q_2$, so $u\le b\le v$. Retain the level $d$ of the cell.

In each case choose capacities $a=\min(d-b,\max(0,\ell-2e))$ and $d-b-a$ for $Q_1,Q_3$, and put $c$ with $Q_3$. Empty groups are allowed as in Proposition 73. Then $Q_1<V/X^e$ on the prime dyad of scale $X$, and up to $O(e+\omega)+o(1)$ the remaining exponents to be compared with $1,2,2$ are at most
$$
 \max(2d-b,2/3+b),\qquad
 \theta+\max(2d+3b,1/3+d+4b),\qquad
 2\theta\max(d-2b,1/3-b)+\max(2d+3b,1/3+d+4b).
$$
These follow by substituting the capacities in the two cases $a=\ell$ and $a=d-b$ ignoring the small margins. In both lists the third bound is no larger than the second. For the unmarked list the first is at most $.999$ and the second is below $1.99$. In the marked cells the defining three affine functions of $h$ enforce all inequalities with fixed slack. The $2/3+b$ condition is automatic. Thus sufficiently small $e,\omega$ give the requisite power margins. The arbitrary logarithmic savings then absorb the dyadic and separation costs. This proves (1) using the cited distribution estimates.

## 3. Enclosures and recombination

Define $J(t)=0$ for $t\le2$ and $J(t)=\int_2^t\log(v-1)\,dv/v$ above 2. The right side of the lower estimate (1) minus half the upper main term is
$$
 B_y=\frac{2}{d_0}\left(\log(s-1)+\int_2^{s-2}\frac{J(t)}{t+1}\,dt\right)
       -\sum_{[u,v]}\int_u^v
                 \frac{1+J((d-x)/z-1)}{x(d-x)}\,dx,\qquad s=d_0/z.
$$
This follows from the delay equations since $4<s<5$ and $1<(d-x)/z<4$. In [check_marked_levels.py](check_marked_levels.py) the increasing integrand of $J$ on $[2,3]$ is bounded by left and right rectangles of width $1/5000$, using the directed log series of [Theorem 44](check_multiplier_chen.py). In the positive integral use the lower left value of $J$ and the right denominator and omit the partial last cell. In each subtraction take the upper primitive rounded up to the next grid point at $x=u$ and denominator $u(d-v)$. The rank integrals use the recursion of Theorem 52 with mesh $1/500000$. In particular
$$
\begin{array}{c|ccc}
 y&B_y\text{ lower}& A_2+A_3\text{ upper}& A_4\text{ upper}\\ \hline
 .228&3.0119878&2.222949&.0295120\\
 .220&3.1215369&2.285057&.0402761
\end{array}
$$
Since $z+4y\ge1$ and $n<N$, five or more factors cannot give positive weight. As in Theorem 52 we get $g_N+Y_2+Y_3+Y_4\ge B_y-o(1)$. Only in the first row use $Y_4\le4A_4+o(1)$. In both rows $Y^2\le(A+o(1))(Z+o(1))$ by Cauchy, since the omitted diagonal costs $O(N^{3/4}/M)$ times the bounded first moment. Using the unshortened rational bounds gives the table. $\square$
