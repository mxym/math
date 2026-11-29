# A two-coordinate, uniformly near-normed quadratic-angle reduction for BQP

Any bounded-error quantum circuit can be compiled to two real amplitudes with a uniform inverse-polynomial squared-norm guarantee, a true decision gap, and exact polynomial-time access to every specified Clifford-grid value. The cost is **quadratic**, not multilinear, dependence in each independent input pair. This distinction matters: even on actual weak echoes of shallow families of Clifford–rotation circuits, polynomially many exact Clifford-grid queries cannot recover the decision without the circuit description. The query bound below is for arbitrary tensors with these promises, not for white-box circuits, and it does not settle P versus BQP.

This result complements the [four-coordinate readout theorem](FactorQuaternionPolynomialStability.md), which needs real multilinearity, and the [polynomial-dimensional sketch](FactorSeededPauliSketch.md), which has true multilinearity but not constant output dimension.

## 1. Deterministic uniform compilation to a weak scalar echo

Write the given ordinary BQP circuit over a fixed Clifford+$T$ alphabet. Expose each non-Clifford gate as a Pauli rotation
\[
                    R_i(a_i,b_i)=a_i I+i b_i P_i,
\]
where $a_i^2+b_i^2=1$, and $P_i$ is a signed Hermitian Pauli. At $(a_i,b_i)=(\cos(\pi/8),\sin(\pi/8))$ it is the desired gate up to global phase (use the appropriate sign of $P_i$). All other gates stay fixed. Write $\mu(v)\in[-1,1]$ for the terminal Pauli expectation, with its sign chosen so that yes instances give $\mu(v^*)\ge 1/3$ and no instances $\mu(v^*)\le-1/3$. This is a multihomogeneous quadratic in the input pairs: the full state is multilinear, and the expectation uses its conjugate and itself. On the product Clifford grid
\[
                 (a_j,b_j)=(\cos\theta_j,\sin\theta_j),
             \qquad \theta_j\in\{0,\pi/4,\pi/2,3\pi/4\},
\]
every exposed gate is Clifford, and $\mu$ is exactly $-1,0$ or $1$, computable by a stabilizer tableau. These four samples of each angle are redundant for partial harmonic degree one in $2\theta_j$, but the reduction gives access to **all four**, not just a chosen tensor basis.

Use $r\ge1$ independently parameterized copies, with expectation functions $\mu_k(v^{(k)})$. Set
\[
 c=\frac{16r^2-1}{16r^2+1},\qquad
 s=\frac{8r}{16r^2+1},\qquad
 F(v)=\prod_{k=1}^r(c+i s\,\mu_k(v^{(k)})).
 \tag{1}
\]
On arbitrary nonunit inputs homogenize the constant term by $\prod_i(a_{ki}^2+b_{ki}^2)$ in its block. Thus $F$ is a complex scalar, or two real output coordinates, and has degree two in each individual real pair. It is also a literal echo amplitude: run the $k$-th parametrized circuit, apply $cI+i s\,O$ for its terminal Pauli $O$, and undo the computation with the same variable pairs. Its matrix element on the initial computational state is $c+i s\,\mu_k$. The product uses fresh work registers. Projection back onto their initial states in this description is just the amplitude identity; no actual postselection algorithm is being claimed.

For all independent unit angles,
\[
   1-\frac1{4r}\ \le\ 1-rs^2\ \le\
   |F(v)|^2=\prod_k(c^2+s^2\mu_k^2)\ \le\ 1.            \tag{2}
\]
At the target set every copy to $v^*$. Write $F(v^*)=|F|\exp(i\phi)$ with $\phi=r\arctan(s\mu(v^*)/c)$. Since $\beta=2\arctan(1/(4r))$ satisfies $\cos\beta=c$ and $\sin\beta=s$, $|\phi|\le r\beta\le1/2$. For $r\ge1$ we have $s/c\ge8/(17r)$ and $s/c\le 8/(15r)$; for $0\le x\le8/15$, $\arctan x\ge x/(1+x^2)\ge3x/4$. Thus $|\phi|\ge2/17$ in promised cases, with the sign of $\mu$. On $|\phi|\le1/2$ one has $|\sin(2\phi)|\ge|\phi|$. Use the fixed real effect that projects onto $(1,1)/\sqrt2$, evaluating it on the normalized two-vector. Its outcome probability is
\[
                         \frac{1+\sin(2\phi)}2,
\]
a true constant gap around $1/2$. The normalization denominator is bounded below in (2); it is not an exponentially small herald.

