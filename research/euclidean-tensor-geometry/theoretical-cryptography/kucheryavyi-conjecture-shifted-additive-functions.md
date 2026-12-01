# Positive lower density of omissions for shifted additive functions

Mathematical note, 2026-12-01.

**Abstract.** For every fixed integer $k\ge2$, a positive proportion of integers in every sufficiently large dyadic interval have $k$ distinct squarefree representations as $n+\omega(n)$. These witnesses work for all nonnegative integer-valued additive functions $w$ with $w(p)=1$ on primes. A counting identity therefore gives a positive lower natural density of integers omitted by $n+w(n)$, with the same lower bound for the whole class. This proves the lower-bound inequality in Kucheryavyi’s Conjecture 1, not existence of a limiting density.

### The theorem

Write \(\omega(n)\) for the number of distinct prime divisors of \(n\). For every fixed integer \(k\ge2\), there exist \(c_k>0\) and \(x_k\) such that for every real \(x\ge x_k\), at least \(c_k x\) integers \(y\in(x,2x]\) have \(k\) distinct **squarefree** preimages under \(n\mapsto n+\omega(n)\).

Consequently there are absolute constants \(c>0\) and \(N_0\) such that for **every** nonnegative integer-valued function \(w\) that equals \(\omega\) on the squarefree integers, and every integer \(N\ge N_0\),
\[
\#\{1\le y\le N:y\ne n+w(n)\text{ for all }n\ge1\}\ \ge\ cN.
\tag{1}
\]
In particular this is uniform over all additive \(w:\mathbb N\to\mathbb Z_{\ge0}\) with \(w(p)=1\) on primes. It proves positive **lower natural density**, i.e. a positive liminf, not existence of a limiting density. No growth condition on the prime-power values enters. The theorem uses just one squarefree witness set, independent of \(w\); the set of omitted values itself can depend on \(w\).

### 1. Small-prime outputs and the independent residue model

All logarithms are natural. Let \(r\ge2\) be a sufficiently large integer depending only on \(k\), fixed before \(x\to\infty\); its required size will be explicit in §5. Set
\[
u=10^5r,\qquad z=x^{1/u},\qquad L=\log\log x,\qquad H=\sqrt{L/r}.
\]
Choose an integer \(W\ge 1000r+2\) large enough that \(\sum_{t<p\le t^2}p^{-1}\le2\) for \(t\ge W\), possible by Mertens' formula, and fix \(M=\prod_{p\le W}p\). Both depend only on \(r\). Use the offset and center sets
\[
\mathcal J=[L,L+H]\cap M\mathbb Z,\qquad
I=\{m\in(x,2x]\cap\mathbb Z:m\equiv1\pmod M\}.
\]
Thus \(|\mathcal J|=H/M+O(1)\asymp_r\sqrt L\). For large \(x\), all inputs \(m-j\) are positive and at most \(2x\); the congruences ensure every one avoids every \(p\le W\). Write \(\omega_{\le z}\) and \(\omega_{>z}\) for the counts of distinct primes in the indicated ranges.

For a nonempty subset \(J=\{j_1,\ldots,j_s\}\subset\mathcal J\), with \(s\le2r\), write
\[
D_J(m)=\prod_{\substack{W<p\le z\\p\mid\prod_{j\in J}(m-j)}}p.
\]
This is squarefree and records occupied primes, not their powers. In the model, for each \(W<p\le z\) choose \(U_p\) independently uniformly mod \(p\); put \(X_{p,i}=1_{\{U_p=j_i\bmod p\}}\), \(\mathbf S=\sum_p\mathbf X_p\), and \(\mathbf D=\prod_{p:\mathbf X_p\ne0}p\). The root set \(\mathcal R_p=\{j_i\bmod p\}_i\) has size \(\nu(p)\le s\). Positions need not be independent at the same prime.

### 2. A local limit estimate, also after deleting one prime

