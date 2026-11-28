# A Seidel-eigenvalue constraint near the 42-dimensional relative bound

**Scope.** Let $S$ be the Seidel matrix of $n$ real equiangular lines with absolute inner product $1/7$ in $\mathbb R^{42}$. For $n=287,286,285$, respectively, the eigenvalue $41$ has multiplicity at least **31, 17, 3**. Moreover, at $n=287$ the lines can be extended by one line at the same angle in the same space if and only if $\lambda_{\max}(S)\le 41$; when this is possible, the added line is unique. In particular, failure to extend forces an eigenvalue strictly greater than $41$, and the number of nonzero shift defects (defined below) lies between 3 and 11. These are necessary conditions and an extension criterion, not an existence or nonexistence assertion for 285–288 lines. The exact maximum in dimension 42 is not determined here.

The finite portion below uses only exact integer and rational operations. Run the adjacent file with ordinary Python 3:

    python3 verify_factor_equiangular_forty_two_near_welch.py

## 1. The complementary spectral trace budget and determinant divisibility

For orientations of the lines, $G=S+7I$ is seven times their Gram matrix. It is positive semidefinite of rank at most 42. In fact the rank must equal 42 in the stated cases, since the relative bound in dimension at most 41 at this angle is at most $48\cdot41/(49-41)=246$. Put $M=48I-G=41I-S$. The eigenvalue 48 occurs on $\ker G$ with multiplicity $n-42$; it does not occur on the 42-dimensional image of $G$. Call the latter eigenvalues $\mu_i$ the defects. For $s=288-n$, using $\operatorname{tr}G=7n$ and $\operatorname{tr}G^2=49n+n(n-1)$ gives
\[
 \sum_{i=1}^{42}\mu_i=7s,\qquad
 \sum_{i=1}^{42}\mu_i^2=48s+s^2.
\]
Let $m$ count its nonzero defects and let $f$ be their monic polynomial. It has integer coefficients by dividing $\det(xI-M)$ by monic factors $x-48$ and $x$.

We need the following coefficient congruences: for coefficient number $j$ (the coefficient of $x^{m-j}$), $2^{j-1}$ divides it for all $j\ge1$, and $2^j$ divides it for even $j$ or even $n$. Here is the precise route to these congruences. For odd $n$, each $j$-row principal submatrix of $M$ is odd entrywise, so subtracting one row from the others gives the first claim. For the second, take its first diagonal element 41 as a unit pivot over $\mathbb Z_2$. Its Schur complement is even entrywise, and its diagonal is $41-1/41$, a multiple of 4 in $\mathbb Z_2$. Dividing the complement by 2 gives an alternating matrix modulo 2, which is singular when $j$ is even (the complement then has odd order). For even $n$ use the known full divisibility for $S+I=J-2A$ from Greaves–Yatsyna, Corollary 3.2, and $M=42I-(S+I)$: multiplying each shifted coefficient summand by the corresponding power of 42 preserves the full divisibility. To divide out $x-48$, if $b_j$ and $a_j$ are the quotient and dividend coefficients with leading coefficient numbered zero, then $b_j=\sum_{i=0}^j a_i48^{j-i}$. The non-leading corrections are divisible by $2^j$ even when $n$ is odd, since $48$ is divisible by 16 and $a_i$ is divisible by $2^{i-1}$ for $i\ge1$. The factor $x$ just discards a trailing coefficient. This is the principal-minor approach to the same parity phenomena as Greaves–Yatsyna's Lemma 3.8 for $S+I$.

The absolute nonzero constant term is thus at least $2^{m-1}$, or $2^m$ if $n$ or $m$ is even, while the arithmetic–geometric mean applied to the squared defects bounds it above by $((48s+s^2)/m)^{m/2}$. The exact comparison for all $1\le m\le42$ yields $m\le13,25,39$ for $n=287,286,285$. The last two give the stated multiplicity bounds. If $n=286$ and $m=25$, equality is necessary in that comparison, so the only possible nonzero defects in that endpoint case are sixteen $+2$ and nine $-2$. The remaining task is to rule out $m=12,13$ for $n=287$.

## 2. Peeling the two endpoint spectra

Set $\alpha=\mu/2$ and write $h(x)=2^{1-m}f(2x)$. It has integer coefficients and leading coefficient 2. Removing any roots $+1,-1$ preserves both properties, and preserves the quantity $\sum(y-1)$ and product $\prod y$, with $y=\alpha^2$ for the remaining roots. The roots are all real and nonzero. For any remaining degree $k$, if no root equals $\pm1$, the two nonzero integer evaluations of the resulting polynomial at $\pm1$ imply
\[
 \prod |y-1|\ge 1/4.
\]
Define $g(y)=y-1-\log y$. It is nonnegative and satisfies
\[
 g(y)\ge \frac{(y-1)^2}{2\max(1,y)} .
\]
Indeed integrate $(u-1)/u$ from 1 to $y$ when $y\ge1$, and $(1-u)/u$ from $y$ to 1 when $y\le1$.