Take $r$ to be any specified polynomial in the **source** size (or in a separately specified inverse norm tolerance). The description and each selected grid-entry computation have polynomial bit cost: calculate the $r$ stabilizer Pauli expectations and multiply the displayed rational complex factors. The number of independent pairs is $r$ times the number of exposed rotations, so (2) is not stronger than every inverse power of that enlarged number for free. There is no repeated angular label across the $r$ blocks, but **within** each echo the forward and reverse use the same pair. This is exactly why the multilinear receiver does not apply.

## 2. Exact query obstruction at the same output size and norm scale

Let $n$ be even, $r\ge1$, and allow adaptive queries at **arbitrary** points of the full Clifford grid of the $rn$ pairs. Even exact answers do not suffice with at most $2^{n-2}$ deterministic queries to decide a fixed constant gap for the general quadratic class. This holds with the target explicitly given as $\theta=\pi/8$ at every coordinate and with the same normalization promise (2).

In one block write
\[
 u(\theta_1,\ldots,\theta_n)=
       \bigotimes_{j=1}^n(\cos 2\theta_j,\sin 2\theta_j)\in\mathbb R^{2^n},
       \qquad u_*=u(\pi/8,\ldots,\pi/8).
\]
Every $u$ has norm one. Each grid point gives the positive or negative of a single standard basis vector. The target $u_*$ has every entry $2^{-n/2}$. Reply to the query algorithm with $c^r$ at every queried point. For block $k$ let $S_k$ be the set of coordinate indices queried in that block during this reply transcript, and let $P_{S_k}$ be orthogonal coordinate projection. Define
\[
 b_k(\theta)=\langle (I-P_{S_k})u_*,u(\theta)\rangle .
\]
This is a real quadratic in every original pair, because $\cos 2\theta=a^2-b^2$ and $\sin 2\theta=2ab$. It has $|b_k|\le1$, is zero at each queried local point, and has $b_k(\theta_*)=1-|S_k|/2^n\ge3/4$. Now both tensors
\[
                       F_\pm=\prod_{k=1}^r(c\pm i s b_k)
\]
agree with the full transcript exactly and satisfy (2). At the target their phases are opposite and have magnitude at least $(3/4)(3/4)(8/17)=9/34$, by the preceding arctangent bounds applied in each block, and at most $1/2$. The same fixed effect gives acceptance above $3/5$ for $F_+$ and below $2/5$ for $F_-$. The grid values are rationals of polynomial bit length, since $n$ is even. The construction works also against a promised worst-case query cap: if the algorithm has not stopped at the cap on the reply sequence, each of the two promised completions has the same prefix and violates that cap. Otherwise the two completions force a wrong output on one of them.

The witness coefficients can be described by the lists of removed indices plus the factorized all-ones vector. Nevertheless the impossibility is only a **black-box grid-query** result. The $b_k$ are not in general Pauli expectation functions, and their grid values need not be integers, so it does not exclude a receiver exploiting the actual circuit or its additional grid constraints. If $r$ is polynomial in $n$, the query lower bound is superpolynomial in the total number of pairs.

## 3. Exact query obstruction on genuine circuit echoes with integer grid data

