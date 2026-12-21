# A signed fourth-order bound at finite targets

Use the central symmetric nonzero weight $W=w^2$ of [Theorem 37](MovingRealShifts.md), supported in $[1/3,2/3]$, and its definitions of $g_N,F_N,A_N,D_N,M_w$. In particular $L=\log N$, and $g_N$ is the normalized count of prime pairs with logarithmic weights. The discrepancy uses the full Euler product. Let $U(z)=V_N(x^z)$ be the entire function in [Theorem 56](MissingEndpoint.md), so $U(j)=D_N(j)+O_A(L^{-A})$ at **every** positive integer. We use ordinary Taylor coefficients $u_i=[z^i]U(z)$.

Define the positive real number
$$
 \lambda_N=\log4+2\gamma_E+2\log 2-
      2\sum_{p>2}\frac{\log p}{(p-1)(p-2)}
               +2\sum_{\substack{p>2\\p\mid N}}\frac{\log p}{p-2}.
$$
The first four terms together exceed $2.206$. Define $R_k$ by
$$
 R_k=\frac1{M_w}\sum_{\substack{n+r=N,\ (n,N)=1\\\omega(nr)=k}}
                  W(n/N)\prod_{p\mid nr}\frac{\log p}{L}.
$$
In particular $R_4$ uses only rows with four distinct prime divisors in total, allowing higher powers. There is no prime-pair term in $R_4$.

**Theorem 65.** Uniformly for large even $N$, with $\Delta=\log 2/L$,
$$
 (1+\Delta)u_1-u_2+R_4+\frac{\lambda_N}{L}
   \le \left(\frac5{12}+O_w(1/L)\right)g_N+
                         O_w((\log L)^2/L^2).                       \tag{1}
$$
For example if $g_N=0$ the reflected discrepancy cannot have both its first and second derivatives $o(1/L)$. The scale here vanishes in the limiting classification of [Theorem 30](ShiftRigidity.md).

**Corollary 66.** For any integer $1\le M\le L^2$ there are real coefficients $c_j$ depending only on $L,M$ with
$$
 M\le j\le D\ll M^2(\log L)^3\log(2M\log L),\qquad
                      \sum_{j=M}^D |c_j|\le 9/M,
$$
and a known number $0<b_0\le 4/M$, such that
$$
 \sum_{j=M}^D c_j(D_N(j)+1)+ R_4+\frac{\lambda_N}{L}
  \le \left(\frac5{12}+b_0+O_w(1/L)\right)g_N
                                  +O_w((\log L)^2/L^2).               \tag{2}
$$
The substantial coefficients occur at $j=Mi^2$ with alternating signs, positive at $i=1$. Formula (9) below specifies them. For $g_N=0$ this forces
$$
               \max_{M\le j\le D}|D_N(j)+1|>.245\,M/L .             \tag{3}
$$
In particular a deviation from the **signed** limiting endpoint can be detected at $j=O((\log\log N)^3\log\log\log N)$ by setting $M=1$. For a sufficient condition, it would be enough to show that the sum on the left of (2), without $R_4+\lambda_N/L$, is at least $-2.2/L$. This has not been shown.

## 1. Geometry at orders three and four

For every unit pair put $t_p=\log p/L$ and $d=1-\frac12\sum_{p\mid nr}t_p$. The identity
$$
 e^z Z_z(n)Z_z(r)=e^{dz}\prod_{p\mid nr}2\sinh(t_pz/2),
 \qquad d\ge\frac{\log4}{2L}=\Delta                               \tag{4}
$$
uses $\operatorname{rad}(nr)\le nr\le N^2/4$ and $(n,r)=1$. In particular all coefficients are nonnegative. Write $f_i=[z^{i+2}]F_N(z)$ and $h_2=[z^4]e^zF_N(z)$. A row with precisely two prime divisors consists of two prime powers since both coordinates exceed 1 and are coprime. If either is a proper power their total weighted contribution to every fixed Taylor coefficient is $O_A(L^{-A})$ by counting proper powers up to $N$. Thus
$$
 f_0=g_N+O_A(L^{-A}),\qquad f_1=R_3-(1+O(1/L))g_N+O_A(L^{-A}).       \tag{5}