**Degree 13.** The absolute product of the $\alpha$ is a positive half-integer less than 1 by the mean-square bound $49/52$, hence equals $1/2$. Therefore $\sum(y-1)=-3/4$ and $\sum g(y)=\log4-3/4<13/20$. Since $g(3)>9/10$ and $g$ increases on $[1,\infty)$, all $y<3$. The sum of the squared deviations is less than $39/10$. For any $k\ge7$ remaining roots, the product of the absolute deviations is at most $(39/(10k))^{k/2}<1/4$ (compare at $k=7$, then bound the base and exponent separately). Thus after stripping *all* $\pm1$ roots there is a residual of degree $1\le k\le6$; it is nonempty because the product of absolute roots is $1/2$.

To make the small residual check reproducible and exhaustive, use the original variable $\mu$ and let its monic residual be $x^k+c_1x^{k-1}+\cdots+c_k$. Its first and second sums are $T=-c_1$ and $Q=4k-3$, with
\[
 |T|\le\sqrt{kQ},\qquad |7-T|\le 2(13-k),\qquad
 7-T\equiv 2(13-k)\pmod4 .
\]
For $k\ge2$ the coefficient $c_2$ is $(T^2-Q)/2$. All $c_j$ are divisible by $2^{j-1}$ because the residual in the scaled variable has integral coefficients and leading coefficient 2. Also $|c_k|=2^{k-1}$. Each other coefficient satisfies
\[
 |c_j|\le {k\choose j}(Q/k)^{j/2},
\]
by taking absolute values in the elementary symmetric sum, then using Maclaurin and Cauchy–Schwarz. In the reduction modulo 2 of the original $h$, only even powers can remain: even $j$ give zero coefficients and $13-j$ is even for odd $j$. Accordingly the check multiplies the scaled residual by $(x+1)^{13-k}$ over $\mathbb F_2$ and imposes precisely that parity test. It also tests the absence of roots $\pm2$ in the unscaled residual.

Finally the exact real-rootedness test uses the Hankel matrix $H_{ij}=\sum_{\gamma}\gamma^{i+j}$, $0\le i,j<k$, formed by Newton's identities, counting roots with multiplicity. Real roots imply $H\succeq0$. Conversely a nonreal conjugate pair gives a real-coefficient interpolating polynomial of degree less than $k$, taking values $i,-i$ on the pair and zero on the other distinct roots. Its quadratic form in $H$ is strictly negative. The script tests semidefiniteness by positive-pivot Schur complements, representing each complement after multiplication by its positive pivot; a zero pivot requires the rest of that row to vanish. These finite bounds give exactly one survivor, $x+1$. In particular the only degree-13 spectrum to exclude is
\[
 (-1)^1,\quad 2^8,\quad (-2)^4
\]
in multiset notation.

**Degree 12.** This time the product of the absolute $\alpha$ is a positive integer, because the constant coefficient has the stronger even-index divisibility. Its bound $(49/48)^6<2$ makes it 1. Now $\sum g(y)=1/4$ and $g(2)>1/4$, so $y<2$, and the sum of squared deviations is at most 1. For $k\ge3$, the corresponding product bound is $k^{-k/2}<1/4$. Thus stripping all $\pm1$ leaves at most two roots. There cannot be zero or one residual root, because the product is 1 and the sum of the deviations is $1/4$. The two unscaled residual roots have square sum 9 and product $\pm4$. Their sum is an integer: the product $+4$ would give sum squared 17, whereas product $-4$ yields sum $\pm1$. The full trace is 7 and ten stripped roots contribute a multiple of 4, so this sum is $-1$. Thus the only degree-12 spectrum to exclude consists of the two roots of $x^2+x-4$, seven $+2$, and three $-2$.

## 3. Obstructions by simple spectral projectors

Define the integral polynomial $Z(x)=(x-48)x(x-2)(x+2)$. As $n=287$ is odd, reducing $M$ modulo 2 yields the all-ones matrix $J$, which is idempotent of rank one.

For the degree-13 case, let $v$ be a primitive integer eigenvector at the simple eigenvalue $-1$. Its reduction modulo 2 is nonzero and $(J+I)v=0$ modulo 2, so every coordinate is odd. With $b=v^Tv\ge287$, the spectral theorem gives $Z(M)=-147 vv^T/b$. All its entries are integers, and the products $v_i v_j$ have greatest common divisor 1; hence $b$ divides $147$, a contradiction.

For the degree-12 case, let $\mu,\mu'$ be the conjugate roots of $x^2+x-4$ in $K=\mathbb Q(\sqrt{17})$, and write $\mathcal O_K$ for the ring of integers. The polynomial has discriminant 17, so $\mathcal O_K=\mathbb Z[\mu]$; its distinct roots 0 and 1 modulo 2 give two primes of norm 2 over 2. Fix a nonzero eigenvector $v\in\mathcal O_K^{287}$ at $\mu$ (clear denominators from a vector over $K$). Let $I=(v_1,\ldots,v_{287})$ be its coordinate ideal, and $b=\sum_i v_i^2$.

