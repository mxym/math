# Single-time return on unweighted cubic graphs of logarithmic girth

**Theorem.** Given a finite graph by a classical Boolean neighbor circuit, a marked vertex, a nonnegative rational time bounded by a unary budget, and two rational thresholds separated by a reciprocal-unary gap, deciding whether the ordinary quantum return probability at the marked vertex is at least the upper threshold or at most the lower threshold is PromiseBQP-complete under deterministic polynomial-time **many-one reductions**. This holds even for simple connected bipartite **3-regular unweighted** graphs of order $D$ and girth at least $(\log_2 D)/16$. The experiment is a single evolution under the unweighted adjacency and an ordinary measurement of return to the same basis vertex.

The probability gap is inverse polynomial, not a fixed constant; no constrained auxiliary state or controlled-evolution readout is required. This combines exact regularity with logarithmic girth for ordinary unweighted dynamics. The [high-girth leaf result](./FactorHighGirthLeafSingleTime.md) obtained even greater girth at degree at most three, which is possible because its graphs were not regular. The [logarithmic-girth weighted inverse result](./FactorHighGirthBoundedInverse.md) had exact regularity but a different matrix problem. Neither a simulation algorithm nor a separation for the total classes P and BQP is inferred.

## 1. Two binary trees can be welded explicitly with logarithmic girth

For an integer $g\geq8$, put $m=4g+2$, $h=\lceil g/2\rceil$, and $r=3(m-1)+h$. Make two complete binary trees of depth $r$. For each tree, identify its leaves with pairs $(x,j)$, where $j\in\{0,\ldots,2^h-1\}$ is the low $h$ bits and $x$ is the prefix of $3(m-1)$ bits. Interpret $x$ as an element of the group
$
 K=\{X\in{\rm SL}_2(\mathbb Z/2^m\mathbb Z):X=I\bmod2\}.
$
In fact every element of $K$ is uniquely specified by its upper-left entry $a$ odd and its off-diagonal entries $b,c$ even; the remaining entry is $a^{-1}(1+bc)$. The variables $(a-1)/2,b/2,c/2$ give the stated exact number of bits. Arithmetic below is polynomial in $m,h$, including arithmetic on the whole group label. No multiplication table is constructed.

Let
$
 U=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
 V=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
 G_i=U^i V U^{-i}.
$
Join the left leaf $(x,j)$ to the two right leaves
$
 (xG_{2j},j),\qquad (xG_{2j+1},j).
$
Here products on labels are in $K$. This gives each right leaf two neighbors as well, by the inverse multiplications. These are distinct: equality of two consecutive conjugates modulo $2^m$ would imply that $U$ and $V$ commute modulo $2^m$, whereas $UV-VU$ has entries $4,-4$ on the diagonal. Both roots have degree two and all other vertices degree three. The graph is connected, and it is bipartite since the two roots may be assigned opposite colors. Its two roots are at distance $2r+1$: every root-to-root path crosses at least one weld bond, and the first and last tree paths to or from a weld each have length at least $r$. Choosing any one weld attains that bound. A single cyclic weld is not needed.

**Short-cycle exclusion.** Suppose a simple cycle of length $\ell\leq g$ uses $q$ weld edges, in cyclic order, colored $i_1,\ldots,i_q$, with each color equal to $2j+b$ at its leaf and $b\in\{0,1\}$. Since the trees themselves have no cycles, $q>0$. Between consecutive welds the cycle follows a simple tree path of length $2d_j$, possibly zero, from one leaf to the next in that tree. One has $d_j\leq\ell/2\leq h$. Consequently that segment remains in a subtree of depth $h$ with constant prefix $x$; its endpoint suffixes have equal leading $h-d_j$ bits. Writing $\Delta_j=i_{j+1}-i_j$ cyclically,
$
 0<|\Delta_j|\leq2^{d_j+1}-1,\qquad
 \ell=q+2\sum_j d_j .
$
For the strict inequality, different suffixes give different colors, and a segment of length zero uses the two different weld edges at one leaf. A nonzero tree segment cannot return to the same leaf in a simple cycle.

