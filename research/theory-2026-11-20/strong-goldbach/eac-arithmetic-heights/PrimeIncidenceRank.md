# The exact rank threshold for a mixed tensor of genuine prime entries

Write $N$ for a large even integer and $L=\log N$. Start with
$$
                 p_i(h)=1+a_i h,\qquad q_j(h)=N-1-a_j h .
$$
These satisfy $p_i(h)+q_i(h)=N$ for every $h$. Replacing $j=i$ by $j\ne i$ changes the sum by $(a_i-a_j)h$. We consider a **single tensor** with one entry for every choice of the indices and the common $h$. All entries are zero or one. No primality weights are used in its definition.

Use [Karalis and Cleveland, fixed shift, version 4](https://doi.org/10.5281/zenodo.24925514), abbreviated F, specifically Corollary 2.4 and Proposition 6.1 at the shift $+1$. As in [Proposition 97](FiveCofactor.md), these preprint estimates are analytic inputs. No Dirichlet zero hypothesis is needed. F, Theorem 1.15 concerns several primes with a common fixed shift and prime cofactor. Here the final form has slope of the opposite sign and intercept $N-1$ which grows with the target. We also need estimates after prescribing congruences and an exact linear independence statement.

**Proposition 109.** Fix $r,t\ge1$ integers and $A>0$. Put $m=\lfloor L^A\rfloor$. For all sufficiently large even $N$ one can take $Y$ a fixed power of $L$, $H=N/(3Y)$, $\mathcal H=(H,3H/2]\cap\mathbb Z$, and distinct odd $a_1,\dots,a_m\in(Y,1.01Y]$ such that the following hold. Each multiplier has a fixed number of distinct prime factors. The high probability choice described in Section 2 does not require testing any of the values $p_i,q_j$ for primality.

For $I\subset[m]$ with $|I|=r$ and $j\in[m]$ set
$$
       T_{I,j,h}=\mathbf1_{q_j(h)\ {\rm prime}}
                       \prod_{i\in I}\mathbf1_{p_i(h)\ {\rm prime}}
                 \qquad (h\in\mathcal H).
$$
These are central entries, in that all tested integers are in $[N/3,2N/3]$. The $n_0=\binom mr(m-r)$ vectors $T_{I,j,\cdot}$ for $j\notin I$ are linearly independent over $\mathbb Q$. Each has at least $\gg_r H/L^{r+1}$ ones. If the space spanned by the vectors with $j\in I$ has dimension $d$, the rank $R$ of the matrix with row index $(I,j)$ and column index $h$ satisfies
$$
                   n_0+\min(t,d)\ \le R\le\ n_0+d.                    \tag{1}
$$
In fact any linearly independent family of at most $t$ vectors with $j\in I$ can be adjoined to the entire first family while preserving independence.

In particular when $r=1$,
$$
 R>m(m-1)
 \quad\Longleftrightarrow\quad
 \exists i,\ h\in\mathcal H:\quad
                 1+a_i h,\ N-1-a_i h\text{ both prime}.                \tag{2}
$$
This concerns prime pairs **on the indicated grid**. A representation elsewhere need not increase this rank. We prove $R\ge m(m-1)$ and the criterion, leaving the strict inequality open.

## 1. A two-variable estimate with arbitrary separated coefficients

All precision parameters in this proof are fixed before $N$ grows. We first record an estimate that permits arbitrarily large fixed powers of log as savings, by increasing the number of factors. Let $D>30$ and $w=L^{100D}$. Put
$$
 F_w(v)=\mathbf1_{P^-(v)>w}\prod_{\ell\le w}(1-1/\ell)^{-1},\qquad
 \Lambda_*(v)=\mathbf1_{v\ {\rm prime}}\log v .
$$
Products indexed by $\ell$ are over primes. Choose sufficiently large $k$, then $B>300D$ sufficiently large, and set
$$
 Z_i=L^{7^{i-1}B},\quad Y=\prod_{i=1}^k Z_i,\quad
 0<\xi<1,\quad (1+\xi)^k<1.01 .
$$
Take products $a$ of one prime in each $(Z_i,(1+\xi) Z_i]$, restricting $a\equiv1\bmod W_0$ where $W_0=\prod_{\ell\le r+1}\ell$, and $(a,N-1)=1$. Call this family $\mathcal D$ with size $M$. Then
$$
                M\asymp_{k,B,r,\xi}Y/(\log L)^k .
$$
This follows by the prime number theorem in fixed progressions, even with every factor individually $1\bmod W_0$ for the lower bound. Removing primes of $N-1$ loses at most $O(L)$ possibilities in each interval.

For arbitrary complex weights $|u(a)|,|v(h)|\le1$ we have
$$
 \left|\mathbb E_{a\in\mathcal D,h\in\mathcal H}
 u(a)v(h)(\Lambda_*(1+ah)-F_w(1+ah))\right|\ll L^{-D}.                \tag{3}
$$
Here expectations are uniform, independently in the two variables. Use the decomposition of [Proposition 95, Section 1](LogQuotientLower.md) with $x=N$, $z=\exp(L^{.4})$, $U=x^{.1}$. For the Type II part use F with $\delta=.09$, $\zeta=\zeta_\beta=.4$, $C=1$, $E=4D+40$ and any fixed admissible remaining exponents, for instance $\theta_2=.01,\iota=.5,\varrho=.8$. Take $k$ so large that $\iota k>2(E+4C-2\zeta)+\varrho$ and then $B$ above F's threshold. The full bands $(Z_i,Z_i^2]$ are admissible. Proposition 6.1 permits the arbitrary weight $u$ extended by zero, and the cofactor weight is $v$ extended by zero. The multiplier normalization has bounded reciprocal cost and F's scale sum is $O(\log L)$. On contributing dyads the product of the lower lengths lies between $x^{3/4}$ and $x$, since $1+ah$ lies strictly inside $(x/3,.52x)$ for large $x$. There are $O(L)$ dyad pairs. As in [Proposition 97, (3)](FiveCofactor.md) restoring the second coefficient costs at most $L$. Thus the normalized bound is $O(L^{2-E/2+o(1)})$, since $N/(HM)\ll(\log L)^k$. Prime powers cost $O(N^{1/2}L^2/H)$.

For the short sum minus $F_w$ use [Proposition 95, (6)–(7)](LogQuotientLower.md#3-dispersion-of-the-short-sum-in-the-long-variable) on this interval at shift 1. For two different $a$ these estimates give covariance $O(L^{-10D})$, and on the diagonal the second moment is $O(L^6)$. Their proof only needs $a,|a-a'|<z$ for the large divisor comparison and the stated gap between $w$ and $z$. The bound for the weighted average squared is $O(L^{-10D}+L^6/M)$, uniformly in $u$. Apply Cauchy to include $v$, proving (3).

The estimate also holds with the difference multiplied by $L/\log(1+ah)$. Indeed expand
$$
      \left(1+\frac{\log(a/Y)+\log(hY/N)}{L}\right)^{-1}
$$
through degree $\lceil D\rceil+5$ and separate each monomial. Both logs are bounded, and the correction from replacing $ah$ by $1+ah$ is $O(1/N)$. The original difference is $O(L)$. We can thus replace a factor $L\mathbf1_{1+ah\ {\rm prime}}$ by $F_w(1+ah)L/\log(1+ah)$ in (3).

## 2. Simultaneous estimates in prescribed progressions of the cofactor

Set $s=r+1+t$, $C_0=2A+5$ and choose $s$ distinct primes in $[L^{C_0},2L^{C_0}]$ missing $N(N-1)$, possible by the prime number theorem. Put $Q$ equal to their product and $C_1=(C_0+1)s$, so $Q\le L^{C_1}$. Fix
$$
        D_0=(r+1)A+5,\qquad
        D>50+2C_1+D_0+(r+1)A+2r
$$
in Section 1. All the primes of $Q$ lie below $w$. Sample $m$ multipliers independently, uniformly from $\mathcal D$. With probability tending to one the following properties hold.

1. At every $\ell\mid Q$, the $2m$ roots
$$
             -1/a_i,\qquad (N-1)/a_i\qquad(1\le i\le m)
$$
are distinct and nonzero modulo $\ell$. Indeed roots belonging to the same multiplier are distinct by $\ell\nmid N$, and each collision across multipliers specifies one residue of the second. Its probability is $O((1+Y/\ell)/M)$, sufficient even after summing over $O(sm^2)$ pairs. This also ensures distinct multipliers.

2. For every $I,j$ with $j\notin I$ and every residue $c\bmod Q$, there is a number $K_{I,j}\gg_r 1$, independent of $c$, with
$$
 \frac{Q L^{r+1}}{|\mathcal H|}
        \sum_{\substack{h\in\mathcal H\\ h\equiv c\bmod Q}} T_{I,j,h}
   = K_{I,j}\,\mathbf1_{(q_j(c)\prod_{i\in I}p_i(c),Q)=1}
                       +O(L^{-D_0}).                                \tag{4}
$$

To prove the second assertion, start with the normalized product of $r+1$ prime indicators, each multiplied by $L$. In the expression on the left of (4) replace the $r$ factors on the $p$ side, one at a time, by $F_w(p_i)L/\log p_i$. Each step has **mean absolute error over the multipliers** at most $O_r(Q L^{r-D})$. To see this fix all the multipliers except the one being replaced. The phase of the total replacement error is then an arbitrary bounded function of that multiplier. The progression indicator times all remaining factors is a function only of $h$, bounded by $O_r(L^r)$. Apply (3) with its log correction. Independence of the sampled multipliers is used here before discarding any collisions. Markov's inequality and the union bound over at most $Qm^{r+1}$ choices show that all replacement errors are $O(L^{-D_0})$ with probability tending to one.

We evaluate the remaining expression for distinct multipliers. Write $b=a_j$, and define
$$
 U_{I,j}(y)=\frac{L}{\log q_j(y)}
                 \prod_{i\in I}\frac{L}{\log p_i(y)},\qquad
 \nu_\ell=\#\{u\bmod\ell:q_j(u)\prod_{i\in I}p_i(u)=0\bmod\ell\}.
$$
An admissible value of the constant in (4) is
$$
 K_{I,j}=\frac{\int_H^{3H/2}U_{I,j}(y)\,dy}{|\mathcal H|}
       \frac b{\phi(b)}
       \prod_{\ell\mid Q}(1-1/\ell)^{-r-1}
       \prod_{\substack{\ell\le w\\\ell\nmid Q}}
                   \frac{1-\nu_\ell/\ell}{(1-1/\ell)^{r+1}} .         \tag{5}
$$
For $\ell\le r+1$ there are at most two roots by the common residue modulo $W_0$, and only one at 2. For $\ell>r+1$ there are at most $r+1$ roots. These bounds give a uniform lower bound for the product by convergence of $\prod_{\ell>r+1}(1-O_r(\ell^{-2}))$ after omitting finitely many initial factors. The integral divided by $|\mathcal H|$ tends uniformly to 1.

Here are the progression details for (5). If the indicated test modulo $Q$ fails the sieved expression is zero. Otherwise sum with $\Lambda_*(q_j(h))$ on the prime side and weight $U_{I,j}(h)$. The variable $q_j$ runs in a reduced class modulo $bQ$ since $(b,N-1)=1$. For $\ell\le w$ outside $Q$, all slopes are units. Apart from the one class already excluded by primality of $q_j$, the additional forbidden classes of $h$ number $\nu_\ell-1$. In the prime progression the survival factor is therefore
$$
                   1-\frac{\nu_\ell-1}{\ell-1}.
$$
The class modulo $bQ$ contributes $Qb/\phi(bQ)$ after normalization and change of variable. Multiplication by the $r$ Euler normalizers gives exactly (5).

For the error, truncate exclusion of the forbidden classes at two adjacent orders near $C\log L$ with $C$ sufficiently large depending on the fixed parameters. The sum of the local excluded densities is $O_r(\log L)$, so the two product-model bounds differ by an arbitrarily small inverse log power. The prime progressions have moduli $bQd$, $d\le w^{C\log L+2}=N^{o(1)}$, all below the Bombieri–Vinogradov level. Each $d$ has at most $r^{C\log L+2}$ classes, a fixed power of $L$. With $b,Q$ fixed within a tuple, different $d$ give different moduli. The maximal prime Bombieri–Vinogradov estimate with sufficiently large log saving absorbs this multiplicity, the Euler normalizers and $NQ/|\mathcal H|$, a fixed log power since $Y$ is. The weight $U_{I,j}$ has uniformly bounded variation, so partial summation is allowed. This proves (4). Summing it over $c$, the surviving fraction is at least $\prod_{\ell\mid Q}(1-(r+1)/\ell)=1-o(1)$, giving the claimed count of ones.

## 3. Extracting individual rows

Fix a successful grid. Call the pairs with $j\notin I$ external and those with $j\in I$ internal. Select any list of at most $t$ nonzero internal rows. Suppose there is a linear relation between these and the external rows. For each external pair $(I,j)$ we now construct a linear functional of $h$ killing the selected internal rows and recovering this particular external coefficient up to a small error from the external coefficients alone.

The list of forms at $(I,j)$ consists of $r+1$ distinct labels in the alphabet $p_1,\ldots,p_m,q_1,\ldots,q_m$. Every other label list of equal size has at least one label outside this list. For each selected internal row, choose such an outside label and prescribe $h$ equal to its root at a dedicated prime of $Q$. Use the last $t$ primes for this purpose, setting any spare residues to zero. This kills each selected internal row exactly. No label of the target list has been killed.

At the first $r+1$ primes put one target label at each prime. For each subset of these primes prescribe the root of the assigned label there and the residue zero on the other primes. Take the alternating sum of the corresponding $2^{r+1}$ normalized progression functionals on the left of (4), using sign $(-1)^{|\text{subset}|}$. By distinctness and nonvanishing of the roots, the indicator on the right of (4) contributes its full unit to the alternating sum for the target. For another external row at least one target label is absent and the two choices at that prime cancel. The internal rows were killed independently of these choices.

The resulting square matrix acting on the external coefficients is
$$
            \operatorname{diag}(K_{I,j})+O_r(L^{-D_0})
$$
entrywise. It is strictly diagonally dominant since $n_0\le L^{(r+1)A}$. Thus every external coefficient vanishes. Take $\min(d,t)$ members of a basis chosen from the internal rows. Their independence gives the lower bound of (1), and the upper bound follows by subadditivity of dimension. In particular, a single nonzero internal row suffices for a strict increase. We do not assume different nonzero internal rows are independent.

## 4. A separation at every prime with the same higher-order tensor

Use the [rules and wires for the simultaneous adelic comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L122-L304). Write $\mathcal G$ for a geometric functional and $P_{\lambda,p}$ for any local realization at $p$. Represent $I$ by its increasing tuple, extending by zero on the remaining tuples. This gives $r+1$ visible legs of dimension $m$ and one leg indexed by $h$. Put
$$
      \Delta=\log(1+1/n_0),\quad
      \epsilon=\frac{\Delta}{10(r+1)\log m},\qquad
      \lambda=\epsilon .
$$
Place the $r+1$ visible legs at **distinct** points within distance $\epsilon$ of the origin, and the $h$ leg at $(1,0)$. For example one may use equally spaced points on a circle of radius $\epsilon/2$. For every sufficiently large $N$ on this grid, for either functional $\Pi=\mathcal G,P_{\lambda,p}$,
$$
 \begin{array}{ll}
 d=0     &\Longrightarrow\quad\Pi(T)\le\log n_0+\Delta/10,\\
 d>0     &\Longrightarrow\quad\Pi(T)\ge\log n_0+17\Delta/20 .
 \end{array}                                                         \tag{6}
$$
In particular at $r=1$ the midpoint $\log n_0+\Delta/2$ detects a true prime pair on the grid at **each** prime, and under any of the common laws. The same value of $\lambda$ works everywhere. This use of a shrinking scale and nearly grouped placements is important.

To prove it, move the visible legs to the origin by wires at total cost at most $\Delta/10$ in either direction. At the two resulting sites the geometric value is $\log R$ by row and column reduction. For a local value, integral Smith reduction of this zero-one matrix gives an upper bound $\log R$. For the lower bound restrict to a nonsingular $R\times R$ submatrix $B$. Smith reduction there and Jensen's inequality give
$$
    P_{\lambda,p}(B)\ \ge\ \log R-\frac{\lambda}{R}v_p(\det B)\log p
        \ \ge\ \log R-\tfrac{\lambda}{2}\log R .
$$
The second inequality uses $|\det B|\le R^{R/2}$ by Hadamard. The final cost is at most $\Delta/20$ since $R\le m^{r+1}$. Apply (1) to obtain (6).

This comparison uses a genuinely arithmetic input in (4) to get the exact rank of the off-diagonal family. The separation in (6) detects a rank jump. It does not force one. In particular if $d=0$, at the grouped placement the sum over primes of the losses is at most $\lambda\log(n_0)/2$ by the same determinant calculation with a single fixed minor. Already the nonempty independent rows require at least $n_0$ nonzero entries, so that expenditure fits inside $\lambda h_\infty(T)$. An independent strict lower bound for the value in (6) is missing.
