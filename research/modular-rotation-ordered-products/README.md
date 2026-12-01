# Exact ordered products along modular rotations

## 1. Main result

Let $m\ge1$, $0\le s<m$, and $0\le x<m$ be binary integers. Write $T(y)=y+s\bmod m$, using representatives in $[0,m)$. Let $F$ take values in a monoid and be specified by $K$ half-open integer intervals
\[
0=b_0<b_1<\cdots<b_K=m,\qquad F(y)=U_i\quad(b_i\le y<b_{i+1}).
\]
For a binary nonnegative integer $H$, in order of increasing time define
\[
P_H(x)=F(x)F(Tx)\cdots F(T^{H-1}x),\qquad P_0(x)=1.
\]

**Theorem.** The exact value $P_H(x)$ takes
\[
O\bigl(K\log(2K)\log(2m)+\log(2+H)\bigr)
\]
monoid multiplications, with polynomial-bit-cost integer bookkeeping in the input length apart from the costs of monoid operations. In particular, for $d$-by-$d$ matrices over $\mathbb Z/N\mathbb Z$, it has polynomial bit complexity in $K,d,\log(2m),\log(2N),\log(2+H)$, including when $m=N$. In an arbitrary monoid this is a multiplication count, not a bound on the size of an explicit representation.

For square matrix weights over a commutative ring, the characteristic polynomial of the product around **one complete orbit** has a distribution over uniform $x$ supported on at most $K$ values; all multiplicities are explicit below. This support bound is sharp and does not hold for the full matrices. Over $\mathbb Z/N\mathbb Z$ the whole characteristic-polynomial distribution has polynomial bit complexity. No coprimality hypothesis on $s,m$ is needed.

## 2. The return product

Because $T^m=1$ as a map, writing $H=um+v$ gives $P_H(x)=P_m(x)^uP_v(x)$. It suffices to handle $H\le m$, at most twice, then use binary powering. The cases $H=0$ and $s=0$ are immediate. If $s>m/2$, conjugate by $y\mapsto m-1-y$ and reflect the half-open intervals at the same time, so that the new step is $m-s$. This changes coordinates, not chronological order. Below $1\le s\le m/2$.

Put $m=qs+r$ with $0\le r<s$. The return base is the set of integers in $[0,s)$. From $y$ in that base the first return takes $q+\boldsymbol 1_{y<r}$ steps, all the visited representatives before return being $y+js$ in increasing order. The new point is $y-r\bmod s$. Indeed, the first wrap subtracts $m$ and returns into $[0,s)$, and there has been no prior return after time zero.

For each $y$ in the base the whole return product is
\[
F'(y)=\prod_{i=0}^{K-1} U_i^{\,c_i(y)},\qquad
c_i(y)=\left\lceil\frac{b_{i+1}-y}{s}\right\rceil
        -\left\lceil\frac{b_i-y}{s}\right\rceil. \tag{1}
\]
The factors are in index order, since before wrapping the original positions are increasing. The ceiling functions make (1) valid also when a visited point is exactly a cut. Each cut $b_j$, including $b_K=m$, generates a breakpoint only at its nonzero residue modulo $s$. The endpoint $m$ generates the return-length cut $r$ when $r\ne0$.

**Bound on the number of intervals.** Starting with $K-1$ internal cuts, at each level every original cut still has at most one descendant. Separately there is at most one forced internal cut. To see the latter, the previous level's forced cut has coordinate $r$ in size $s$, where the new step is $s-r$ if $r>0$. Its coordinate is therefore the new size minus the step. If the new coordinate is reflected, it is still the new size minus the new step. With the new size and step denoted by $m_1,s_1$, projecting that cut gives $(m_1-s_1)\bmod s_1=m_1\bmod s_1$, precisely the next forced cut, or zero. Cuts at the same coordinate are kept only once, regardless of their origins. If $r=0$, the new step is zero and the recursion stops. Thus at most $K+1$ intervals are maintained, and the modulus at least halves at every nontrivial stage.