Going around the cycle, the group prefix changes only at the welds. Modulo $2^m$ it therefore gives the identity word $\prod_{j=1}^q G_{i_j}^{\varepsilon_j}$, with $\varepsilon_j=1$ for left-to-right and $-1$ otherwise. Conjugate this word by $U^{-i_1}$. Over the integers the resulting matrix is
$
  V^{\varepsilon_1} U^{\Delta_1}
  V^{\varepsilon_2} U^{\Delta_2}
  \cdots
  V^{\varepsilon_q} U^{\Delta_q}.
$
It is not the identity. For an elementary proof, nonzero powers of $U$ send the cone $|x_1|<|x_2|$ strictly into $|x_1|>|x_2|$, and nonzero powers of $V$ send the latter strictly into the former. The displayed alternating word can be conjugated by a power of $U$ chosen so that it begins and ends with nonzero powers of $U$; it then sends the first cone into the other. This is the usual free-group ping-pong argument. Use this extra conjugation only to prove nonidentity, not for the size estimate.

Crucially the integer bound measures **tree-path lengths**, not the largest color. For the maximum absolute row-sum norm, $\|V^{\pm1}\|_\infty=3$ and $\|U^{\Delta_j}\|_\infty=1+2|\Delta_j|<2^{d_j+2}$. Thus the norm of the displayed matrix is at most $2^{4q+\sum d_j}\leq 2^{4\ell}$. A nonzero difference of an entry from the identity has magnitude at most $2^{4g}+1<2^m$, so the matrix cannot be the identity modulo $2^m$. This contradiction proves girth $>g$. Bounding each original conjugate by the largest color instead would be too costly to obtain this girth scale.

### The exact rooted quotient

On each tree take the normalized uniform vector at each depth. These $2r+2$ vectors span an invariant subspace: every non-root/non-leaf has the same up/down incidence, and every leaf has exactly two weld edges ending at the other leaf layer. The matrix $F_r$ on this subspace is a single path with $2r+2$ sites and weights
$
   \underbrace{\sqrt2,\ldots,\sqrt2}_{r},
   \quad 2,\quad
   \underbrace{\sqrt2,\ldots,\sqrt2}_{r}.
$
The weights are only quotient coordinates; every physical edge is unweighted. Both roots are singleton layer vectors in this subspace. All other eigenvectors of the welded cap are irrelevant to any walk initiated at its roots or injected there.

## 2. An unweighted cubic substitution and its central inverse map

Start with the simple connected bipartite cubic graph of the [constant-gap clock](./FactorConstantGapCubicVertexReturn.md), with old order $N$, adjacency $A$ and marked vertex $v$. Choose $g=\max(8,\lceil\log_2 N\rceil)$. Replace every old edge by a fresh two-root cap from Section 1, connecting its two roots to the old endpoints. This is again connected, simple, bipartite and exactly cubic. Any cycle meeting an attachment must cross a complete cap from one root to the other, because it cannot use the same attachment twice. It has length at least $2r+3>g$; cycles inside a cap also have length $>g$. The new order is
$
   D=N(1+3(2^{r+2}-2)/2).
$
Since $r=12g+3+\lceil g/2\rceil$, one has $\log_2 D\leq \log_2 N+r+3\leq16g$. Retain the old $v$ as the marked new vertex.

The succinct routine addresses the two binary trees by depth/prefix (or a binary heap index), and evaluates a weld incidence by the explicit modular multiplication. The edge-copy index can be the even endpoint of an old edge plus its port, since every old vertex has degree three and the old bipartition is explicit by clock parity including hub blocks. The original shape gives contiguous block counts for both old colors. Reciprocal ports use at most three old neighbor calls. All address, inverse-matrix and welding calculations therefore use polynomial bits; the exponentially large cap is **not** enumerated.

