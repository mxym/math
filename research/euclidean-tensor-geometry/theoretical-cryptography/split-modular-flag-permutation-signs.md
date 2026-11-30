# Permutation signs on split flags over the integers modulo N

Let $\mathbf r=(r_1,\dots,r_s)$ be a composition of $d$ into positive parts, with $s\ge2$. Over $R=\mathbb Z/N\mathbb Z$, a split flag of type $\mathbf r$ is a chain of submodules that admits an adapted $R$-basis, with successive ranks $r_i$. Write $\epsilon_{N,\mathbf r}(A)$ for the sign of the permutation induced by $A\in\mathrm{GL}_d(R)$ on the split flags of this type (no order on the flag set is needed to define the sign). Set
$$
E(\mathbf r)=(d-1)\sum_{i<j}
 \binom{d-2}{r_1,\dots,r_i-1,\dots,r_j-1,\dots,r_s},
\qquad
\delta=\sum_{i<j}r_i r_j.
$$

**Theorem.** At an odd prime power $p^b$ the sign is $(\det A/p)^{E(\mathbf r)}$, where the symbol is Legendre modulo $p$, regardless of $b$. At a power of $2$ it is $+1$ for all $d\ge3$. For $d=2$ (the projective line), the local sign at $2^b$ is:
- $b=1$: the sign of $\bar A$ on the three points of $\mathbf P^1(\mathbb F_2)$;
- $b=2$: this same sign times $(-1)^{(\det A-1)/2}$, whose exponent is read modulo $2$;
- $b\ge3$: $+1$.

Globally, write $N=2^a M$ with $M$ odd. For $M>1$ the global sign is $+1$, except that when $a\le1$ and $M=p^b$ is a single odd prime power the sign is $(\det A/p)^{E(\mathbf r)}$. For $M=1$ use the pure dyadic cases. The flag with one block, if included, has sign $+1$.

## 1. Odd residue characteristic at the field level

Over a finite local ring, Gaussian elimination expresses an invertible matrix in elementary transvections and one-coordinate diagonal scalings. Row interchanges may themselves be written as transvections and scalings. All one-coordinate scalings are conjugate to a matrix $D(a)=\operatorname{diag}(a,1,\dots,1)$. At odd prime powers transvections have odd order and hence even sign.

Let $B_{\mathbf r}(q)$ be the Gaussian multinomial polynomial, counting flags of this type over a field with $q$ elements. It is a palindromic polynomial of degree $\delta$ and $B_{\mathbf r}(1)=\binom d{\mathbf r}$. These facts follow from the product of Gaussian binomials; equivalently it enumerates words of content $\mathbf r$ by inversions, paired with their reversals. A part that becomes zero is simply omitted.

Take $a$ to generate $\mathbb F_p^\times$, with $p$ odd, and decompose the ambient space as the distinguished line $L$ in coordinate one plus the fixed hyperplane $H$. The flags fixed by any nonidentity power of $D(a)$ are the same: each subspace splits over $L\oplus H$. Indeed the eigenspace projections are linear combinations of that power and the identity. If $L$ enters the flag at part $i$, the choices are flags of type $\mathbf r-\mathbf e_i$ on $H$. Every nonfixed orbit has even length $p-1$, and contributes one minus sign. Their number is
$$
 \frac{B_{\mathbf r}(p)-\sum_i B_{\mathbf r-\mathbf e_i}(p)}{p-1}.
$$
The quotient of polynomials is integral because the numerator vanishes at $q=1$. Its value at any odd $p$ has the same parity as its value at $1$. By palindromicity and
$\deg B_{\mathbf r-\mathbf e_i}=\delta-(d-r_i)$, that value is
$$
\frac12\sum_i(d-r_i)\binom{d-1}{\mathbf r-\mathbf e_i}
 = \binom d{\mathbf r}\frac{\delta}{d}
 = E(\mathbf r).
$$
The last equality follows by writing out the factorials separately for each $r_i r_j$. A generator of $\mathbb F_p^\times$ is a nonsquare, so the one-dimensional character on all $a$ is the claimed Legendre power.