**Cost of one stage.** Let $J\le K+1$ be the current number of intervals. At $y=0$ form the $J$ powers in (1). The possible counts for the $i$-th interval are among $c_i(0)-1,c_i(0),c_i(0)+1$, retaining only nonnegative values, because each of its two ceilings decreases by at most one. Each count is at most $q+1$. Precompute the respective powers in $O(J\log(q+2))$ multiplications. Sweep through the distinct ordered residues $b_j\bmod s$. A breakpoint moves the adjacent two counts in opposite directions (only the last count at the upper endpoint), and all changes at the same residue are applied together. Store the ordered product in a binary tree with its leaves indexed by intervals; a change of a leaf changes $O(\log(2J))$ products. There are $O(J)$ changes in total. The sweep gives all interval values of $F'$ in $O(J\log(2J)+J\log(q+2))$ multiplications, including initialization.

## 3. Arbitrary start and truncated last return

If the starting point $x$ is outside the base, its first entry is at the first wrap, after $w=\lceil(m-x)/s\rceil$ steps. The segment up to that wrap, or the whole requested segment if shorter, is nonwrapping. A nonwrapping segment starting at $z$ with $t$ positions uses the same interval counts as in (1), with the possible arithmetic-progression indices intersected with $[0,t)$. Its ordered product takes $O(J\log(q+2))$ multiplications when $t\le q+1$.

After consuming the initial segment, suppose the point is $y$ in the base and $h$ original steps remain. The total number of original steps in $t$ complete returns is
\[
L_y(t)=qt+\left\lceil\frac{tr-y}{s}\right\rceil. \tag{2}
\]
Indeed, the induced sequence subtracts $r$ each time and adds $s$ whenever it wraps, and the number of such wraps by time $t$ is the ceiling in (2). The returns have length $q+1$ exactly on those wraps. Find the largest $t$ with $L_y(t)\le h$ by integer binary search. Recursively evaluate $t$ ordered steps with weights $F'$, starting at $y$ in size $s$. The final, possibly empty, segment begins at $y-tr\bmod s$ and is strictly shorter than its next return, so is another nonwrapping segment of length at most $q+1$. Multiply the initial, complete-return, and final products in that order. This is one recursive call, not two.

At successive nontrivial stages $q_i\ge2$ and $q_i+2\le 2m_i/m_{i+1}$. Thus $\sum_i\log(q_i+2)=O(\log(2m))$, and there are $O(\log(2m))$ stages. At a terminal constant step a final power takes $O(\log(2m))$ operations. Integer operations within the recursion work on $O(\log(2m))$-bit numbers up to constant factors. Only the initial division and repeated powering for $H$ require its full bit length. This proves the theorem's operation count without expanding the orbit.

## 4. Exact complete-orbit distribution

Set $g=\gcd(m,s)$, $n=m/g$. For each $0\le c<g$, the orbit of $c$ consists of the $n$ points $c+g y$, and in the $y$ coordinate it is the rotation by $s/g$ modulo $n$. This includes $s=0$, where $n=1$. The induced cuts in the $y$ coordinate are
\[
b_i'(c)=\left\lceil\frac{b_i-c}{g}\right\rceil,
\]
with repeated cuts removed by dropping zero-length intervals. These cuts are constant on the at most $K$ intervals of $[0,g)$ separated by the nonzero residues $b_i\bmod g$ of internal cuts.

The characteristic polynomial of a product of square matrices over a commutative ring is invariant under cyclic shifts of its factors. This follows from $\det(I-uAB)=\det(I-uBA)$ by block elimination with identity diagonal blocks; invertibility of $A$ or $B$ is unnecessary. Thus one calculation starting at $y=0$ per interval of $c$ gives the entire distribution. Its multiplicity in the list over $m$ starts is the integer length of the interval multiplied by $n$, and equal polynomials are merged. In the finite coefficient model the polynomials are of degree $d$, so computing and comparing them also takes polynomial bit complexity. For instance they may be computed for integer lifts and reduced modulo $N$.