Starting from an old vertex confines the walk to the old sites and the radial invariant subspaces of every cap. Write $H$ for the adjacency compressed to this invariant subspace, with original physical return amplitude unchanged. In the old/interior split it has block form $\bigl(\begin{smallmatrix}0&E\\E^{\mathsf T}&F\end{smallmatrix}\bigr)$ with $F=F_r^\oplus$, and $\|H\|\leq3$ by compression. Reflection of the path $F_r$ makes its two endpoint diagonal resolvent entries equal, regardless of any lack of a physical swap automorphism. Write $r_d(\lambda),r_o(\lambda)$ for the diagonal and cross endpoint entries of $(\lambda I-F_r)^{-1}$. Then the old-site Schur matrix is
$
 S(\lambda)=(\lambda-3r_d(\lambda))I-r_o(\lambda)A .
$

**The central interval.** $F_r$ is invertible. Splitting even and odd path positions gives an invertible scaled bidiagonal block. Its inverse entries are signed alternating products of path-edge weights, with one more factor in the denominator than the numerator. All weights are $\sqrt2$ except one $2$, so every inverse entry has magnitude at most one. Thus $\|F_r^{-1}\|\leq r+1$, by the Frobenius bound on that $(r+1)$-square block. The two endpoint parities are opposite, $r_d(0)=0$, and the endpoint inverse entry satisfies $1/2\leq |r_o(0)|\leq1$: the all-$\sqrt2$ magnitude $1/\sqrt2$ is multiplied or divided by $\sqrt2$ according to the parity of the exceptional bond. The cofactor at the two endpoints of the tridiagonal matrix is the constant nonzero product of all the edge weights. Consequently $r_o(\lambda)$ has constant sign throughout the central pole-free gap; there its magnitude is at least $|r_o(0)|$, since the determinant modulus is a product of the factors $\lambda_j^2-\lambda^2$ for the positive eigenvalues $\lambda_j$ of the bipartite even-sized path.

Use the old clock's half-length $k$ and put
$
   \eta=\min\{1/(160k),\,1/(4(r+1))\}.
$
For every $a\in[-\eta,\eta]$, the scalar $s_a(\lambda)=\lambda-3r_d(\lambda)-a r_o(\lambda)$ has a unique zero $\lambda_a$ in $[-\eta,\eta]$. To see this, $3r_d+a r_o$ is the sum of the resolvents at the normalized symmetric/antisymmetric endpoint vectors with coefficients $(3+a)/2,(3-a)/2$. Both are nonnegative, and the derivative of a resolvent is minus its square. Hence $s'_a\geq1$; together with $|s_a(0)|=|a r_o(0)|\leq\eta$ this proves the claim. More generally this derivative bound holds for every $a\in[-3,3]$ anywhere in the central gap.

The roots are strictly monotone in $a$, of the sign of $r_o$, and the inverse
$
 a(\lambda)=(\lambda-3r_d(\lambda))/r_o(\lambda)
$
maps the interval $I$ between $\lambda_{-\eta},\lambda_\eta$ bijectively onto $[-\eta,\eta]$. Write $W(\lambda)=s'_{a(\lambda)}(\lambda)$, taking the prime at fixed $a$. There is a known polynomial Lipschitz bound: use $B=2(r+1)$ for the resolvent norm, $W_0=1+6B^2$ for $W$, $L_a=2W_0$ for $|a'|=|W/r_o|$, and $L_W=12B^3+L_a B^2$ for $|W'|$, using the first and second resolvent derivative bounds $B^2,2B^3$. These estimates also cover the endpoints of $I$.

## 3. A compact spectral filter with a fixed nonzero clock signal

Let $w(a)=\max(0,1-|a|/\eta)$. On $[-8,8]$ define
$
  \Phi(\lambda)=w(a(\lambda))W(\lambda)\quad(\lambda\in I),
$
and zero elsewhere; extend periodically with period 16. It is continuous because $w$ vanishes at both ends. Its sup norm and Lipschitz constant are bounded by $C_0=1+W_0+L_a W_0/\eta+L_W$, a known polynomial in the source parameters. The numerical interval endpoints will not be needed by the reduction.