## 2. Lifting through odd prime powers

For a flag $F$ modulo $p^j$, write $\bar F$ for its reduction modulo $p$. Its lifts to $p^{j+1}$ form an affine space under
$$
V_{\bar F}=\mathfrak{gl}_d(\mathbb F_p)/\mathfrak p_{\bar F},
\quad
\mathfrak p_{\bar F}=\{B:B\bar F_i\subseteq\bar F_i\ \text{for every }i\},
$$
of dimension $\delta$. To see this, choose an adapted basis on $F$ and lift it inside each lifted flag. A change between two such bases is $I+p^j B$. Such matrices multiply by adding $B\bmod p$, and the stabilizer of a lift consists exactly of the elements with $B\in\mathfrak p_{\bar F}$. The latter criterion uses that each quotient by a flag member is free: $p^j$ annihilates a class modulo $p^{j+1}$ exactly when that class reduces to zero modulo $p$.

The linear part of the affine map on each fiber induced by $A$ is conjugation by $\bar A$ from $V_{\bar F}$ to $V_{\bar A\bar F}$. Fix vector-space bases of these spaces once at the field level. For a permutation of equally sized fibers, the sign is the sign of the base permutation to the power of the fiber size, multiplied by the signs of the fiber coordinate bijections. At odd $p$ the fiber size $p^\delta$ is odd, translations have positive sign, and the sign of an $\mathbb F_p$-linear bijection in fixed coordinates equals the Legendre symbol of its determinant. This last fact is the Frobenius–Zolotarev argument: transvections have odd order, and a one-coordinate scaling gives Zolotarev's sign repeated an odd number of times.

Apply this to $A=D(a)$. Each field flag occurs as a reduction of $p^{(j-1)\delta}$ base flags at level $j$, an odd number. Thus the extra product of signs can be computed at the field level. On a nonfixed orbit the product of the linear parts is identity, since the orbit has the full order of $\bar a$ and $D(\bar a)$ to that power is identity. On a fixed flag where $L$ enters at part $i$, the tangent space is the sum of maps from earlier to later blocks. The eigenline $L$ contributes one multiplier $a$ for each earlier-block coordinate and $a^{-1}$ for each later-block coordinate. The determinant has exponent
$$
e_i=\sum_{j<i}r_j-\sum_{j>i}r_j .
$$
If $\bar a=1$, all linear parts are identity and there is nothing to check. Otherwise modulo $2$ the total fixed-flag exponent is $\sum_i e_i B_{\mathbf r-\mathbf e_i}(1)=0$: replace $B_{\mathbf r-\mathbf e_i}(1)$ by $(r_i/d)\binom d{\mathbf r}$, after which each pair cancels. The sign is therefore unchanged at every lifting step.

## 3. Dyadic signs

For $d\ge3$, any elementary transvection is a commutator of two elementary transvections, using a third coordinate, so gives even sign on every finite action. For a diagonal scaling, $\bar D(a)$ is identity modulo $2$. At the field level the action is trivial. At every subsequent level, the lift fibers have size $2^\delta$ and the fiber coordinate bijections are translations. Since $\delta\ge2$, every such translation is even; also the base sign is raised to the even power $2^\delta$. This proves triviality in these dimensions.

For $d=2$ the flag is a line, with charts $[x:1]$, $x\in R$, and $[1:y]$, $y\in2R$ over $R=\mathbb Z/2^b$. The diagonal $D(a)$ acts by multiplication by $a$ on the first chart and by $a^{-1}$ on the second chart, the latter identified with $\mathbb Z/2^{b-1}$. Multiplication by odd $a$ on $\mathbb Z/2^k$ has sign $+1$ at $k\le1$ and $(-1)^{(a-1)/2}$ at $k\ge2$. At $k=2$ this is direct. For $k\ge3$ the odd elements contribute even sign: their number is $2^{k-1}$, and the common cycle length is at most $2^{k-2}$ by $a^{2^{k-2}}\equiv1\bmod 2^k$. Even elements repeat the action one level lower. The two chart signs for $D(a)$ thus cancel at $b\ge3$.

