# An affine-conditioning barrier for the real paired CCZ path phase

This screen asks whether the **literal two-copy phase polynomial for one physical output** can be evaluated by a small number of affine-conditioned quadratic Gauss sums. The affine coordinates can mix time steps, copies, and wires arbitrarily. There is no graph-elimination order, Pauli rank, bit-residue test, or access to the target answer.

## The physical scalar

Let $n=3m$. After preparation of $|+\rangle^{\otimes n}$ apply $d$ diagonal CCZ banks with $H^{\otimes n}$ between consecutive banks, and read $X_t$ (equivalently measure $Z_t$ after a terminal $H_t$). Each bank is a perfect triple matching, with Boolean cubic phase $f_j$ given by the XOR of its $m$ cubic monomials. Inserting computational labels gives the exact real bias
\[
 b=2^{-nd}\sum_{(x,y):\,y_{d-1}=x_{d-1}+e_t}(-1)^{F(x,y)}, \qquad
 F(x,y)=\sum_{j=0}^{d-1}(f_j(x_j)+f_j(y_j))
 +\sum_{j=1}^{d-1}(x_{j-1}\cdot x_j+y_{j-1}\cdot y_j).
\]
All phase arithmetic is in $\mathbb F_2$. Each amplitude contributes $2^{-nd/2}$ from the all-plus input and $d-1$ full Hadamards. The $X_t$ seam shares the final label up to $e_t$. Thus the final cubic difference is only the quadratic product of the other two coordinates of the final triple of $t$; all cross-time terms are at most quadratic. On the $D=n(2d-1)$ free bits, the cubic part is exactly a sum of $g=2(d-1)m$ disjoint coordinate triples:
\[
 F(z)=\sum_{i=1}^g z_{i1}z_{i2}z_{i3}+Q(z),\qquad \deg Q\le2.
\]
A full Hadamard is used in this formula, not process noise or a postselection. The identity also applies to the even-depth alternating Fourier representation by exact conjugation at the bank boundaries.

## Exact floor for affine Gaussian leaves

For an affine subspace $u+W$ on which $F$ becomes quadratic, its direction satisfies $T(W,W,W)=0$, where the third finite difference $T$ of $F$ is the sum of triple determinants, one determinant per block. Indeed the coefficient of each product of three different variables after affine restriction is the value of $T$ on their three basis vectors; $T$ is trilinear and alternating, and offsets do not affect it.

Project $W$ off the $D-3g$ unused cubic coordinates. Its image $W'$ still has $T(W',W',W')=0$. Let $a$ be the number of blocks with nonzero projection of $W'$. Extend scalars to any finite extension of $\mathbb F_2$ with more than $a$ elements. The subspace of $W'$ with a zero projection in any particular active block is proper, so the $a$ such subspaces cannot cover the extended $W'$ by cardinality. Choose $v$ nonzero in every active block. The contraction $T(v,\cdot,\cdot)$ in the active ambient space has rank $2a$: in each three-dimensional block it is alternating rank two with radical $\langle v_i\rangle$. An isotropic subspace has dimension at most $2a$ (at most $a$ in the symplectic quotient and at most $a$ in the radical). Dimension is preserved by scalar extension. Hence $\dim W'\le 2a\le 2g$, and
\[
 \dim W\le D-g.
\]
This is sharp: fix one coordinate from each cubic triple. Therefore the least codimension of **any** affine restriction making this phase genuinely quadratic is $g$. A covering by such pieces, including the leaves of an arbitrary adaptive binary affine-query tree, needs at least $2^g$ pieces. Conditioning one bit per triple gives exactly $2^g$; each resulting quadratic signed sum is polynomial-time and has polynomial bit length in the gate-table size. This is a leaf count for the stated explicit method, not a lower bound on evaluating identical leaves collectively or on general scalar algorithms.

