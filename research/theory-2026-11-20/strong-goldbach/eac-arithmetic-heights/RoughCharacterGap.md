# Parity on three rough decompositions with a prescribed product

Throughout this note $N$ is even, $L=\log N$ and $G=(\mathbb Z/N\mathbb Z)^\times$. Put $I=[N/3,2N/3]$ and
$$
 \mathcal R=\{n\in I:(n,N)=1,\ \mu^2(n(N-n))=1,\
                      P^-(n(N-n))>N^\eta\}.
$$
Let $\lambda(n)=(-1)^{\Omega(n)}$ be the Liouville function. Here it agrees with the Möbius sign on both sides. A character is a multiplicative character on $G$.

**Proposition 103.** Use the uniform real-zero gap of [Banks, Theorem 1.1](https://arxiv.org/abs/2610.15483) or [Kerr, Theorem 1](https://arxiv.org/abs/2610.21099), based on the OpenAI argument. There are absolute $c>0$ and $\eta_0>0$ such that for each fixed $0<\eta\le\eta_0$ and all sufficiently large even $N$,
$$
 \max_{\chi\bmod N}\left|\sum_{n\in\mathcal R}\lambda(n)\chi(n)\right|
                    \le (1-c)|\mathcal R| .                          \tag{1}
$$
The maximum includes the principal character, characters of full conductor, and nonreal characters. Moreover for **every** $u\in G$ and $\sigma=\pm1$,
$$
 \#\{(n_1,n_2,n_3)\in\mathcal R^3:
     n_1n_2n_3\equiv u\bmod N,\ \lambda(n_1n_2n_3)=\sigma\}
                         \gg \frac{|\mathcal R|^3}{\phi(N)} .         \tag{2}
$$
The implied constant is absolute. The rows can be made distinct. Even after requiring all six summands to be composite these conclusions hold upon decreasing $\eta_0$ and $c$ if necessary.

This rules out predicting the sign with accuracy tending to one by a real character on these rows. It does **not** rule out $\lambda(n)=-\lambda(N-n)$ on almost every row. That is a correlation of two actual signs. In (2) the product of the three reflected entries is $-u\bmod N$, and both signs being frequent at each of $u,-u$ allows opposite signs under reflection.