The translation $T=[\begin{smallmatrix}1&1\\0&1\end{smallmatrix}]$ acts on $[x:1]$ by a single even-length cycle, giving a minus sign. On the second chart its $k$-th power sends $y$ to $y/(1+ky)$, so the period for $\nu_2(y)=f\ge1$ is $2^{\max(b-2f,0)}$. If $b>2f$, that layer contributes $2^{f-1}$ even-length cycles, and otherwise it contributes none. Over all layers only $f=1$ can change the sign, and it does so exactly for $b\ge3$. Thus $T$ gives a minus sign for $b=1,2$ and is even thereafter. Every transvection in dimension two is conjugate to a power of $T$ over this ring. Together with the diagonal signs, the claimed formulas follow by multiplicativity on generators.

## 4. CRT and the binary-input observation

Split flags over $\mathbb Z/N\mathbb Z$ are exactly products of split flags of the same type over the prime-power factors, by CRT applied to an adapted basis and conversely to the local bases. If a set factors as $\prod_i X_i$ with component permutations $g_i$, the sign of the product permutation is $\prod_i\operatorname{sgn}(g_i)^{\prod_{j\ne i}|X_j|}$.

For an odd prime power the flag count has parity $\binom d{\mathbf r}\bmod2$, by the field count and its odd lift sizes. If $E(\mathbf r)$ is odd then this multinomial is even. Indeed $d$ must be even; if $\binom d{\mathbf r}$ were odd, the binary summation of the $r_i$ would have no carries. This follows by expanding $(x_1+\cdots+x_s)^d$ in characteristic two. Then all $r_i$ would be even, and every multinomial in the sum defining $E$ would have its own carry from the two odd reduced parts, a contradiction. Thus two odd primary factors suppress all potentially nontrivial odd signs. At $2$ the field count $B_{\mathbf r}(2)$ is odd, since its constant coefficient is $1$; at $2^b$ for $b\ge2$ the lift size is even. Finally, the nontrivial pure-dyadic characters occur only for $d=2$, when any odd primary flag count is even. These facts give the stated global formula.

Given the binary $N$, the displayed matrix entries and the composition, the sign takes polynomial bit time. The only odd prime identification required is determining whether the odd part of $N$ is a prime power; integer root tests with exponents at most its bit length and deterministic primality testing suffice. Compute the indicated determinant and Legendre symbol, or use the constant-size dyadic formulas. The integer $E$, or just its parity, is obtained from ordinary multinomials of size $O(d\log d)$ bits. No enumeration of flags or general factorization of $N$ is needed. In particular, on odd moduli with two distinct prime factors the observable is always $+1$, irrespective of the supplied invertible matrix.

## Context and checks

The affine linear sign used here is the classical Frobenius–Zolotarev principle; see [Brenner's proof of the one-dimensional theorem](https://msp.org/pjm/1973/45-2/pjm-v45-n2-p03-p.pdf). Over finite fields [Berget and Huang, arXiv:1106.1928, §4.2 and Theorem 4.3](https://arxiv.org/abs/1106.1928) study the split-torus action on partial flags and give torus fixed-point counts more generally. The field computation above is its elementary single-eigenline specialization. The line-translation cycle lengths used in the dyadic calculation are the familiar prime-power cusp widths, e.g. [Tatitscheff, He and McKay, arXiv:1812.11752v2, Proposition 19, equation (11)](https://arxiv.org/abs/1812.11752v2). The scope here is the sign across odd prime-power lifts for all split flag types, the combined dyadic sign character, and the resulting CRT evaluation. No claim is made for arbitrary nonsplit chains, arbitrary permutations, or integer factorization.

Small exact checks directly enumerated 95 finite split flag spaces and evaluated the actual cycle signs of 1747 permutations, including 685 at pure dyadic moduli. All agreed with the formulas. For example, at $\mathbb Z/9\mathbb Z$ on the projective line the sign of $D(2)$ is $-1$, despite the Jacobi symbol with denominator $9$ being $+1$. The odd-prime-power rule uses the Legendre symbol of the residue prime.
