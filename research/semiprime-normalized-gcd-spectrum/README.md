# Two spectral scales of the normalized GCD matrix on semiprimes

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $\mathcal E_-(X)=\{pq\le X:p<q,\ p,q\ {\rm prime}\}$ and $\mathcal E_+(X)=\{pq\le X:p\le q,\ p,q\ {\rm prime}\}$. For either sign let
$$
 K_X^\pm=\left(\frac{\gcd(m,n)}{\sqrt{mn}}\right)_{m,n\in\mathcal E_\pm(X)}
        =\left(\frac{\sqrt{mn}}{\operatorname{lcm}(m,n)}\right)_{m,n\in\mathcal E_\pm(X)}.
$$
Write $B_X=\sum_{p\le X}p^{-1}$ and $P_2=\sum_p p^{-2}$. Let $q_1=2,q_2=3,\ldots$ be the primes and for every $j\ge1$ put
$$
 H_j=\operatorname{diag}(1-q_i^{-1})_{i=1}^j+w_j w_j^{\mathsf T},\qquad
 (w_j)_i=q_i^{-1/2}.
$$
These are fixed matrices with all diagonal entries equal to one. Multiplicities are always counted in spectra.

**Theorem.**
1. The largest eigenvalue satisfies
$$
 \lambda_{\max}(K_X^\pm)
 =\tfrac12 B_X^2+2B_X+1-\left(2\mp\tfrac12\right)P_2-\tfrac12\zeta(2)+o(1).
 \tag{1}
$$
Here $+$ means squares included and $−$ means squares excluded. In (1) one can replace $B_X$ by $\log\log X+M$, where $M$ is the prime Mertens constant. Thus the inclusion of all prime squares shifts the largest eigenvalue by $P_2+o(1)$.
2. On $\mathbb R\setminus\{1\}$, for both signs the rescaled counting measures of eigenvalues converge vaguely to the same locally finite atomic measure
$$
 \frac{\log X}{X}\sum_{\lambda\in\operatorname{spec}(K_X^\pm)}\delta_\lambda
 \ \longrightarrow\
 \sum_{j\ge1}\left(\frac1{q_j}-\frac1{q_{j+1}}\right)
          \sum_{\lambda\in\operatorname{spec}(H_j),\,\lambda\ne1}\delta_\lambda .
 \tag{2}
$$
Moreover the number of eigenvalues *strictly* above $1$ is
$$
 \pi(X/3)+O\bigl(\pi(\sqrt X)+1\bigr)\sim \frac{X}{3\log X}.
 \tag{3}
$$
This count is justified separately, not inferred from vague convergence near the deleted point. The right-hand limiting measure in (2) has total mass $1/3$ above $1$ and infinite mass below $1$, locally finite away from $1$. No claim is made about the distribution in a shrinking neighborhood of $1$.

## 1. Exact incidence decomposition

For one of the two families put $v_n=n^{-1/2}$, $A=\|v\|_2^2$, and for every prime $p$ set $(h_p)_n=\sqrt{p-1}\,v_n\mathbf1_{p\mid n}$ and $B_p=\sum_{q:\ pq\in\mathcal E_\pm(X)}q^{-1}$. There is no repetition of a $p$ incidence for the square $p^2$. The elementary totient identity for each $\gcd(m,n)$ gives
$$
 K_X^\pm=vv^{\mathsf T}+C,\qquad C=\mathscr B+D,\qquad
 \mathscr B=\sum_p h_p h_p^{\mathsf T},\quad
 D_{n,n}=\varphi(n)/n.
 \tag{4}
$$
Indeed the proper nontrivial divisors of a semiprime are precisely its distinct prime divisors; the remaining term $d=n$ only occurs on the diagonal. This is the classical Smith factorization specialized to the two factor layer.

The nonzero eigenvalues of $\mathscr B$ are the nonzero eigenvalues of the Gram matrix of the $h_p$. Its diagonal entries are $(1-1/p)B_p\le B_X$; for $p\ne q$, the entry is $\sqrt{(p-1)(q-1)}(pq)^{-1}\mathbf1_{pq\le X}\le(pq)^{-1/2}$. For any vector the absolute off-diagonal quadratic form is bounded by $(\sum_{p\le X}|u_p|/\sqrt p)^2\le B_X\|u\|_2^2$. Thus $C$ is positive semidefinite and $\|C\|\le 2B_X+1$.

## 2. The head eigenvalue, including its constant

The missing ordered product region has a finite limit:
$$
 L_X=\sum_{\substack{p,q\le X\\pq>X}}\frac1{pq}\longrightarrow\zeta(2).
 \tag{5}