Uniformly for \(s\le2r\), the offsets, the target \(\mathbf a\in\mathbb Z^s\), and an optional deletion of any one model prime, the corresponding sum \(\mathbf S'\) satisfies
\[
\Pr(\mathbf S'=\mathbf a)
=(2\pi L)^{-s/2}\left(\exp\left[-\|\mathbf a-\mu'\mathbf1\|^2/(2L)\right]+o_r(1)\right),
\tag{2}
\]
where \(\mu'\) is the common coordinate mean in the retained set and equals \(L+O_r(1)\).

For the proof, each retained prime has coordinate mean \(1/p\) and variance \(1/p-1/p^2\). An off-diagonal covariance is \(1_{\{p\mid j_i-j_\ell\}}/p-1/p^2\). The diagonal sums equal \(L+O_r(1)\), by Mertens and the fixed \(u,W\). The off-diagonal sums are \(O(\log\log(H+3)+1)=o(L)\), because \(0<|j_i-j_\ell|\le H\). Deleting one prime changes these sums by \(O_r(1)\). The summed centered third absolute moments are \(O_r(L)\), since each bounded vector is nonzero with probability at most \(s/p\). Taylor expansion of the logarithm of the centered characteristic function at \(\mathbf t=\mathbf v/\sqrt L\) gives convergence to \(\exp(-\|\mathbf v\|^2/2)\), uniformly in all the stated choices and bounded \(\mathbf v\). The summed Taylor remainder is \(O_r(\|\mathbf v\|^3/\sqrt L)\), with the quadratic error from the logarithms bounded by \(O_r(\|\mathbf v\|^4/L)\).

For domination throughout the Fourier box \([-\pi,\pi]^s\), retain the factors from \(p>\max(W,H,4r)\). For such \(p\), \(\mathbf X_p\) is zero with probability \(q_0=1-s/p\ge1/2\), and takes each coordinate basis vector with probability \(1/p\). Writing \(\phi_p(\mathbf t)=\mathbb E e^{i\mathbf t\cdot\mathbf X_p}\), expand \(1-|\phi_p|^2\) as a sum of nonnegative terms over pairs of its possible values. The pairs with zero give \((2q_0/p)\sum_i(1-\cos t_i)\), so \(|\phi_p|\le\exp(-c_0\|\mathbf t\|^2/p)\) for an absolute \(c_0>0\). Summing over these primes gives \(L-o_r(L)\), also after deletion of one prime. Scaling the Fourier box by \(\sqrt L\) thus yields an integrable Gaussian majorant. Dominated convergence gives uniform \(L^1\) convergence of the scaled centered functions extended by zero outside the box. The target phase has modulus one, so inversion and the standard Gaussian integral give (2) uniformly over every target.

For a tuple with \(s=r\) and target \(a_i=j_i\), its probability before trimming is \(\ge\frac12(2\pi L)^{-r/2}\) for large \(x\), because \(rH^2=L\) and \(\mu'=L+O_r(1)\). For arbitrary targets, with or without a deleted prime, the uniform upper bound is \(2(2\pi L)^{-s/2}\). In particular the ratio of the upper bound after deletion to the full central lower bound is at most 4. To estimate \(\log\mathbf D\) conditional on the whole central event \(\mathbf S=(j_i)\), expose at \(p\) any occupied residue, with probability \(1/p\). Each corresponding conditional point event has a specific target in the deleted-prime model. Summing over its at most \(r\) possible occupied residues gives
\[
\mathbb E[\log\mathbf D\mid\mathbf S=(j_i)]\le 4r\sum_{p\le z}\frac{\log p}{p}\le8r\log z
\]
for sufficiently large \(x\). Markov at \((\log x)/16\) gives conditional loss at most \(128r/u<0.002\). The resulting trimmed probability \(P_J^*=\Pr(\mathbf S=(j_i),\mathbf D\le x^{1/16})\) therefore obeys
\[
0.49(2\pi L)^{-r/2}\le P_J^*\le 2(2\pi L)^{-r/2}.
\tag{3}
\]
For any \(s\le2r\) and any cutoff, the corresponding upper bound is \(2(2\pi L)^{-s/2}\).

### 3. Relative arithmetic comparison for the trimmed model

For \(1\le s\le2r\), any target and any cutoff \(D_0\le x^{1/8}\), if \(P=\Pr(\mathbf S=\mathbf a,\mathbf D\le D_0)\), then the number \(C\) of \(m\in I\) with \(\omega_{\le z}(m-j_i)=a_i\) and \(D_J(m)\le D_0\) satisfies
\[
\left| C-(x/M)P\right|\le 0.01(x/M)P+O_r(x^{3/8}).
\tag{4}
\]
We will also use two versions: (i) adding one congruence at a prime \(p_*>z\) replaces the main term by \((x/(Mp_*))P\); (ii) imposing \(m\equiv j_i\bmod p^2\) for \(W<p\le z\) replaces the main term by \((x/(Mp))P_i(p)\), where \(P_i(p)\) restricts the model event to \(U_p=j_i\bmod p\). The same relative and absolute errors apply. In (ii) this is a refinement of an occupied residue, not an independent new prime condition.

To prove the comparison, describe a pattern by its occupied prime product \(d\le D_0\) and one specific root residue at each occupied prime. Even when several positions have the same residue, the condition at an occupied prime is a single congruence. CRT gives a base class mod \(Md\), of model weight \(1/d\) after conditioning on \(I\). The optional case (i) multiplies the base modulus by \(p_*\); in (ii), retain only patterns with the required residue at the occupied prime \(p\), and replace its class mod \(p\) by the unique selected class mod \(p^2\), multiplying the base modulus by \(p\). What remains is to avoid the \(\nu(q)\) root residues at each unoccupied prime \(W<q\le z\). None of these primes divides the base modulus in any of the three cases.

Partition the unoccupied primes using the intervals \((z^{2^{-b-1}},z^{2^{-b}}]\), for \(b\ge0\), clipped at \(W\). In a block \(B_b\) one has \(\sum_{q\in B_b}\nu(q)/q\le4r\), by the choice of \(W\) and \(s\le2r\), also for the last block whose upper endpoint is at most \(W^2\). As \(\nu(q)/q\le1/2\), its model survival probability \(V_b=\prod_{q\in B_b}(1-\nu(q)/q)\) is at least \(\exp(-8r)\). For a given \(m\) let \(b_b(m)\) denote the number of hits in block \(B_b\), and set
\[
A_b=1_{\{b_b(m)=0\}},\qquad U_b=\sum_{h=0}^{\ell_b}(-1)^h\binom{b_b(m)}h,\qquad
E_b=\binom{b_b(m)}{\ell_b+1},\qquad \ell_b=100r+2b.
\]
The upper and lower alternating binomial inequalities give \(U_b-E_b\le A_b\le U_b\) and \(U_b\ge0\). Telescoping the difference of products of nonnegative factors gives
\[
\prod_b U_b-\sum_b E_b\prod_{c\ne b}U_c
\ \le\ \prod_b A_b\ \le\ \prod_b U_b.
\tag{5}
\]
By independence across model blocks and the upper bound on elementary symmetric sums, \(\mathbb E E_b\le(4r)^{\ell_b+1}/(\ell_b+1)!\). Hence, with \(\delta_b=\mathbb E E_b/V_b\), one has \(\delta_b\le e^{8r}8^{-(100r+2b+1)}\) (use \(4e/100<1/8\)). In particular \(\sum_b\delta_b<10^{-4}\). Dividing the expected upper bound in (5) by \(\prod_b V_b\) gives a ratio between 1 and \(\exp(\sum\delta_b)\). Dividing the expected lower bound in (5) by the same product gives a ratio at least \(1-\exp(\sum\delta_b)\sum\delta_b\), since \(0\le\mathbb E U_b-V_b\le\mathbb E E_b\). Thus each of the bounding model expectations differs from the desired probability by at most 1% relative, **for every fixed pattern**.

Each term in (5) specifies hitting the root set at a squarefree product \(d'\) of selected unoccupied primes, independent of the base in the CRT. The absolute coefficient at \(d'\) is 1 in each bounding expansion: a monomial in a subtracted term has exactly one block where the selection exceeds \(\ell_b\), thus determines that subtracted term; no upper-term monomial has such a block. Moreover
\[
\log d'\le\left(\sum_{b\ge0}(100r+2b)2^{-b}+1\right)\log z
=(200r+5)\log z<(\log x)/16 .
\]
For each such term and fixed pattern, counting at most \(s^{\omega(d')}\) residue classes by the floor formula gives the exact model main term and absolute error \(O(s^{\omega(d')})\). This remains valid for any size of base modulus. For each fixed \(r\) one has \((2r)^{\omega(a)}\ll_r a\), by bounding the ratio separately at the finitely many primes \(<2r\), so summing over \(d'\le x^{1/16}\) costs \(O_r(x^{1/8})\) per pattern. There are at most \(s^{\omega(d)}\) patterns at each \(d\le D_0\). Thus the total absolute error is \(O_r(x^{1/8}D_0^2)=O_r(x^{3/8})\). Patterns are disjoint and each has the same relative error bound on its main term. Summing the patterns that meet the target proves all three versions of (4).

### 4. Squarefree filtering and large-prime displacement

Take now \(|J|=r\) and let \(E_J\) be the arithmetic event in (4) with \(\mathbf a=(j_i)\) and \(D_0=x^{1/16}\); denote \(C_J=|E_J|\). By (3) and (4), \(C_J\asymp_r x L^{-r/2}\) uniformly in \(J\).

For \(W<p\le z\), exposing the residue \(U_p=j_i\bmod p\) and bounding the remaining target by the deleted-prime upper bound, without requiring the trim in this upper bound, gives \(P_i(p)\le(2\pi L)^{-r/2}(2/p)\le5P_J^*/p\). The \(p^2\) version of (4) therefore gives
\[
\#\{m\in E_J:p^2\mid m-j_i\}\ \le\ 8C_J/p^2+O_r(x^{3/8}).
\]
Indeed the additional \(1/p\) comes from refining the existing occupied CRT congruence. Summing in \(p\le z\) and over the \(r\) coordinates, the error is \(O_r(zx^{3/8})=o_r(C_J)\), the main term at most \(8r\sum_{p>W}p^{-2}C_J< C_J/100\). The primes \(\le W\) do not divide any input.

For each fixed \(j_i\), discard every \(m\) for which \(p^2\mid m-j_i\) for some \(p>z\). Counting even without the restrictions of \(E_J\), this costs at most
\[
\sum_{z<p\le\sqrt{2x}}(x/p^2+O(1))=O(x/(z-1)+\sqrt x)=o_r(C_J).
\]
This is a per-tuple comparison uniform in the coordinate, so the factor \(r\) does not change the estimate. Thus altogether at most \(C_J/10\) of \(E_J\) have any nonsquarefree input for sufficiently large \(x\).

Separately, for each \(j_i\) and \(z<p_*\le x^{1/8}\), the coprime version of (4) bounds \(\#\{m\in E_J:p_*\mid m-j_i\}\le 2 C_J/p_*+O_r(x^{3/8})\). The summed floor error is \(O_r(x^{1/2})=o_r(C_J)\). The prime sum \(\sum_{z<p_*\le x^{1/8}}1/p_*=\log(u/8)+o(1)\), by Mertens; there are at most eight primes \(>x^{1/8}\) dividing any eligible input \(m-j_i\le2x\), since a product of nine exceeds \(2x\) for large \(x\). Therefore with \(B_r=12+3\log u\),
\[
\sum_{m\in E_J}\sum_{j\in J}\omega_{>z}(m-j)\le r B_r C_J.
\tag{6}
\]
By Markov, at least half of \(E_J\) has total large-prime count at most \(2rB_r\). Intersect with the all-squarefree event, losing at most \(C_J/10\). Call the surviving set \(E'_J\); its size is at least \(2C_J/5\). No independence between the two filters is required.

### 5. Force each collision, then count distinct outputs

For \(m\in E'_J\), at least \(3r/4\) of the different inputs \(m-j\) have \(\omega_{>z}(m-j)\le Q_r=\lceil8B_r\rceil\). They are squarefree and, because of the exact small-prime targets, their actual outputs are
\[
m-j+\omega(m-j)=m+\omega_{>z}(m-j)\in[m,m+Q_r].
\]
Fix \(r\) at the start so that \(3r/4>(k-1)(Q_r+1)\), possible since \(Q_r=O(\log r)\). The pigeonhole principle forces \(k\) distinct squarefree inputs to have a common output in this interval.

To count centers rather than tuples, define \(T(m)=\sum_{|J|=r}1_{E'_J}(m)\) over the allowed offsets. The first moment satisfies \(\sum_{m\in I}T(m)\gg_r xL^{-r/2}|\mathcal J|^r\gg_r x\). For two tuples let \(U=J\cup J'\), \(s=|U|\). An intersection center has consistent small-prime targets on \(U\), with \(D_U=\operatorname{lcm}(D_J,D_{J'})\le x^{1/8}\). Dropping the squarefree and tail conditions can only increase the count, so the \(s\)-dimensional upper bound of (2), followed by (4), gives \(O_r(xL^{-s/2})\) per pair. There are \(O_r(|\mathcal J|^s)=O_r(L^{s/2})\) pairs for that \(s\), including the diagonal \(J=J'\) when \(s=r\). Summing over \(r\le s\le2r\) gives \(\sum T(m)^2\ll_r x\). Cauchy–Schwarz gives \(\gg_r x\) distinct centers with \(T(m)>0\). Each output is certified by at most \(Q_r+1\) integer centers; at most \(Q_r\) outputs can lie above \(2x\). This proves the first theorem as stated, with all constants depending only on \(k\).

### 6. Transfer to every w and lower density

For any \(w\) agreeing with \(\omega\) on squarefree inputs, the same witnesses work. Writing \(R_w(y)=\#\{n\ge1:n+w(n)=y\}\), nonnegativity gives \(\sum_{y\le N}R_w(y)\le N\). The identity
\[
\#\{y\le N:R_w(y)=0\}
=N-\sum_{y\le N}R_w(y)+\sum_{y\le N}(R_w(y)-1)^+
\]
shows that every certified output with two preimages contributes one to a uniform lower bound on the number of omissions. Take \(k=2\) and \(x=N/2\), so all its certified outputs lie below or at \(N\). This proves (1), with uniform absolute \(c,N_0\); equivalently \(\liminf_{N\to\infty}\inf_w \#\{y\le N:R_w(y)=0\}/N>0\). No conclusion of existence of a density, or universal per-dyadic omission bound for arbitrary \(w\), is needed. For \(w=\omega\), the latter bound also follows because inputs from below \(x\) contributing to \((x,2x]\) are confined to within \(O(\log x)\) of \(x\).

### Literature and limits of the claim

* P. A. Kucheryavyi, *On Numbers Not Representable as n+w(n)*, Mat. Zametki 113:3 (2023), 392–404, [published Russian full text, p. 392](https://www.mathnet.ru/links/3ffa54d51ba3fbb703c33472531e6c12/mzm13718.pdf#page=1), [Russian DOI](https://doi.org/10.4213/mzm13718); Math. Notes 113:3 (2023), 384–395, [English DOI](https://doi.org/10.1134/S0001434623030070). The published **Conjecture 1** asks for \(\Xi(N)\gg N\) for the nonnegative integer-valued additive class \(w(p)=1\), and Theorem 1 gives \(\Xi(N)\gg N/\log\log N\). Here \(\Xi(N)\) is the number of omissions up to \(N\); the conjecture is about the lower bound (liminf), not the existence of natural density. The [preprint v3](https://arxiv.org/pdf/2203.12006) agrees, with the transliteration Kucheriaviy.
* P. Erdős, A. Sárközy, C. Pomerance, *On locally repeated values of certain arithmetic functions, I*, J. Number Theory 21 (1985), 319–332, [p. 332 remarks](https://math.dartmouth.edu/~carlp/PDF/49.pdf#page=14). Their two asymptotics ask for a positive-limit constant for the count of collision-participating inputs, and a constant for ordered coincident pairs with the printed diagonal included. This proof gives lower bounds, not either EPS asymptotic. Their [1997 paper IV](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf) proves unbounded pointwise multiplicity; that is not the fixed-multiplicity lower-density statement above. The broader problem on arbitrary slow-growing functions, Erdős #122, is not addressed.
* M. R. Gabdullin, V. V. Iudelevich, F. Luca, *Numbers of the form k+f(k)*, J. Number Theory 262 (2024), 58–85, [preprint](https://arxiv.org/pdf/2306.16035), identifies the \(\omega\) case of the omitted-values lower bound as still open. Tenenbaum's [joint full-count upper bounds](https://arxiv.org/abs/1710.04877) and Tao–Teräväinen's [quantitative two-point method](https://arxiv.org/html/2512.01739v2) concern close topics. The present proof needs neither; its finite relative comparison is given explicitly and the only prime estimates used are the two classical Mertens sums.