The need for white-box structure persists even if all the scalar functions in (1) really are Pauli expectations. Use $n=2m$ exposed rotations. For each pair of angles, put $\varphi=2\theta$ and define
\[
 f_0(\varphi_1,\varphi_2)=\cos(\varphi_1-\varphi_2),
 \qquad
 f_1(\varphi_1,\varphi_2)=\sin(\varphi_1+\varphi_2).
\]
Both are one-qubit Pauli expectations with input $|+\rangle$: use oppositely signed $Z$ rotations and measure $X$ for $f_0$, or equally signed rotations and measure $-Y$ for $f_1$ (with the positive $i$ convention in §1). Taking the tensor product across all $m$ pairs gives
\[
                     \mu_\sigma=\prod_{j=1}^m f_{\sigma_j},
                      \qquad \sigma\in\{0,1\}^m .
\]
Its measurement is one Pauli product, which fixed Cliffords can send to a single terminal $Z$. An overall choice of sign $\pm$ makes $\pm\mu_\sigma$ a genuine source expectation. The same source is repeated in all $r$ blocks of the echo.

At the target $\varphi_i=\pi/4$, both local functions equal one, so the two sign choices give opposite constant-gap decisions. At a grid point $\varphi_j=\pi k_j/2$, the local nonzero supports are exact opposites: $f_0\ne0$ if and only if $k_1+k_2$ is even, and $f_1\ne0$ if and only if it is odd. All nonzero values are $\pm1$. Hence each full grid point in one block tests at most one hidden string $\sigma$; the other strings give zero. A query to the total echo tests at most $r$ strings. Off the tested strings its answer is exactly $c^r$ for **both** signs.

Against the constant-answer transcript the deterministic lower bound is therefore $\lceil 2^m/r\rceil$ queries. A randomized algorithm using at most $q$ queries has error at least $(1-rq/2^m)/2$ on some input: draw $\sigma$ and the sign uniformly, then for each fixed random seed only the at most $rq$ tested strings on the constant transcript can cause a hit; off that set the reply sequence is sign independent. For this toy family the order of the deterministic bound is also sufficient: group candidate strings in sets of at most $r$ and put a grid point with product $+1$ for each of them into a different block of one query, choosing even parity labels $(0,0)$ for $f_0$ and odd labels $(0,1)$ for $f_1$. A hit reveals the sign in the imaginary part. The hidden string is trivial to read if the actual circuit is supplied, so this is distinctly not a classical circuit-complexity lower bound. It rules out a generic query-only strategy even when the coefficients are genuine Pauli expectations with the integrality promise.

## 4. A norm-defect lower bound for separated weak-copy compression

There is a matching order of magnitude to (2) in a simple abstract copy model. Suppose $H:[-1,1]^r\to\mathbb R^D$ is multiaffine in the $r$ scalar copy values and $\big||H|^2-1\big|\le\epsilon$ everywhere on the cube. Let $h(t)=H(t,\ldots,t)$. For $-1<t<1$, take independent signs $X_i$ of mean $t$. Multiaffinity gives $h(t)=\mathbb E_t H(X)$, and
\[
 \mathbb E_t\|H(X)-h(t)\|^2
        =\mathbb E_t\|H(X)\|^2-\|h(t)\|^2\le2\epsilon .
\]
Differentiating the finite weighted sign sum gives
\[
 h'(t)=\frac{\mathbb E_t[(H(X)-h(t))\sum_i(X_i-t)]}{1-t^2}.
\]
Cauchy–Schwarz and variance $r(1-t^2)$ give $\|h'(t)\|\le\sqrt{2r\epsilon}/\sqrt{1-t^2}$. Integrating,
\[
                   \|h(1)-h(-1)\|\le\pi\sqrt{2r\epsilon}.
\]
Consequently a fixed separation of the two diagonal endpoints needs $\epsilon=\Omega(1/r)$ in this particular model, in any output dimension. Formula (1) attains its order of magnitude. The bound does not apply to more general inter-copy dependence or non-multiaffine use of the expectation values.

The Clifford computation at grid values uses [Aaronson–Gottesman stabilizer simulation](https://arxiv.org/abs/quant-ph/0406196). The echo argument above uses only a scalar matrix element and independent weak copies, not an oracle for amplitudes or a generic conditional quantum procedure. The unresolved issue is exact or approximate deterministic evaluation at the non-Clifford target using additional structure beyond the black-box grid data.

Run `python3 verify_factor_quadratic_echo.py` for exact rational checks of norm and gap estimates, the two indistinguishable query constructions, and the finite Bernoulli derivative identity.