$$
To see this, use $a=\log p/\log X,\ b=\log q/\log X$ in $(0,1]^2$. On the fixed square $[\epsilon,1]^2$, prime Mertens gives weak convergence of the one-dimensional measures to $da/a$, hence of the product measures; the boundary $a+b=1$ has limiting measure zero. For $p\le X^\epsilon$, with $\epsilon<1/4$, Mertens with error $O(1/\log X)$ uniformly on $[X^{3/4},X]$ gives
$$
 \sum_{X/p<q\le X}\frac1q
 \ll \frac{\log p}{\log X}+\frac1{\log X}.
$$
Summing over these $p$ with weights $1/p$ gives $O(\epsilon)+o(1)$ by $\sum_{p\le y}(\log p)/p\ll\log y$; the same holds with $p,q$ interchanged. The limiting integral is $\int_0^1-\log(1-a)\,da/a=\sum_{k\ge1}1/k^2$, proving (5). In particular
$$
 A=\tfrac12 B_X^2-\tfrac12 L_X
       \ \pm\tfrac12\sum_{p^2\le X}p^{-2}
   =\tfrac12 B_X^2-\tfrac12\zeta(2)\pm\tfrac12P_2+o(1).
 \tag{6}
$$
The signs come from either removing or including the diagonal after turning the ordered product count into an unordered count.

Put $B=B_X$ and $e=v/\sqrt A$. Then
$$
 \langle e,\mathscr B e\rangle
 =\frac1A\sum_{p\le X}\frac{1-1/p}{p}B_p^2.
$$
Let $d_p=B-B_p$. Its weighted total $\sum_{p\le X}d_p/p$ is $L_X$ in the ordinary case, and $L_X+\sum_{p^2\le X}p^{-2}$ in the squarefree case. Thus it is $O(1)$. As $0\le d_p\le B$, replacing $B_p^2$ by $B^2$ in the displayed numerator costs $O(B)$. Consequently the numerator is $B^3-P_2 B^2+O(B)$, using $ \sum_{p>X}p^{-2}=O(1/X)$, and
$$
 \langle e,C e\rangle=2B-2P_2+1+O(1/B).
 \tag{7}
$$
For the diagonal term, $1-D_{pq,pq}\le 1/p+1/q$ and $1-D_{p^2,p^2}=1/p$; applying weights $v_n^2$ sums to $O(B)$, so $\langle e,D e\rangle=1+O(1/B)$.

A plain rank-one perturbation bound would leave an $O(1)$ constant uncertain. Here the direction $e$ is sufficiently close to an eigenvector of the perturbation:
$$
 \|(C-2B)e\|_2^2=O(B).
 \tag{8}
$$
For $n=pq$ with $p\ne q$, the coordinate quotient $(\mathscr B v)_n/v_n$ is $a_p+a_q$ with $a_p=(1-1/p)B_p$. For $n=p^2$ it is only $a_p$. The deficits $B-a_p$ are between $0$ and $d_p+B/p$; their weighted squared sum over primes is $O(B^2)$, since $\sum d_p^2/p\le B\sum d_p/p=O(B)$ and $\sum p^{-3}<\infty$. For distinct $p,q$, sum the inequality $(2B-a_p-a_q)^2\le 2(B-a_p)^2+2(B-a_q)^2$ with weights $1/(pq)$ and use $B_p\le B$, then divide by $A\asymp B^2$: the result is $O(B)$. The squares together contribute only $O(B^2\sum_p p^{-2}/A)=O(1)$, and the bounded diagonal does not change the order. This proves (8).

For large $X$, $A>\|C\|$ and the top eigenvalue $\lambda\ge A$ is above the compression $C_\perp$ to $e^\perp$. The scalar Schur-complement identity in $\mathbb Re\oplus e^\perp$ gives
$$
0\le \lambda-A-\langle e,C e\rangle
 =\langle b,(\lambda-C_\perp)^{-1}b\rangle
 \le\frac{\|b\|_2^2}{A-\|C\|},\qquad b=P_{e^\perp}Ce .