For an old normalized eigenvector $x$ at $a\in[-\eta,\eta]$, the vector with old component $x$ and new component $(\lambda_a I-F)^{-1}E^{\mathsf T}x$ is an eigenvector at $\lambda_a$ of the compressed $H$. Its squared norm is $s'_a(\lambda_a)$ by differentiation of the Schur matrix. The lift is complete for eigenvalues in $I$, because the cap interior is invertible throughout $I$ and $r_o$ is nonzero. Eigenvectors with common root have Gram form $S'(\lambda)$, scalar on the corresponding old eigenspace; those at distinct roots are orthogonal. Thus the spectral measure at $v$ has the exact comparison
$
     \langle v,\Phi(H)v\rangle=\langle v,w(A)v\rangle .
$
In particular no approximation to the full physical weld spectrum near zero is required. The claim only concerns the invariant subspace seen from $v$.

For the old clock, write $q=(1+p)/2$ with unknown amplified circuit acceptance $p$, and $\sigma\in\{\pm1\}$ the selectable phase on the central edge block. The old diagonal for any real scalar filter is affine in $\sigma q$. Its slope for $w$ is the average of the signed scalar-clock endpoint transfer entries for $w(J_\chi)$, divided by two (the signed sheet share). This is the [old clock](./FactorConstantGapCubicVertexReturn.md)'s same mirror-fold, sheet and nine-character calculation, expressed by functional calculus. All scalar clock shapes are independent of the central sign and of the unknown $p$.

In the four character sectors without a leaf at the source, all nonzero eigenvalues are at distance at least $1/(80k)$ from zero by the clock's bidiagonal bound, including the two sectors with leaves only at odd clock sites. Thus $w(J_\chi)$ is exactly its zero projection. The four zero-transfer entries have the same sign by the old endpoint inverse cofactor formula. In the two undeformed sectors the absolute transfer exceeds $1/6$ each. In each of the other five sectors there is a weight-$\sqrt3$ leaf at both source and far endpoint. Replace each endpoint vector with $J_\chi|\text{leaf}\rangle/\sqrt3$; the transfer for $w$ then has magnitude at most $\|J_\chi w(J_\chi)J_\chi\|/3\leq\eta^2/3$, even if low nonzero eigenvalues exist there. The slope for $w(A)$, and hence for $\Phi(H)$, therefore has absolute value at least $1/54-5\eta^2/54>1/80$. The two ends $q=\pm1$ are actual reference graphs by taking the end-test sign constantly positive/negative and $\sigma=+1$; the readout wire is still in its $+1$ flip eigenstate. They have the same graph shape, cap choice and filter.

## 4. Full-spectrum coefficients and a single queried time

From the actual references, write the full return amplitude as $u(\tau)=\alpha(\tau)+\sigma q\beta(\tau)$. To compute it without any quantum query, use the formal moment series. Let $d(z),o(z)$ be the endpoint diagonal and cross entries of $(I-zF_r)^{-1}$; then
$
 \langle v,(I-zH)^{-1}v\rangle
   =\gamma^{-1}\sum_{j\geq0}(\delta/\gamma)^j (A^j)_{vv},
 \qquad \gamma=1-3z^2d(z),\qquad \delta=z^2o(z).
$
This is an exact formal Schur identity, with $\gamma(0)=1,\delta(0)=0$; there are no spectral-pole exceptions. The cubic clock's scalar blocks compute each old diagonal moment's affine coefficients with exact arithmetic, as in the [two-port moment result](./FactorHighGirthLeafSingleTime.md). Here the explicit radial path size is polynomial, so all truncated cap and composite series can be computed in the same way, in $\mathbb Q(\sqrt2,\sqrt3)$ with bit lengths polynomial in the truncation order and input size. This follows also by bounding moment coefficient magnitudes in all four field embeddings by a fixed constant to the order, then using the common dyadic/character denominators; formal inverses have constant term one and polynomial bit growth through a finite order. Norm at most three on the two actual reference graphs bounds the Taylor coefficients of $\alpha,\beta$ before factorial scaling by $3^j$, and their time Lipschitz constants by three. At polynomially bounded rational time $\tau$, retaining $O(1+|\tau|+\log(1/\epsilon))$ moments and summing the Taylor terms in the fixed field gives deterministic polynomial bit-time to error $\epsilon$. All these computations are independent of $p$.