We give the details since a separate estimate on each sign without the product constraint would not yield (2). A related result of [Aquila](https://hexagonmath.org/pdf/2611.01153v1) studies prediction from the small prime factors with a prime or semiprime on the opposite side. Here the opposite side is rough and the predictors include all characters of the target modulus.

## 1. Split primes in a power range below the target

We need only a coarse interval of powers. Uniformly for any real character $\psi$ modulo $3N$, there is an absolute $a\in(0,.01)$ such that
$$
       \sum_{\substack{N^a<p\le N^{.8}\\ \psi(p)=1}}
                     \frac{\log p}p \gg L .                          \tag{3}
$$
The principal case follows by Mertens. Otherwise take its primitive inducing character $\xi$ of conductor $q\le3N$. Here $\mathscr L$ denotes $L(s,\xi)$, to distinguish it from the logarithm $L$.

For clarity, the consequence of the real-zero gap we use is
$$
       \mathscr L(1+1/L)\asymp\mathscr L(1)\gg 1/L.                  \tag{4}
$$
Indeed the real zeros of $\mathscr L$ are separated from 1 by $\gg1/L$ by the cited result. The classical zero-free region gives the same distance for nonreal zeros, since only a real zero can be exceptional. For an elementary verification of the log-derivative step, the Hadamard formula for the completed primitive function gives on $1\le s\le1+1/L$
$$
 \frac{\mathscr L'}{\mathscr L}(s)=
   \sum_{\rho}\Re\frac1{s-\rho}-\frac12\log(q/\pi)
       -\frac12\frac{\Gamma'}{\Gamma}((s+\epsilon)/2),
 \qquad \epsilon=(1-\xi(-1))/2 ,
$$
where $\rho$ ranges over nontrivial zeros. The constant in the real part cancels by the functional equation. At the right endpoint the Euler product bounds the absolute log derivative by $-\zeta'/\zeta(1+1/L)=O(L)$. Every summand of the zero sum is nonnegative and at most a fixed multiple of its right-endpoint value throughout the interval, by the distance bound and the triangle inequality. Thus the log derivative is $O(L)$ there. Integrate, and use $\mathscr L(1+1/L)\ge\zeta(2+2/L)/\zeta(1+1/L)$. This proves (4). Standard analytic background is in [Tao's notes on multiplicative number theory](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/).

Put $f=1*\xi$ (Dirichlet convolution), so $f\ge0$. For $N^{.65}\le X\le N^{.8}$,
$$
                 \sum_{m\le X} f(m)=(1+o(1))X\mathscr L(1).
$$
To see this, sum $\xi(d)\lfloor X/d\rfloor$ up to $D=N^{.57}$ by rounding, then group the larger $d$ by the complementary variable $\le X/D$. Pólya–Vinogradov bounds the total error, including the tail of $\mathscr L(1)$ by partial summation, by $O(D+(X/D)\sqrt{q}\log(2q))$, sufficient by (4). Consequently at $Y=N^{.8}$,
$$
 \sum_{m\le Y}\frac{f(m)\log m}{m}\gg L^2\mathscr L(1),\qquad
 \sum_{m\le Y}\frac{f(m)}m
 \le e\,\zeta(1+1/L)\mathscr L(1+1/L)\ll L\mathscr L(1).
$$
The first inequality follows by summing on dyads in the displayed range. Since $f\log=f*((1+\xi)\Lambda)$, positivity forces
$\sum_{d\le Y}(1+\xi(d))\Lambda(d)/d\gg L$. Higher powers cost $O(1)$ and primes dividing $3N$ cost $O(\log L)$ by splitting at $L^2$. Removing primes below $N^a$ for a sufficiently small absolute $a$ by Mertens proves (3). In particular this use of the real-zero gap does not require a fixed zero-free half-plane.

## 2. Comparing multipliers on a common residual variable

Use $\mathcal R^*$ for the same set before squarefreeness. The [fundamental lemma, Ford, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) at level $N^{.1}$ and Mertens give
$$
          |\mathcal R^*|\asymp \frac{SN}{\eta^2L^2},
    \qquad S=\mathfrak S(N)\asymp N/\phi(N).                          \tag{5}
$$
Here the factors of the sieve product are $1-2/p$ for $p\nmid N$, $1-1/p$ otherwise. Extra exclusions of primes of $N$ above $N^\eta$ and the squarefree restriction remove $O_\eta(N^{1-\eta}L)$ integers. The constants in the comparison are absolute for all small fixed $\eta$, with the large-$N$ threshold depending on $\eta$.

Suppose that (1) fails for real characters with every positive gap and every sufficiently small cutoff range. Fix the $a$ in (3), put $A=a/16$ and choose $0<\beta<A/1000$. We may then take a sequence $\eta\downarrow0$ and arbitrarily large even targets at each step such that, with a real $\chi\bmod N$ and a sign $\sigma$ possibly depending on the target,
$$
    F(n)=\lambda(n)\chi(n)=\sigma
       \quad\text{on }\mathcal R^*\text{ apart from }o(|\mathcal R^*|)
                         \text{ exceptions}.                        \tag{6}
$$
Equivalently take successive limits, with $N$ large enough for each fixed $\eta<\beta$ to make every power error below negligible. The argument also works for a sequence with fixed sufficiently small $\eta$. All constants below can depend on $a,\beta$, but are independent of $\eta$.

Let $b=1.01$, $J=L/\log b$ and for integers $i$ in $[AJ,.85J]$ put $D_i=b^i$ and
$$
       \mathcal D_i=\{D_i<d\le b^3 D_i:(d,N)=1,\ P^-(d)>N^\beta\}.
$$
Write $\mathcal B_i=(D_i,bD_i]$. Each of the two unit classes modulo 3 in $\mathcal D_i$ contains $\gg D_i/L$ primes in $\mathcal B_i$, by the prime number theorem modulo 3. The same holds in the overlap of consecutive windows.

For $d,d'\in\mathcal D_i$, $d\equiv d'\bmod 3$, choose
$$
      .4N/D_i<l\le .5N/D_i,\qquad
      P^-(l(N-dl)(N-d'l))>N^\eta .
$$
Both products $dl,d'l$ lie in $I$. There are
$$
                  \gg \frac{N}{D_i}\frac{S^2}{\eta^3 L^3}            \tag{7}
$$
such $l$ with $(l,N)=1$. Indeed there is just one excluded class at each $p\mid N$, at most three elsewhere, and at most two at 3 by the congruence on $d,d'$. The prime 2 divides $N$. The product of the survival factors is $\gg (N/\phi(N))^2/(\eta L)^3$, by comparison with $(1-1/p)^3$ and convergence of the product of $1+O(1/p^2)$ corrections outside 2 and 3. Use the fundamental lemma at level $N^{.05}$ on this interval of length $\gg N^{.15}$. The total rounding error is $O(N^{.05}L^{O(1)})$ by the divisor bound on the number of excluded class tuples. Large prime divisors of $N$ cost $O((N/D_i) L N^{-\eta}+L)$.

For fixed such $l$, the number of possible $d'$ in $\mathcal D_i$ for which $d'l\in\mathcal R^*$ is
$$
                       \ll \frac{D_i S}{\beta\eta L^2}.             \tag{8}
$$
Sieve $d'$ through $N^\beta$ and $N-d'l$ through $N^\eta$. At primes through $N^\eta$, $l$ is a unit, so the counts of excluded classes are the ones in (5). Between the two cutoffs there is just one excluded class. Apply the upper fundamental lemma with level $N^{A/2}$, using the choice of $\beta$. These two cutoffs matter for keeping the eventual gap independent of $\eta$.

Let $E_i$ count exceptional products $dl$ in (6), with $d\in\mathcal D_i$, counted with their choices of $d$. We have
$$
             \sum_i E_i=o(SN/(\eta^2L^2)).
$$
Every integer $\le N$ has at most $2^{1/\beta}$ divisors built from prime factors $>N^\beta$ with multiplicity, and each lies in at most four windows. For a same-class pair with $F(d)\ne F(d')$, every $l$ in (7) forces at least one exception by complete multiplicativity. Counting the other choice by (8) gives
$$
 \sum_i \frac{L^2}{D_i^2}
  \#\{d,d'\in\mathcal D_i:d\equiv d'\bmod3,\ F(d)\ne F(d')\}
       \ll \frac{\eta^2 L^3}{SN}\sum_i E_i=o(L).                    \tag{9}
$$
Let $s_i(r)$ be a majority sign on residue $r=1,2$ in $\mathcal D_i$. If $B_i$ counts all deviations from these two majority signs, the prime lower bounds in the windows give
$$
                \sum_i (L/D_i) B_i=o(L).                            \tag{10}
$$
The overlaps imply $s_{i+1}(r)=s_i(r)$ apart from $o(L)$ indices for each $r$. This last observation alone would allow long runs of both signs.

## 3. The only possible dependence on the factor sizes and on 3

Whenever $i,j,i+j$ lie in the window index interval, we have for $r,s\in\{1,2\}$
$$
                     s_{i+j}(rs)=s_i(r)s_j(s)                       \tag{11}
$$
apart from $o(L^2)$ pairs of indices. Here the arguments are reduced modulo 3. To see this, omit $o(L)$ input indices as permitted by (10) so that in each indicated class $\gg D_i/L$ primes in $\mathcal B_i$ have the indicated sign. Products of these primes for $i,j$ lie in $\mathcal D_{i+j}$. If (11) fails they are all deviations counted by $B_{i+j}$. At fixed output index $k=i+j$ each integer arises at most twice over all such pairs, by unique factorization and disjointness of the input bins. Thus the exceptional pairs still to count are $\ll\sum_k L^2 B_k/D_k=o(L^2)$.

The following use of (11) avoids assuming it holds on the diagonal $i=j$. For $2h\in[(a/2)J,.81J]$, let $u$ range over $[aJ/10,aJ/8]$. Apply (11) in residue 1 to
$$
                         (h,u),\quad(h-u,u),\quad(h-u,h+u).
$$
All indices and outputs are admissible and each map from $(h,u)$ has nonzero determinant. Thus all three relations hold off $o(L^2)$ pairs, and when they hold $s_{2h}(1)=s_h(1)^2=1$. There are $\gg L$ choices of $u$ for each $h$, so $s_{2h}(1)=1$ with $o(L)$ exceptions. The overlap observation after (10) supplies the odd indices as well.

For $k\in[aJ,.8J]$ and $u$ in the same short range, use residues 2 and 1 at $u,k-u$. We get $s_k(2)=s_u(2)$ off $o(L^2)$ pairs, since $k-u$ is in the preceding range. Fixing a suitable $u$ shows that $s_k(2)$ is constant apart from $o(L)$ exceptions. Endpoint bins may be discarded. Thus for one $e\in\{0,1\}$ we have $F(p)=\chi_3(p)^e$ on primes in $(N^a,N^{.8}]$ apart from a set of total $(\log p)/p$ weight $o(L)$, where $\chi_3$ is the nonprincipal character modulo 3. Indeed (10) controls exceptional primes inside the good bins, and the prime number theorem gives bounded logarithmic weight per remaining bin.

Since $F(p)=-\chi(p)$ at unit primes, the real character modulo $3N$ induced by $\chi\chi_3^e$ must equal $-1$ there outside that exceptional mass and the primes of $3N$. This contradicts (3). Hence a uniform positive gap in (1) holds for real characters.

## 4. A positive majorant and the principal signed average

For functions on $G$ normalize Fourier coefficients by
$\widehat f(\chi)=\mathbb E_{n\in G}f(n)\overline{\chi(n)}$. Each unit has its standard integer representative in $[1,N]$. Write
$$
        m=\frac{|G|}{|\mathcal R|}\mathbf1_{\mathcal R},\qquad
        h=m\lambda .
$$
Below $\epsilon_\eta$ denotes quantities tending to zero as $\eta\downarrow0$ after taking the upper limit in $N$. We can construct $\nu\ge m$ with
$$
 \widehat\nu(1)=1+O(\epsilon_\eta),\qquad
             \max_{\chi\ne1}|\widehat\nu(\chi)|\le N^{-.3}.           \tag{12}
$$
Use the upper sieve on $n(N-n)$ at level $N^{.1}$ from (5) in place of the indicator within $I$, keeping the same normalization. The upper and lower sums on all integers differ by relative $O(\epsilon_\eta)$ by the fundamental lemma, with rounding error $O(N^{.1}L^{O(1)})$. Restricting the nonnegative majorant to units gives the asserted mean by (5) and the negligible exclusions. For a nonprincipal character the terms at sieve moduli sharing factors with $N$ vanish after this restriction. At coprime modulus $d$ each of the at most $2^{\omega(d)}$ classes gives an interval character sum after multiplying by the inverse of $d$ modulo $N$. Its size is $O(N^{1/2+o(1)})$ by Pólya–Vinogradov, also for imprimitive characters by inclusion-exclusion. The normalizing factor is $O_\eta(L^2)$, giving (12).

In particular $\max_{\chi\ne1}|\widehat m(\chi)|=O(\epsilon_\eta)+o_\eta(1)$ by positivity. For nonreal $\chi$, $\chi^2\ne1$. Maximizing the real part after one scalar rotation and applying Cauchy to that real part gives
$$
        |\widehat h(\chi)|^2\le \tfrac12(1+|\widehat m(\chi^2)|).
$$
Together with Section 3 this proves (1).

For a refinement to **prescribed individual signs** we also record
$$
                     |\widehat h(1)|=O(\epsilon_\eta)+o_\eta(1).     \tag{13}
$$
In this calculation use the same upper sum over all integers, since its total excess over $\mathbf1_{\mathcal R}$ there is $O(\epsilon_\eta)|\mathcal R|+o_\eta(|\mathcal R|)$. Split each squarefree sieve divisor as $de$, assigning each prime to $n$ or to $N-n$ and assigning primes of $N$ only to $n$. Then $(e,dN)=1$, $n=dv$ and $v\equiv N\overline d\bmod e$. Complete multiplicativity extracts $\lambda(d)$. The Liouville sum on $v$ in this class has arbitrary log savings on average over $e\le N^{.1}$, uniformly at scale $X=N/d\ge N^{.9}$. Indeed expand $\lambda(v)=\sum_{s^2\mid v}\mu(v/s^2)$. For $s\le N^{.1}$ use [maximal Möbius Bombieri–Vinogradov, (3.1)](https://arxiv.org/html/2610.20242v2#S3) at scale $X/s^2\ge N^{.7}$, then sum $s^{-2}$. For larger $s$ count directly by $O(X/(s^2 e)+1)$ per class with $(s,e)=1$. This gives $O(XN^{-.1} L+N^{.1}\sqrt X)$ in sum. The weights are bounded by one for each $d,e$. Summation over $d\le N^{.1}$ costs at most one further logarithm on the relative bound. This proves (13).

## 5. Simultaneous signs at a fixed product

In fact for arbitrary $\sigma_1,\sigma_2,\sigma_3\in\{-1,1\}$ the lower bound (2) holds with the stronger conditions
$$
                     \lambda(n_i)=\sigma_i\qquad(1\le i\le3).        \tag{14}
$$
Here the independent prescriptions concern one entry of each row.

Set $f_i=m+\sigma_i h$. Each $f_i$ has mean $1+O(\epsilon_\eta)+o_\eta(1)$ and $0\le f_i\le2m$. We use a common set $\mathcal X$ of characters consisting of 1 and all characters where $|\widehat m|$ or $|\widehat h|$ exceeds $N^{-.04}$. By Parseval and $\mathbb E m^2=|G|/|\mathcal R|\ll_\eta L^2$ we have $|\mathcal X|\ll_\eta N^{.08} L^2$. For $g=m,h$,
$$
                  \sum_{\chi\in\mathcal X}|\widehat g(\chi)|^2
                            \le 1+O(\epsilon_\eta)+o_\eta(1).         \tag{15}
$$
Indeed for any coefficients $z_\chi$ on this set,
$$
 \begin{aligned}
 \left|\mathbb E_G g(n)\overline{\sum_\chi z_\chi\chi(n)}\right|^2
 &\le\mathbb E_G m(n)\left|\sum_\chi z_\chi\chi(n)\right|^2\\
 &\le\left(\widehat\nu(1)+|\mathcal X|N^{-.3}\right)\sum_\chi|z_\chi|^2.
 \end{aligned}
$$
The first inequality uses $|g|=m$ and $\mathbb E_G m=1$. The second uses (12) after expansion. Duality gives (15). In particular the nonprincipal part of $\widehat m$ on this set has squared norm $O(\epsilon_\eta)+o_\eta(1)$.

Use normalized multiplicative convolution. Then
$$
 (f_1*f_2*f_3)(u)=\sum_\chi \chi(u)
                         \widehat f_1(\chi)\widehat f_2(\chi)\widehat f_3(\chi).
$$
Outside $\mathcal X$ the absolute sum is $O_\eta(N^{-.04} L^2)$ by Parseval on two factors. The principal term is $1+O(\epsilon_\eta)+o_\eta(1)$ by (13). On the remaining characters expand the product. Every term with at least one $\widehat m$ is $O(\sqrt{\epsilon_\eta})+o_\eta(1)$ in absolute sum, by (15) and Cauchy. The pure signed term costs at most
$$
     \max_\chi|\widehat h(\chi)|\sum_{\chi\in\mathcal X}|\widehat h(\chi)|^2
                        \le (1-c)(1+O(\epsilon_\eta)+o_\eta(1)).
$$
Since the gap $c$ is independent of $\eta$, the convolution is at least $c/2$ for sufficiently small fixed $\eta$ and then sufficiently large $N$. The left side equals $8|G|/|\mathcal R|^3$ times the count for (14). Repeated rows, including reflections of one another, have $O(|\mathcal R|)$ choices since fixing one of them determines the other and the last product factor. This is negligible by (5).

Finally rows with either entry prime have cardinality $\ll SN/(\eta L^2)$ by the upper sieve. For example sieve $n$ through a fixed small power $N^\beta$ and $N-n$ through $N^\eta$, as in (8), with $\eta<\beta$. Deleting them costs $O(\eta)$ in relative mass. With the new normalization (12), (13) and (1) persist, after enlarging the vanishing error and decreasing $c$. Repeating (15) and the convolution proof proves (14) also under that deletion.

## 6. What this rules out at the endpoint

If on a sequence $\lambda(n)\lambda(N-n)=-1$ for all but $o(|\mathcal R|)$ rows, then for an odd real character $\chi\bmod N$ the function $F(n)=\lambda(n)\chi(n)$ is invariant under reflection on almost all these rows. By (1), each of the sets $F=1$ and $F=-1$ has relative size at least $c/2$. Thus such invariance cannot be explained by almost all rows having just one of the two values. Neither this constraint nor the three-row result proves that the two sets must mix under reflection. The latter question is needed even to exclude the fully opposite-parity case of the [endpoint analysis](ShiftRigidity.md), and excluding that case alone would still leave the other branch.
