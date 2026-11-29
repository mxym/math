# Uniform index congruences for the Stern projective pair

The Stern sequence is known to have a limiting residue law at each fixed modulus. Here a two-digit transfer has a uniform gap even after arbitrary phases are attached to the digits. This separates an index congruence from the projective Stern value with a modulus-independent power saving. An application counts a sparse set of ordinary integers for which the common divisors of the index and the Stern value include a prime of power size, even after small primes are excluded. It gives no uniform success guarantee, no conclusion for balanced semiprimes, and no complete factorization.

## 1. Joint congruence theorem

Write \(s(0)=0,\ s(1)=1,\ s(2n)=s(n),\ s(2n+1)=s(n)+s(n+1)\), and put \(v(n)=(s(n),s(n+1))^{\mathsf T}\). These columns are primitive: starting at \(v(0)=(0,1)^{\mathsf T}\), their digit transitions are the unimodular matrices
\[
L=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
R=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\]
for digits 0 and 1, respectively.

For \(m\ge2\), let \(Y_m\) be the set of primitive columns modulo \(m\), identified under simultaneous multiplication by a unit. Here primitive means that the two coordinates together generate the unit ideal. Each primitive column can be completed to a determinant-one matrix by Bézout, so \(\mathrm{SL}_2(\mathbf Z/m\mathbf Z)\) acts transitively. The unit action is free, again by Bézout. Counting primitive columns at prime powers and dividing by the number of units gives
\[
|Y_m|=m\prod_{p\mid m}(1+1/p).
\]
Write \(y_m(n)=[v(n)]\). In particular \(m\mid s(n)\) holds exactly when \(y_m(n)=[0:1]\).