$$
For an actual prime pair each $t_p=1+O(1/L)$. Its contribution to $h_2$, relative to its contribution to $g_N$, is $d^2/2+(t_p^2+t_q^2)/24\ge 1/12-O(1/L)$. This formula uses the two prime factors of the pair. The diagonal does not occur under the unit condition. At ranks three and four the multipliers are $d$ and 1. Therefore
$$
       h_2\ge R_4+\Delta R_3+(1/12-O(1/L))g_N.                      \tag{6}
$$
In particular no error estimates for nonsquarefree rows of ranks three or four are required.

## 2. Local factors at zero

Put $a_N=\lambda_N-\log4$. Then $a_N\ll\log L$ and
$$
              A_N(z)/z^2=1-a_N z/L+O((\log L)^2/L^2) z^2+O_N(z^3)  \tag{7}
$$
as a Taylor expansion at 0. Indeed put $s=z/L$ and factor out $(s\zeta(1+s))^{-2}$. The remaining factors apart from the normalizing constant are
$(1-p^{-1-s})^{-2}$ at primes dividing $N$, and $(1-2p^{-1-s})(1-p^{-1-s})^{-2}$ at other primes. Their product at zero cancels the constant. The logarithmic derivative in $s$ of the latter factor is $2\log p/((p-1)(p-2))$ at zero. Switching any odd prime to the former changes this derivative by $-2\log p/(p-2)$. At 2 the derivative is $-2\log2$. The first two logarithmic derivatives are $O((\log L)^i)$, $i=1,2$, by summing the absolutely convergent generic terms and splitting $\sum_{p\mid N}(\log p)^i/p$ at $L^2$ with the Chebyshev estimate below that point. For the numerical constant let $P=10^4$. Sum directly up to $P$, add at most $P(\log P+1)/(P-2)^2$ for the tail by comparison with the integral over integers, and use $\gamma_E>\sum_{i=1}^P1/i-\log(P+1)$. These give $2\gamma_E+4\log2-2\sum_{p>2}\log p/((p-1)(p-2))>2.20629$.

Through order two the coefficients of $F_N(z)/z^2$ equal those of $A_N(z)/z^2+e^{-2z}U(z)$ up to $O_A(L^{-A})$. This follows from the defining double integral in Theorem 37. Its two subtracted affine moments and the omitted Euler tail on polynomials through degree four are negligible by (6) there and partial summation. Consequently $u_0=g_N-1+O_A(L^{-A})$ and
$$
 \begin{split}
 f_1&=2-2g_N+u_1-a_N/L+O_A(L^{-A}),\\
 h_2&=g_N/2-a_N/L+u_2-u_1+O_w((\log L)^2/L^2).
 \end{split}                                                       \tag{8}
$$
Insert (5) and (8) into (6). The constant $2\Delta$ and the linear Euler loss $a_N/L$ add. This proves (1).

## 3. A finite signed test

We give the construction, since an error $o(1)$ from ordinary limiting interpolation would lose the term in (1). Set $r=\lceil1000\log L\rceil$, $B=Mr^2$, $a_i=Mi^2$ for $0\le i\le r$, and $s_1=\sum_{i>0}1/a_i$, $s_2=\sum_{1\le i<k\le r}1/(a_i a_k)$. Let
$$
 \begin{split}
 b_0&=(1+\Delta)s_1+s_2,\\
 c_{a_i}&=\frac{(-1)^{i-1}}{a_i}\,
       \frac{2(r!)^2}{(r-i)!(r+i)!}
                  \left(1+\Delta+s_1-\frac1{a_i}\right)
                             \qquad(1\le i\le r).                    \tag{9}
 \end{split}