The result is not an artifact of keeping terminal summation variables. Instead cut before the last three banks and hold the last label of the remaining prefix fixed in **each** copy. For every choice of the two fixed boundary labels, the remaining open prefix phase has $2(d-4)m$ disjoint cubic blocks, with the labels entering only through terms of degree at most two. It has the same sharp floor using that $g$. If the two paths are treated separately, each path has half that count of cubic blocks and its own sharp bound. This says nothing about methods that evaluate the open prefix by an entirely different representation.

## A real correlation bound, not a low-bit argument

For any global quadratic $P$,
\[
 \left|\mathbb E_z(-1)^{F(z)+P(z)}\right|\le (3/4)^g .
\]
To see this, square the left side and average the signed first derivative over a uniform shift $h$. In each triple with $h_i\ne0$ the derivative is quadratic with polar rank two, and with $h_i=0$ it is zero. The derivative of $P+Q$ is affine. A quadratic signed average with polar rank $r$ has absolute value zero or $2^{-r/2}$: squaring this average kills every shift outside the polar kernel by its linear sum, and on the kernel the additive phase is a character. So the squared original average is bounded by $(1/8+(7/8)/2)^g=(9/16)^g$. The original bound is attained by $P=Q$.

For an affine subspace $S$ of codimension $k$ and any degree-two phase $P_S$ on it, extend $P_S$ to a global quadratic via affine coordinates. Its **unnormalized** guard $\mathbf 1_S$ expands as $2^{-k}$ times $2^k$ signed linear characters, so
\[
 \left|\mathbb E_z\big[(-1)^{F(z)+P_S(z)}\mathbf 1_S(z)\big]\right|
 \le (3/4)^g.
\]
In particular, a piecewise quadratic signed phase on $L$ disjoint affine pieces covering all labels can agree with $F$ on at least $1-\eta$ of labels only if $L\ge(1-2\eta)(4/3)^g$ (for $\eta<1/2$). More generally, a real linear combination of these unnormalized guarded quadratic signs which approximates $(-1)^F$ to normalized $L^2$ error $\varepsilon<1$ must have absolute coefficient sum at least $(1-\varepsilon)(4/3)^g$, by taking the inner product with $(-1)^F$.

These are phase-function bounds, **not** lower bounds on the actual bias error. The one scalar may have cancellations not preserved by pointwise approximation. Conversely, an absolute-term error certificate with mismatch fraction $\eta$ only gives $|b-\widehat b|\le 2^{1+D-nd}\eta$; it cannot use 90 percent agreement alone as a physical .05 certificate.

## Frozen schedules

The script reconstructs the original three matching banks for the $(15,16)$ and $(18,10)$ fixtures and checks the assembled phase polynomial directly. No frozen amplitude, full trajectory, or readout value is evaluated.

| Width / depth | Free bits, full phase | Full cubic blocks | Minimum full exact leaves | Full leaves for 90% phase agreement | Open paired prefix cubic blocks |
|---|---:|---:|---:|---:|---:|
| 15 / 16 | 465 | 150 | $2^{150}$ | 4,404,539,186,977,321,039 | 120 |
| 18 / 10 | 342 | 108 | $2^{108}$ | 24,915,725,680,279 | 72 |

Even after splitting the two open-prefix paths, explicit exact affine Gaussian leaves require $2^{60}$ or $2^{36}$ per path, respectively. The preflight rejects this family as a candidate to improve on the full $2^{15}$ or $2^{18}$ alternating Fourier frame without exact contraction or timing. It does not reject Gauss sums after a non-affine or other exact symbolic reformulation, signed cancellations inexpensive by another method, approximate evaluation of the one physical scalar, or deterministic simulation of BQP in general.

Run **python3 verify_factor_affine_conditioned_paths.py**. It checks 17 exact paired raw sums against independent integer state-vector evolutions on small complete schedules, all 2,841 small binary subspaces in dimensions 3 and 6 (including affine offsets and cross quadratic terms), and 72 independent random real quadratic correlations and 72 affine piecewise relative correlations.