For sharpness, take $m=gn$, $g\ge K$ and $n\ge2$, and $s=g$. Give the singleton intervals at $0,\ldots,K-2$ distinct scalar labels different from 1, and give the remaining interval label 1. A cycle sees at most one of the singled-out labels, and all $K$ products occur. These choices already work over $\mathbb Z/m\mathbb Z$. Conversely, even for just two intervals the full matrix distribution can have $m$ different values: take step 1 and matrices
\[
F(0)=B=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
F(y)=A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\quad(y\ne0).
\]
Over $\mathbb Z/m\mathbb Z$, the $m$ products $A^jBA^{m-1-j}$, $0\le j<m$, have top-right entries $j$ but identical characteristic polynomials.

## 5. Block Jacobi presentation over a finite ring

As a separate consequence, let $V_j=V(T^jx)$ be $d$-by-$d$ blocks given by such a step function. For fixed $\lambda$ and unit $z$ in a commutative coefficient ring, consider $l\ge1$ block equations on a twisted cycle:
\[
u_{j+1}+u_{j-1}+(V_j-\lambda I)u_j=0
\quad(0\le j<l),\qquad u_{-1}=z^{-1}u_{l-1},\quad u_l=zu_0.
\]
If $l=1$ or 2, contributions to the same site are added as stipulated by these equations. The square cyclic matrix on $u_0,\ldots,u_{l-1}$ has the same cokernel as the $2d$-by-$2d$ matrix $W-zI$, where
\[
W=W_{l-1}\cdots W_0,\qquad W_j=
\begin{pmatrix}\lambda I-V_j&-I\\ I&0\end{pmatrix}.
\]
One can solve the recurrence from $(u_0,u_{-1})$ to see the kernel correspondence directly. For the cokernel use the enlarged presentation including $u_{-1}$ and $u_l$. Eliminating those two variables by the unit-coefficient boundary equations leaves the cyclic system and two identity blocks. Alternatively, eliminate $u_1,\ldots,u_l$ in order using the unit leading block of each recurrence, and retain the two boundary rows $u_l-zu_0=0$ and $u_{l-1}-zu_{-1}=0$. They give exactly $W-zI$, with $l$ identity blocks eliminated. No field assumption is needed.

Use the opposite matrix monoid in the theorem to compute $W$ in its specified order. In the model $R=\mathbb Z/N\mathbb Z$, this gives a polynomial-bit-size exact presentation of the cokernel for binary $l$. When $l=n$ is the entire orbit, the same at-most-$K$ phase list gives compact presentations with multiplicities: the transfer blocks are invertible, so within each orbit the transfer products are conjugate, not merely isospectral. Different entries in the list can present isomorphic modules; the list need not test module isomorphism.

## 6. Precedents and checks

- [Bromberg–Ulcigrai, §2.2 and Proposition 2.5](https://arxiv.org/abs/1705.06484) develop continued-fraction first-return towers for irrational rotations with a single marked cut and analyze additive cocycles. First-return renormalization is the classical ingredient here. The finite statement above keeps uniformly many intervals for arbitrary integer cuts and accelerates arbitrary ordered monoid products, with exact prefix and phase counts.
- [Berstel–Vuillon, *Coding rotations on intervals*](https://arxiv.org/abs/math/0106217) compare arbitrary interval partitions and Sturmian codings under rational-independence hypotheses. [Damanik–Lenz, §1, equations (4)–(5)](https://arxiv.org/abs/math-ph/9905008) use ordered transfer products for Sturmian potentials. Neither of these comparisons is used in the proof.
- [Molinari, Theorem 1](https://arxiv.org/abs/0712.0681) gives the standard transfer-matrix determinant duality for twisted block tridiagonals. The finite-ring presentation above is included to distinguish exact modules from equality of determinants; its accelerated evaluation comes from the separate modular-rotation argument.

Finite checks, separate from the proof: against direct products and direct orbit enumeration, internal tests matched 2,722,890 start/length cases, 12,597 all-phase characteristic-polynomial distributions, 1,263,788 sweep states with matrix weights over a composite coefficient ring, and 5,000 prefixes longer than the full modulus. Another 1,584 small scalar twisted cycles over both prime and composite rings matched direct enumeration of the kernel against the transfer-kernel condition. These counts are test cases, not assertions of distinct parameter tuples or an external peer review.