$$
Take $c_j=0$ at all other positive $j\le B$. Indeed let $P_z(x)=\sum_i b_i(z)x^{a_i}$ with $b_i(z)$ the Lagrange interpolation basis on the nodes $a_i$. The operation $\mathcal D=(1+\Delta)[z^1]-[z^2]$ on $P_z$ gives constant coefficient $-b_0$ and (9). The square-node product is obtained by factoring $i^2-k^2=(i-k)(i+k)$. Since $s_1<1.645/M$ and $s_2\le s_1^2/2$, $b_0<4/M$ and the positive-degree coefficient norm is below $8.8/M$ for large $L$. Also $\sum_{i>0}c_{a_i}=b_0$ by interpolation of constants.

We now prescribe the small high coefficients. For complex $|z|\le1$ the sum of absolute values of $b_i(z)$ is bounded by an absolute constant. Indeed $|b_0(z)|\le e^{s_1}$ and $|b_i(z)|\le2e^{s_1}/a_i$ for $i>0$. For $h=r/(1000B)$,
$$
 \|P_z-x^z\|_{\infty,[1,1+h]}\ll e^{-4r}
$$
by the exponential series through degree $r$, as in [Theorem 56, `1](MissingEndpoint.md). Take $Y_z=8^z\sum_{l\le1000r}\binom zl (x/8-1)^l$ with the sum starting at 0. Its coefficient norm is below $e^{200r}$, and its error on a fixed complex neighborhood of $[1,8]$ is $O(e^{-20r})$. For large $L$ its degree is at most $B$. Use the polynomials $W_{a,T}$ of [Theorem 37, (10)–(11)](MovingRealShifts.md#21-separating-a-real-interval-from-the-unit-circle), retaining only powers strictly above $B$. For $d_i=2^ih\le7$, $i\ge0$, let
$$
 T_i=10^5(r+Bd_i\log(2B)),\qquad
 Q_z=Y_z+(P_z-Y_z)\prod_i(1-W_{d_i,T_i}).
$$
Assign $c_j=[x^j]\mathcal D Q_z$ for $j>B$. The degree is at most
$$
 D=B+O\left(rh^{-2}+Bh^{-1}\log(2B)\right)
      \ll M^2(\log L)^3\log(2M\log L).
$$
The norm of $Q_z-P_z$ in coefficients is $\ll e^{-100r}$ by (11) there and submultiplicativity. On $1\le x\le1+h$ the product is bounded since each retained factor subtracted from 1 is $O((2D+1)e^{-T_i+Bh})$. For $h\le s=x-1\le7$ choose $d_i\le s<2d_i$. The corresponding factor $1-W$ is $O(e^{-T_i/2})$ and every other factor is at most $2e^{Bs}$. There are at most $20\log(2B)$ factors for large $L$, so this absorbs their product and the bound $O(e^{200r+Bs})$ for $P_z-Y_z$. It follows that $\|Q_z-Y_z\|_\infty\ll e^{-4r}$ on $[1,8]$. Markov's inequality through order four costs $O(D^8)$, absorbed by $e^r$ since $M\le L^2$. Cauchy in $z$ now gives a $C^4$ approximation of $\mathcal D x^z$ by $\mathcal D Q_z$ with error $O(e^{-3r})$, leaving the norm of the high coefficients below $O(e^{-100r})$.

Apply $V_N$ and then (7) of Theorem 37. Using $\sum_{i>0}c_{a_i}=b_0$ and $u_0=g_N-1+O_A(L^{-A})$ yields
$$
 (1+\Delta)u_1-u_2=
    -b_0 g_N+\sum_{j=M}^D c_j(D_N(j)+1)+O(L^{-3}).
$$
This proves (2). For (3) use $9(.245)=2.205<2.206$ and $R_4\ge0$. The tiny high coefficients cannot be dropped without a bound on the corresponding arithmetic errors.
