# A negative correlation forced by a Goldbach exception at a varying determinant

Let $N$ be an even integer, $L=\log N$, $I=[N/3,2N/3]$ and $S=\mathfrak S(N)$ as in [BothComposite](BothComposite.md). Put
$$
          Y=N^{1/4}\exp(-\sqrt L),\qquad
          B(v)=\sum_{\substack{e\mid v\\ e>Y}}\Lambda(e).
$$
Thus $0\le B(v)\le\log v$. For $u,v,s,t>Y$ put
$$
        a(u)=\mu(u){\bf1}_{(u,N)=1},\qquad
        b(v)=L^{-1}B(v){\bf1}_{(v,N)=1}.
$$

**Theorem 24 (unconditional).** Suppose $N$ is sufficiently large and has no representation as a sum of two primes. Then there are four dyadic intervals $J_i=(M_i,2M_i]$, each intersecting $(Y,N/Y]$, such that
$$
 \sum_{\substack{uv+st=N,\ uv,st\in I\\
           (u,v,s,t)\in\prod_i J_i,\ \min(u,v,s,t)>Y}}
            a(u)b(v)a(s)b(t)\le-\frac{SN}{10000 L^4}.                \tag{1}
$$
One can take $N/12\le M_1M_2,M_3M_4\le 2N/3$ and $Y/2<M_i\le N/Y$. In particular the four lengths are between $N^{1/4-o(1)}$ and $N^{3/4+o(1)}$. The coefficients are bounded by one in absolute value. This is a necessary negative correlation, not its exclusion. The same conclusion holds if there are no unit prime pairs in the central range.