At the prime where $\mu$ reduces to 1, divide $v$ by the largest common local uniformizer power and reduce. The resulting nonzero vector lies in $\ker(J+I_{287})$, so every coordinate is nonzero modulo that prime, in particular every original coordinate is nonzero. Cauchy–Schwarz on the two real embeddings, and $(v_i)\subseteq I$, give the lower bound
\[
 N_{K/\mathbb Q}(b)
 \ \ge\ \bigg(\sum_i |N_{K/\mathbb Q}(v_i)|\bigg)^2
 \ \ge\ 287^2\,N(I)^2 .
\]
Here $N(I)$ is the positive absolute ideal norm.

Let $\mathfrak p$ denote the *other* prime, where $\mu$ is even and $\mu'$ is odd. All entries of $(M-\mu'I)Z(M)$ are divisible by $\mathfrak p^4$. To see this, work over the completed local ring at $\mathfrak p$, which is $\mathbb Z_2$ since 2 splits. Factor the full characteristic polynomial as $(x-\mu')H(x)$. Modulo 2, $H(x)=x^{286}$ because all other eigenvalues are even at this prime. The matrix $P=H(M)/H(\mu')$ is an integral projection onto the $\mu'$ eigenspace (the denominator is a unit), by the simple root and diagonalizability of $M$. It reduces to $J^{286}=J$. On the complementary invariant integral summand, $M$ is zero modulo 2: for its vectors $w$ we have $Pw=0$, hence $Jw=0$ modulo 2. Divisibility by 2 as a vector there is divisibility by 2 in the summand, since it is a direct summand. Each of the four factors of $Z(M)$ therefore contributes a factor 2 on this summand. The factor $M-\mu'I$ kills the other summand. This proves the entrywise divisibility.

By the spectral theorem the same matrix is $a vv^T/b$, with $a=(\mu-\mu')Z(\mu)\ne0$. Thus $(a)I^2\subseteq (b)\mathfrak p^4$. Taking ideal norms and using $Z(\mu)=-(\mu-48)\mu^2$ gives
\[
 N_{K/\mathbb Q}(b)\le
 \frac{|N_{K/\mathbb Q}(a)|}{16}N(I)^2
 =17(48^2+48-4)N(I)^2
 =39916\,N(I)^2 .
\]
This contradicts the lower bound. With the two endpoints excluded, at most 11 defects are nonzero and the multiplicity of 41 is at least 31.

## 4. Extension criterion for 287 lines

At 288 lines, equality in the relative bound at this angle forces $S'^2=34S'+287I$ (its eigenvalues are $41$ and $-7$). Thus deleting a line gives a principal submatrix with largest eigenvalue at most 41.

Conversely let $n=287$ and $\lambda_{\max}(S)\le41$. Then all defects are nonnegative and the equality $(\sum_i\mu_i)^2=\sum_i\mu_i^2=49$ implies that just one is nonzero, namely 7. The matrix
\[
 (S+7I)(41I-S)=34S+287I-S^2
\]
is then positive semidefinite of rank one and has diagonal 1, using $(S^2)_{ii}=286$. Write it as $zz^T$, where $z_i=\pm1$ and $Sz=34z$. Direct block multiplication shows that appending $z$ as a new column, with transpose as the new row and a zero corner, gives $S'$ satisfying $S'^2=34S'+287I$. The matrix $I+S'/7$ is a normalized positive semidefinite Gram matrix, and its rank is 42 from the eigenvalues and trace, as required. Any extension must append a vector with the same outer product, hence its sign alone can vary. With no extension some defect is negative; two nonzero defects would have product zero by the two trace identities, so there are at least three.

## Context and references

- P. W. H. Lemmens and J. J. Seidel, [Equiangular lines](https://doi.org/10.1016/0021-8693%2873%2990123-3), 1973: classical relative bound and the equality geometry.
- G. R. W. Greaves and P. Yatsyna, [On equiangular lines in 17 dimensions and the characteristic polynomial of a Seidel matrix](https://arxiv.org/abs/1806.08323), 2019: coefficient divisibility and the characteristic-polynomial program. The use of a small shifted squared trace here, followed by the rank-one projector obstructions, is distinct from just applying the modulus bound.
- W.-H. Yu, [New bounds for equiangular lines](https://arxiv.org/abs/1311.3219), 2015; and Y. Cao, J. H. Koolen, J.-Y. Lin and W.-H. Yu, [The Lemmens–Seidel conjecture and forbidden subgraphs](https://doi.org/10.1016/j.jcta.2021.105538), 2022: the dimension-42 interval 276–288 and the separately resolved angle $1/5$ bounds.
- V. Djaljapayan, Z.-Q. Liao and W.-H. Yu, [Real equiangular lines in dimensions 18–20 and sharp fixed-angle bounds](https://arxiv.org/abs/2611.34855), 2026: exact global numbers in dimensions 18–20 and some fixed-angle values at $1/7$, not the near-288 dimension-42 case treated here.