As in the earlier one-time proof, Fourier analysis merely certifies the existence of a good time; it is not a filter run in the experiment. For the period-16 Lipschitz $\Phi$ its Fourier coefficients $c_j$ satisfy
$
 |c_0|\leq C_0,\qquad \sum_{j\ne0}j^2|c_j|^2\leq(8/\pi)^2 C_0^2 .
$
This is Parseval for the weak derivative. Cauchy–Schwarz now gives total $\ell^1$ at most $8C_0$ and tail beyond $|j|>K$ at most $4C_0/\sqrt K$. Absolute convergence gives the original continuous function. For $K=\lceil(10^5 C_0)^2\rceil$, the slope bound from Section 3 shows
$
   \left|\sum_{|j|\leq K}c_j\beta(\pi j/8)\right|
       \geq 1/80-4C_0/\sqrt K>1/100 .
$
These coefficients need not be computed. Choose among $j=0,\ldots,K$ as $\beta$ is real even by bipartiteness. At least one has magnitude $\geq1/(800C_0)$. Approximate the times by rationals within $1/(10^5 C_0)$; estimate all signed values within $1/(2\cdot10^4 C_0)$; choose the estimate of largest magnitude. Lipschitz and the two estimates lost in selecting this maximum give true magnitude $\geq1/(1000 C_0)$, with known sign.

For the selected time estimate $\alpha$ within $1/(10^4 C_0)$. Choose $\sigma$ making $\sigma\beta$ have the sign of the estimate (either sign if the estimate is zero). If that sign is wrong, $\sigma\beta\alpha\geq-\beta^2/4$, by the stated errors. The physical amplitude is real and its probability is $(\alpha+\sigma q\beta)^2$, whose derivative on $q\in[1/2,1]$ is at least $\beta^2/2$. Distinguishing $q\leq2/3$ from $q\geq5/6$ has probability separation at least $1/(12\cdot10^6 C_0^2)$ before threshold rounding. Take the lower threshold rounded above the value at $2/3$ and the upper threshold rounded below the value at $5/6$, each within $1/(10^9 C_0^2)$; the gap still exceeds $1/(10^8 C_0^2)$. Time and precision budgets are polynomially bounded and can be written in unary. This is one deterministically chosen graph and one time, not several experiments combined. PromiseBQP membership for the supplied problem is sparse Hamiltonian simulation with this unary time bound, followed by ordinary vertex measurements and bounded-error sampling to inverse-unary precision. A deterministic polynomial solver for all these promised instances would imply $P=BQP$ for total languages.

## Replay and literature

Run `python3 verify_factor_log_girth_cubic_single_return.py` in normal mode. It checks exact short-loop exclusion by explicit local searches on modest modular labels, the per-depth quotient against small actual welded graphs, exact endpoint continuants and slope/weight bounds, full physical walk counts versus the compressed Schur recurrence, and the explicit time/threshold constants. These are finite cross-checks of the constructions; the size, girth and error statements are proved above.

The welded-tree column subspace is classical in [Childs–Cleve–Deotto–Farhi–Gutmann–Spielman](https://arxiv.org/abs/quant-ph/0209131), which uses a random cyclic weld and a query problem. We do not claim novelty for this subspace or any oracle speedup for the explicit labels. The new role here is a deterministic weld whose modular word length is charged to the *physical* tree-path lengths, making a polynomial-size radial chain available even when the physical cubic graph has logarithmic girth. Integral free generators and their modular no-short-word bounds are standard in Cayley constructions; see [Arzhantseva–Biswas](https://arxiv.org/abs/1803.09229), which treats different explicit high-girth Cayley graphs. The readout is also distinct from [Childs' scattering universality](https://arxiv.org/abs/0806.1972), [Janzing–Wocjan's classical mixing contrasts](https://arxiv.org/abs/quant-ph/0610235) and the general [sparse time-evolution entry problem](https://arxiv.org/html/2410.13937v2). No publication priority is asserted.