The equation is the determinant of the matrix with rows $(u,s)$ and $(-t,v)$. The [December 17 preprint on determinant equations, p. 3](https://hexagonmath.org/pdf/2612.03390#page=3) states a Mellin inverse assertion with a separate manuscript for $xy-zw=1$ and bounded functions. Its proved higher-dimensional setting and its stated fixed determinant differ from the situation here. We use none of those assertions. A counterexample to a direct uniform extension using just small moduli is in §3.

## 1. Both Type I terms give the same main value

In this note use the central unit pairs $(n,r)$ with $n+r=N$, with no squarefree restriction. Write $\langle H,K\rangle=\sum H(n)K(r)$ on these pairs. On $n\in I$ Vaughan's identity is
$$
       \Lambda(n)=P(n)+Q(n),\quad
       P(n)=\sum_{d\mid n} c_d(n),\quad Q(n)=\sum_{uv=n,\ u>Y}\mu(u)B(v),
$$
$$
 c_d(n)={\bf1}_{d\le Y}\mu(d)\log(n/d)-
         \sum_{\substack{ij=d\\i,j\le Y}}\mu(i)\Lambda(j).
$$
Indeed $\Lambda=\mu*\log$ and $\log={\bf1}*\Lambda$ in Dirichlet convolution. Split $\mu$ at $Y$, and in the part with large Möbius index split $\Lambda$ at $Y$, using $\mu*{\bf1}$ equal to the convolution unit. The isolated $\Lambda_{\le Y}$ vanishes on $I$. We have $d\le Y^2$ on the support of $c_d$, with sup norm $O(L)$ and total variation $O(L)$ on $I$.

Uniformly in $x\in I$ and the removed modulus $D\le N^2$,
$$
 \sum_{(d,D)=1} c_d(x)/d =D/\phi(D)+O_A(L^{-A}),\qquad
 \sum_{(d,D)=1} c_d(x)/\phi(d)=\mathfrak S(D)+O_A(L^{-A})             \tag{2}
$$
where $D$ is even for the second formula. For the first term of $c_d$ these formulas follow from the correction convolution in [§6 of the square-root computation](EvenPairTail.md#6-the-fixed-cutoff-with-unit-and-squarefree-restrictions): up to $Y$ the constant term has arbitrary log saving and the coefficient of $-\log d$ gives exactly the displayed main terms. The argument works unchanged for any cutoff at least $N^{.1}$ and any removed integer $\le N^3$. In the convolution term with the $1/d$ denominator, sum first over $i$ and use the arbitrary-log bound for the constant term. With denominator $1/\phi(d)$ fix $j=p^k\le Y$ coprime to $D$. Then
$$
   \frac{\phi(j)}{\phi(ij)}=\frac1{\phi(i)}
              \left(1-\frac{{\bf1}_{p\mid i}}p\right).
$$
The unrestricted sum over $i$ again saves all log powers. For the correction with $p\mid i$ and $p\le N^{.1}$ write $i=p i'$ on the squarefree support, and apply the same bound through $Y/p$ with $Dp$ removed. For $p>N^{.1}$ the explicit $1/p$ already suffices. The remaining harmonic sums cost only fixed log powers.

Consequently for every fixed $A$,
$$
         \langle P,\Lambda\rangle=\frac{NS}{3}+O_A(NL^{-A}),
       \qquad \langle P,P\rangle=\frac{NS}{3}+O_A(NL^{-A}).            \tag{3}
$$
For the first estimate apply [maximal Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf) to the class $N\bmod d$, $(d,N)=1$, through $Y^2=\sqrt N\exp(-2\sqrt L)$. Partial summation costs $O(L)$, and (2) with $D=N$ evaluates the main integral. The possible powers of prime divisors of $N$ cost $N^{o(1)}$ with divisor multiplicities. For the second formula only $(d e,N)=(d,e)=1$ is possible. The density including units is $\phi(N)/(Nde)$. The truncation of the unit expansion in the [same square-root computation](EvenPairTail.md#6-the-fixed-cutoff-with-unit-and-squarefree-restrictions) applies here: truncate at $\exp(\sqrt L)$, with actual and harmonic tails beating every log power and total CRT rounding error $O(L^2 e^{\sqrt L} Y^4)$ by partial summation. Evaluate the inner $e$ sum with $D=Nd$ in the first formula of (2); together with $\phi(N)/(Nd)$ this gives $1/\phi(d)$. Apply the second formula to $d$.

Expanding $Q=\Lambda-P$ now gives
$$
             \langle Q,Q\rangle
                  =\langle\Lambda,\Lambda\rangle-NS/3+O_A(NL^{-A}).  \tag{4}
$$
If there is no unit central prime pair, the von Mangoldt correlation is $O(\sqrt N L^3)$ by counting proper prime powers. Since $S$ is bounded below, the left side is at most $-NS/4$ for large enough $N$. After division by $L^2$ the sum is exactly the four-variable correlation before dyadic division. Each of $u,s$ belongs to at most $2L$ possible dyadic intervals in the cover. Once either is fixed to its interval, its partner has at most five possible intervals since $uv,st\in I$. There are at most $100 L^2$ ordered boxes, so (1) follows with room in the constant.

## 2. A precise inverse statement that would suffice

The following is **not proved here**. It would suffice for the large-target conclusion to prove that whenever (1) holds at a sufficiently large $N$, the first interval contains a subinterval $J$ with
$$
     \left|\sum_{\substack{u\in J\\u>Y}}a(u)\chi(u)u^{it}\right|
                                 \ge M_1 L^{-C}                      \tag{5}
$$
for some fixed $C$, a Dirichlet character of modulus $\le N^C$, and $|t|\le N^C$. This implication is paired with a fixed zero-free half-plane for Dirichlet $L$-functions, as assumed in the [polylogarithmic multiplier work](../polylog_prime_multiplier/Proof.md). No half-plane by itself is asserted to yield the inverse implication. Even a successful asymptotic argument would need effective thresholds and coverage of the remaining finite range for the full conjecture.

For completeness, assume that all nontrivial zeros of primitive Dirichlet $L$-functions including zeta have real part $\le\Theta<1$, with $1/2\le\Theta$. Then (5) cannot hold for sufficiently large $N$. Multiply $\chi$ by the principal character mod $N$, producing a possibly imprimitive character $\psi$ of modulus at most $N^{C+1}$. For fixed $\sigma\in(\Theta,1)$, uniformly for $\Re s\ge\sigma$ and $|\Im s|\le N^{C+4}$,
$$
                        |1/L(s,\psi)|\le N^{o(1)}.                   \tag{6}
$$
To see this, remove the principal pole by multiplying by $(s-1)/(s+1)$ only in the principal case. The resulting function has a holomorphic logarithm on $\Re s>\Theta$; missing Euler factors have no zeros there. On fixed disks contained a fixed distance inside this region, the real part of the log is $O_C(\log N)$ from above by polynomial growth (partial summation using the period for nonprincipal characters, the elementary continuation of zeta for the principal one). At center $2+i\tau$ the branch can be chosen bounded on radius $1/2$ by the absolutely convergent Euler product. Apply Borel–Carathéodory on two concentric disks of radii strictly between $2-\sigma$ and $2-\Theta$, then Hadamard's three circles to the logarithm with inner radius $1/2$ and intermediate radius $2-\sigma$. This gives $O((\log N)^{1-c})$ for some fixed $c>0$ on the intermediate disk, proving (6). The pole-removing multiplier remains bounded when recovering the reciprocal.

Truncated Perron at $1+1/L$ with height $N^3$ for $1/L(s-it,\psi)$ and half-integer endpoints has error $O(N^{-1})$ for lengths $\le 2N$ by the bound of one on the coefficients. Move to $\Re s=\sigma$ using (6); the horizontal integrals are $O(N^{-2+o(1)})$. The vertical integral is $O(M_1^\sigma N^{o(1)})$ for the difference of the two relevant prefixes. Since $M_1\ge N^{1/4-o(1)}$, this contradicts (5).

## 3. Why testing only small moduli fails for general bounded inputs

**Proposition 25 (unconditional).** Fix $C>0$. For arbitrarily large even $N$ there are four real coefficients bounded by one on dyadic intervals as in (1) giving a correlation $\le-cN$ with an absolute $c>0$. Nevertheless **each** coefficient $f$ satisfies, for some $\Delta=\Delta(C)>0$,
$$
 \max_{\substack{q\le N^{.1},\ b\bmod q\\ \psi\bmod q,\ |t|\le N^C\\J\subset J_i}}
 \left|\sum_{\substack{x\in J\\x\equiv b\bmod q}}f(x)\psi(x)x^{it}\right|
                       \ll_C M_i N^{-\Delta}.                        \tag{7}
$$
The same holds without the residue condition, and without $\psi$ or both. This excludes a general small-modulus inverse result even on the central part with all four sizes comparable. The example does not have the specific Möbius and divisor coefficients in Theorem 24.

Take $N=2p$ with $p$ a large odd prime and $X=\sqrt N$. Choose odd coprime $u,s$ in $[X/4,X/3]$. There are $\gg X^2$ ordered choices by elementary inclusion-exclusion (the density of coprime odd pairs is $\tfrac14\prod_{\ell>2}(1-1/\ell^2)>0$). For each, choose $v$ odd with $uv\equiv N\bmod s$ and $N/3\le uv\le 2N/3$. The allowed interval has length $N/(3u)\ge X>2s$, so this is possible. Then $t'=(N-uv)/s$ is positive and odd. Both $v,t'$ lie in $[X,8X/3]$. All four integers are units mod $N$ once $p$ is large.

Use a character $\chi\bmod p$ on the first two entries and its conjugate on the last two. On every unit solution the product is exactly $\chi(-1)$ since $uv\equiv-st'\bmod p$. Include the unit conditions and the indicated size windows in the coefficients. Multiply one coefficient by $-\chi(-1)$ to obtain negative sign. The correlation is $\le-c_0 N$, and one of the bounded number of dyadic subboxes retains this order of magnitude. We next choose $\chi$ so all small-modulus probes are small.

For any fixed sequence $|d_j|\le1$ supported in $[X/4,3X]$, any integer $k\ge1$ and $T\ge1$,
$$
 \sum_{\chi\bmod p}\int_{-T}^T
   \left|\sum_j d_j\chi(j)j^{i\tau}\right|^{2k}d\tau
        \ll_k (pT+X^k\log(2X))X^{k+o(1)}.                             \tag{8}
$$
Raise the inner polynomial to the $k$-th power. Its coefficients are bounded by the $k$-fold divisor function on $j\le (3X)^k$, so their square sum is at most $X^{k+o(1)}$. Orthogonality retains only $m\equiv n\bmod p$. On a fixed row the integrated absolute kernel, after taking the absolute value of the integral, is at most
$$
           2T+O_k\left(\sum_{1\le l\le(3X)^k/p}\frac{X^k}{lp}\right)
$$
since $|\log(m/n)|\gg_k|m-n|/X^k$. The elementary inequality $2|a_m a_n|\le |a_m|^2+|a_n|^2$ proves (8).

Choose $k>2(C+1)$, $\delta=1/(20k+40)$ and $T=N^C+1$. For any fixed probe coefficients $d_j$, a maximum above $XN^{-\delta}$ on $|\tau|\le N^C$ persists at half that size on an interval of length $\gg N^{-\delta}/\log N$ by differentiation. By (8) at most $N^{(2k+1)\delta+o(1)}$ characters have such a maximum. Apply this to intervals on a grid of mesh at most $XN^{-2\delta}$ in $[X/4,3X]$, with coefficients restricted to odd integers, to a residue class and twisted by $\psi$ as in (7). Also include the versions without a restriction or without the twist. There are $O(N^{.3+4\delta})$ such probes since there are at most $q$ characters and $q$ classes per modulus. Exclude both the bad characters and their conjugates. Since $.3+(2k+5)\delta<1$, some character remains. Arbitrary endpoints change the sum by $O(XN^{-2\delta}+1)$, which is harmless.

Taking real and imaginary parts preserves the bounds, since both the character and its conjugate were tested. Expand the real part of the negative correlation into at most 16 terms and choose one giving a negative contribution of the required size, absorbing its sign into one factor. This proves (7) with real coefficients and $\Delta=\delta$. A test allowing the large modulus $p=N/2$ sees the character used in this construction, so the example does not rule out the inverse property proposed in §2.

## 4. All four lengths at least a constant times the cube root

**Theorem 26 (unconditional).** Set $U=N^{1/3}$, $D=N^{49/100}$. On the first coordinate of each ordered pair use one of these two rows, keeping its indicated partner on the second coordinate:
$$
\begin{array}{c|c|c}
 i & a_i(u) & b_i(v)\\ \hline
 1 & {\bf1}_{u>U}\mu(u) &
     L^{-1}\sum_{e\mid v,\ e>U}\Lambda(e)\\[2pt]
 2 & -L^{-1}{\bf1}_{u>D}\sum_{hj=u,\ h,j\le U}\mu(h)\Lambda(j) &
      1.
\end{array}                                                       \tag{9}
$$
On every slot include the indicator of coprimality with $N$ and the cutoff $N^{1/3}/3\le x\le N^{2/3}$. Each entry is bounded by one. Write $H_i=a_i*b_i$ for Dirichlet convolution. For every fixed $A$,
$$
   L^2\sum_{i,j=1}^2\langle H_i,H_j\rangle
              =\langle\Lambda,\Lambda\rangle-NS/3+O_A(NL^{-A}).       \tag{10}
$$
In particular, if $G(N)=0$ and $N$ is sufficiently large, some $i,j\in\{1,2\}$ and dyadic intervals $J_m=(M_m,2M_m]$ satisfy
$$
 \sum_{\substack{uv+st=N,\ uv,st\in I\\(u,v,s,t)\in\prod_m J_m}}
      a_i(u)b_i(v)a_j(s)b_j(t)
                         \le -\frac{SN}{10000L^4},\qquad
          \frac{N^{1/3}}6\le M_m\le N^{2/3}.                           \tag{11}
$$
This can use the same cutoffs on both sides of the equation. Crucially, even the second row has a Möbius factor with argument $>N^{47/300}$ since $hj>D$ and $j\le U$.

**Proof.** Use the identity of section 1 with $Y$ replaced by $U$, but keep in $P_0$ only the coefficients $c_d$ for $d\le D$. In central unit rows the remainder $\Lambda-P_0$ is exactly $L(H_1+H_2)$. In the second row $D<u\le U^2$ and $N/(3U^2)\le v\le 2N/(3D)$. In the first row both factors exceed $U$. The additional slot cutoffs therefore lose nothing.

Both evaluations in (2) hold for $P_0$. In the convolution sum, at fixed $j\le U$ the Möbius variable now has upper limit
$$
                     Z_j=\min(U,D/j)\ge N^{47/300}.
$$
In the prime-divisibility correction in the $1/\phi$ calculation split at $p=N^{1/25}$. For smaller primes $Z_j/p\ge N^{7/60}$, so every application of the harmonic Möbius estimate retains a fixed power cutoff. For larger primes the factor $1/p$ suffices. All errors again beat any fixed log power. In (3) the moduli now stop at $D$ and the CRT rounding cost is at most $N^{.98+o(1)}$. Expanding the square of the remainder as in (4) gives (10).

For a central exception the sum in (10) before multiplication by $L^2$ is $\le-NS/(4L^2)$. At most $4\cdot100L^2$ boxes including the two row choices suffice by the count after (4), proving (11).

**What an inverse theorem would need to detect.** In both rows of (9), a correlation of size at least $M L^{-C}$ of $a_i$ on any interval in $(M,2M]$ against $\chi(u)u^{it}$ would imply, on some interval $J'\subset (W,2W]$, that
$$
 \left|\sum_{h\in J'}{\bf1}_{(h,N)=1}\mu(h)\chi(h)h^{it}\right|
            \gg_C W L^{-C},\qquad W\ge N^{47/300}/2.                  \tag{12}
$$
For the second row fix $j$ and set $W=M/j$. All restrictions on $h$ are intervals apart from the unit condition, and $\sum_{j\le U}\Lambda(j)/j\ll L$. The triangle inequality gives (12), with the lower bound on $W$ from the nonempty support. The first row is immediate. Under the zero-free hypothesis in section 2 this is impossible for $|t|,\operatorname{mod}(\chi)\le N^C$ by the same Perron argument. The implication from **(11) to a single-slot correlation** remains unproved. Without that implication there is no exclusion of (11), even under the zero-free hypothesis.