$$
This is $O(1/B)$ by (8). Combining (6)–(7) gives (1). Prime Mertens with $O(1/\log X)$ allows substitution in the squared term. In fact the known estimate for reciprocal semiprimes of [Bayless–Kinlaw–Lichtman, Theorem 2.3 and the following $R_2$ display](https://arxiv.org/pdf/2103.09866) gives an $O(B/\log X)$ error in (6), so the remainder in (1) can be sharpened to $O(1/B)$. That source credits ordered-product asymptotics to Tenenbaum and Qi–Hu and earlier $k=2$ work to Popa. The weaker direct proof of (5) is included for self-containment of the stated $o(1)$ result.

## 3. The off-unit spectral law and its exact upper count

In (4), delete $vv^{\mathsf T}$ and those terms $h_p h_p^{\mathsf T}$ for which $p\le\sqrt X$. The difference has rank at most $k_X=\pi(\sqrt X)+1=o(X/\log X)$. For any real cut, the two eigenvalue counts above the cut differ by at most $k_X$, by the min–max rank interlacing inequality. The same fact controls spectral sums against compactly supported $C^1$ functions by $k_X$ times their total variation.

In the remaining matrix, each coordinate $n=pq$ with $p>\sqrt X$ belongs to exactly one distinct block, the one for $p$, with $q\le X/p<\sqrt X$. The block is precisely $(1-1/p)H_j$, where $q_j\le X/p<q_{j+1}$. Coordinates with both factors at most $\sqrt X$, including all squares, are completely diagonal, and number at most $O(\pi(\sqrt X)^2)=o(X/\log X)$. Primes $p>X/2$ have no block.

For a fixed $j$, as $X\to\infty$ all integers $p\in(X/q_{j+1},X/q_j]$ are above $\sqrt X$. Their prime count is $(q_j^{-1}-q_{j+1}^{-1}+o(1))X/\log X$, and the factor $1-1/p$ tends uniformly to one. This gives the $j$-th summand in (2). To control the tail, take a test function vanishing in $(1-\epsilon,1+\epsilon)$. The rank-one update of the diagonal in $H_j$ produces at most one eigenvalue above $1+\epsilon$, also after multiplication by $1-1/p$. Below $1-\epsilon$, positivity of that update bounds the count by the number of small diagonal entries. For $p>\sqrt X$, eventually $1/p<\epsilon/2$, and any $q\ge 2/\epsilon$ has $(1-1/p)(1-1/q)\ge1-\epsilon$. Hence a fixed bound independent of $j$ and $X$ applies outside the neighborhood of $1$. All blocks with $j>J$ have $p\le X/q_{J+1}$, so their total scaled contribution has limsup $O_\epsilon(1/q_{J+1})$, by taking $X\to\infty$ for fixed $J$. The same uniform count proves local finiteness of the series. This establishes convergence for smooth tests; approximate compactly supported continuous tests uniformly with smooth tests away from $1$, using the same local count bound and rank interlacing for the full matrix. This proves (2).

For $j\ge2$, Cauchy interlacing gives $\lambda_{\max}(H_j)\ge\lambda_{\max}(H_2)=1+1/\sqrt6$, since $H_2$ is a principal block. Rank-one interlacing against the diagonal shows there is at most one eigenvalue above 1. Thus, for large $X$, every block for $p>\sqrt X$ with $j\ge2$ still has exactly one strictly above $1$ after the factor $1-1/p$. All one-entry blocks and the remaining diagonal entries are strictly below $1$. The resulting count in the reduced matrix is exactly $\pi(X/3)-\pi(\sqrt X)$. Restoring rank $k_X$ gives (3).

Finally, $H_1=[1]$; for $j\ge2$ the matrix determinant lemma gives $\det(H_j-I)=(1-j)\prod_{i=1}^j(-1/q_i)\ne0$. Combined with interlacing and the top eigenvalue, this leaves exactly $j-1$ strictly below 1. The mass above 1 telescopes to $1/q_2=1/3$. Below 1, the mass of the first $J$ terms is $\sum_{i=2}^J1/q_i-(J-1)/q_{J+1}$, which diverges since $\sum_p1/p$ diverges and $q_{J+1}\gg J\log J$. Local finiteness means the divergence can only accumulate at the excluded point $1$ (all lower eigenvalues are at least $1/2$).

## 4. Prior art and checks

- [Smith, On the Value of a Certain Arithmetical Determinant (1875)](https://doi.org/10.1112/plms/s1-7.1.208) underlies the totient-sided factorization, not a contribution here.
- [Aistleitner–Berkes–Seip, GCD sums from Poisson integrals and systems of dilated functions](https://arxiv.org/abs/1210.0741) and [Bondarenko–Seip, GCD sums and complete sets of square-free numbers](https://arxiv.org/abs/1402.0249) study this kernel and extremal bounds over general sets, not the typed semiprime cutoff in the displayed laws.
- [Hilberdink–Pushnitski, Spectral asymptotics for a family of LCM matrices](https://arxiv.org/abs/2110.14323) provide operator-level neighboring spectral asymptotics for the infinite matrix $E(\sigma,\tau)$ in its compact regime. Our normalization would set $\sigma=1/2,\tau=1$, outside both strict inequalities $\tau-2\sigma>0$ and $\tau-\sigma>1/2$; the typed finite restrictions and their singular counting scale are separate. [Hilberdink, The group of squarefree integers](https://doi.org/10.1016/j.laa.2014.05.037) gives related product matrix mechanisms. Searches for the particular fixed-order product cutoff did not locate (1)–(3); this is not an exhaustive priority assertion.
- Small finite diagnostic only: four cutoffs through $X=1400$, both signs, checked the full matrix independently of the incidence formula, the top eigenvalue, and rank interlacing at seven fixed thresholds. Further power iteration through $X=250000$ shows slow convergence of the full constant, as expected for terms measured in $1/\log\log X$; these checks are not evidence in place of the proof.