**Theorem.** There are absolute constants \(m_0\ge1\), \(C>0\), and \(0<\eta\le1/2\) with the following property. For \(m\ge2\) coprime to \(m_0\), any \(q\ge1\), any residue \(a\bmod q\), any \(y\in Y_m\), and any block \(I=[u2^r,(u+1)2^r)\) of integers with \(u,r\ge0\),
\[
\left|\#\{n\in I:n\equiv a\bmod q,\ y_m(n)=y\}
-\frac{\#\{n\in I:n\equiv a\bmod q\}}{|Y_m|}\right|
\le C |I|^{1-\eta}.                                               \tag{1}
\]
There is no coprimality requirement on \(q\), nor between \(q\) and \(m\). The estimate is additive; it asserts relative equidistribution only when the main term exceeds the error.

### Phase-uniform contraction

The permutation representation on the complex Hilbert space with orthonormal basis \((\delta_y)_{y\in Y_m}\) is denoted by \(\pi\); thus \(\pi(g)\delta_y=\delta_{gy}\). Let \(H_0\) be its mean-zero subspace. Consider the operator
\[
T_z=\tfrac14\big(\pi(L^2)+z\pi(RL)+z^2\pi(LR)+z^3\pi(R^2)\big),\qquad |z|=1 .
\]
The order \(RL\) for the word 01 is the order for a column vector. Two relative matrices based at \(L^2\) are
\[
 B=(L^2)^{-1}LR=\begin{pmatrix}1&1\\-1&0\end{pmatrix},\qquad
 B'=(L^2)^{-1}RL=\begin{pmatrix}2&1\\-3&-1\end{pmatrix}.
\]
Their commutator and a conjugate are
\[
 D=[B,B']=\begin{pmatrix}3&2\\4&3\end{pmatrix},\qquad
 E=BDB^{-1}=\begin{pmatrix}5&-2\\-2&1\end{pmatrix}.
\]
Both matrices have trace 6 and determinant 1. They have distinct eigenvalues with absolute values different from 1; moreover \(\det(DE-ED)=112\ne0\), so they share no eigenline. The Zariski closure of the powers of each is its maximal torus, as the eigenvalue is not a root of unity. These tori cannot both lie in a proper connected algebraic subgroup of \(\mathrm{SL}_2\): a proper one containing a torus is a torus or preserves a line. For the latter fact, diagonalize the torus and decompose the Lie algebra into the diagonal and the two root spaces; a Lie subalgebra containing both root spaces is all of \(\mathfrak{sl}_2\), and each of the other options is a torus or a Borel subalgebra. Thus \(D,E\) generate a Zariski-dense subgroup.

Use [Bourgain–Varjú, *Expansion in SL_d(Z/qZ), q arbitrary*, Theorem 1](https://arxiv.org/pdf/1006.3365) for the fixed symmetric set \(S=\{D,E,D^{-1},E^{-1}\}\). It supplies \(m_0\) for surjectivity and a uniform positive gap \(\kappa\) for these moduli. Enlarge \(m_0\) to exclude 2 and any prime where the four generator reductions coincide in part. This only excludes finitely many primes, since the four fixed matrices are distinct. This gives, for every unit \(f\in H_0\),
\[
\tfrac14\sum_{g\in S}\|\pi(g)f-f\|^2\ \ge\ 2\kappa.                \tag{2}
\]
Indeed the transitive permutation representation embeds isometrically in the regular representation via functions constant on cosets of a stabilizer, with a factor of the inverse square root of the stabilizer size.

For \(\epsilon=1-\|T_z f\|^2\), the identity for an average of four unit vectors says that the sum of their six squared distances equals \(16\epsilon\). Comparing the 01 and 10 summands with 00 shows that \(\pi(B')f\) and \(\pi(B)f\) are within \(4\sqrt{\epsilon}\) of \(z^{-1}f\) and \(z^{-2}f\), respectively. Inversion conjugates each phase and leaves its error bound unchanged; multiplying successive operators adds the errors. All phases cancel in the words \(D,E,D^{-1},E^{-1}\), of length at most six in \(B^{\pm1},(B')^{\pm1}\). So each squared distance in (2) is at most \(576\epsilon\). In particular
\[
\|T_z|_{H_0}\|\le \rho:=\sqrt{1-\kappa/288}<1
\]
independently of the modulus and the phase.

### Fourier inversion

A uniform element of \(I\) is \(u2^r+j\), with \(j\) a uniform \(r\)-digit binary suffix (including leading zeros). Its projective state is the product of the suffix matrices applied to \(y_m(u)\), with the last digit matrix on the left. To impose an index congruence, use additive characters modulo \(q\). For each frequency, the phase of a two-digit word in a position with \(h\) digits remaining to its right is \(z^{2b_1+b_2}\), with \(z=\exp(2\pi i\,t2^h/q)\). Independence of the digits therefore gives the product of two-digit averages \(T_z\); if one digit remains unmatched its average of two phased unitaries has norm at most 1. The interval start only supplies a unit scalar.

Decompose \(\delta_{y_m(u)}\) into the uniform probability vector and a vector in \(H_0\) of norm at most 1. In the uniform component all permutations act trivially. Its inverse Fourier transform produces precisely the empirical index marginal times the uniform state, not an approximation to the index marginal. In the other component every frequency has norm at most \(\rho^{\lfloor r/2\rfloor}\), and taking a single state coordinate and averaging over the \(q\) Fourier frequencies cannot increase this bound. Multiplying by \(2^r\) proves (1), for example with \(\eta=\min(1/2,-\log_2(\rho)/2)\) and \(C=\rho^{-1}\).

## 2. Sparse rough-index application

Let \(X=2^r\to\infty\), fix \(A>0\) and \(0<\beta<\eta/4\), and set \(Y=X^\beta,\ Z=(\log X)^A\). Call \(N\) rough here if it has no prime divisor \(\le Z\). The number of rough \(N\in[X,2X)\) having a prime \(p\in(Y,2Y]\) with \(p\mid N\) and \(p\mid s(N)\) is asymptotic to
\[
\frac{e^{-\gamma}X}{2Y\log Y\log Z}.                                \tag{3}
\]

For every squarefree \(d\) composed of primes \(\le Z\) and every prime \(p\in(Y,2Y]\), use (1) with \(q=dp\), \(m=p\), \(y=[0:1]\). The count of \(dp\mid N,\ p\mid s(N)\) is
\[
\frac{X}{dp(p+1)}+O(X^{1-\eta}),                                    \tag{4}
\]
uniformly in \(p,d\), because the number in the index class differs from \(X/(dp)\) by at most 1. All \(p\) are eventually coprime to \(m_0\). Apply upper and lower alternating inclusion-exclusion to exclude the primes \(\le Z\), ending at opposite parities near \(h=\lceil100\log\log Z\rceil\). The number of terms is at most \((1+Z)^{h+2}=X^{o(1)}\). In the main term the two truncations approximate \(\prod_{\ell\le Z,\ \ell\ {\rm prime}} (1-1/\ell)\) up to \(o(1/\log Z)\): put \(H=\sum_{\ell\le Z,\ \ell\ {\rm prime}}1/\ell\sim\log\log Z\); the tail of the elementary symmetric sums from order \(h-1\) onward is bounded by \(\sum_{j\ge h-1}H^j/j!\ll(\log Z)^{-2}\). The last bound follows from \(j!\ge(j/e)^j\) for the first tail term and the geometric ratio \(H/(j+1)\) thereafter. Mertens' product theorem now gives the main factor \(e^{-\gamma}/\log Z\).

Summing over \(p\in(Y,2Y]\) incurs total error \(O(X^{1-\eta}Y X^{o(1)})\), negligible in (3). By partial summation from the prime number theorem,
\(\sum_{Y<p\le2Y}1/[p(p+1)]\sim1/(2Y\log Y)\). To control repeated counting, drop roughness for a pair of distinct primes \(p,p'\) and use (1) with \(q=m=pp'\). The intersection is at most
\[
\frac{X}{pp'(p+1)(p'+1)}+O(X^{1-\eta}).
\]
Its sum over pairs is \(O(X/(Y^2\log^2 Y)+Y^2 X^{1-\eta})\), negligible since \(3\beta<\eta\). Two Bonferroni bounds for the union now give (3). No conditioning on a given integer's factorization occurs in the definition of the Stern value.

For the bit cost, the two digit transitions compute \(s(N)\) from the binary input in \(O(\log N)\) additions of integers of \(O(\log N)\) bits: the maximum coordinate at most doubles per digit. Also \(0<s(N)<N\) for \(N>1\), by induction from the two recurrences. Hence the integer \(\gcd(N,s(N))\) is computable in deterministic bit-polynomial time (e.g. \(O((\log N)^3)\) with elementary division) and is a proper divisor exceeding \(Y\) on every input counted by (3). In fact \(p\ge (N/2)^\beta\) there. This does not claim a hit for arbitrary rough inputs: (3) counts a sparse event for this scale, and neither the conditional distribution on semiprimes nor full prime decomposition is given by the proof.

## 3. Relation to the literature

[Reznick, *Regularity Properties of the Stern Enumeration of the Rationals*, §4, Lemmas 12–13 and Theorems 15–16](https://cs.uwaterloo.ca/journals/JIS/VOL11/Reznick/reznick4.pdf) supplies the digit walk and fixed-modulus unconditional equidistribution for the full primitive pair. In those results there is no simultaneous condition on the index and the rate may depend on the modulus. The increment here is the uniform twisted estimate from the two relative matrices, joint index–projective decoupling, and the resulting large-prime count after a small-prime sieve. This proof uses the established congruence-expansion theorem as an input and makes no literature-wide priority claim.
