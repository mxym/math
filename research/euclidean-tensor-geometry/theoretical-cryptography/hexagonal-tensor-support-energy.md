# The first support–energy gap for a half-rank-plus-one tensor of hexagonal root lattices

A generalized Hamming weight is a universal lower bound for the squared norm of an integral tensor of prescribed flattening rank, measured in units of the coefficient lattice minimum. The bound is attained for the totally unimodular models in [the companion note](unimodular-tensor-integral-filtration.md). It is not universally attained for tensor powers of the hexagonal root lattice. Here the first separation in one specified rank family is exact.

Let $A=\{(x_0,x_1,x_2)\in\mathbb Z^3:\sum x_i=0\}$ with the ordinary Euclidean metric, and put $V_m=(A_{\mathbb R})^{\otimes m}\subset\mathbb R^{3^m}$. Write $d_m(r)$ for the least support size of an $r$-dimensional subspace of $V_m$. For any nonzero Euclidean lattice $L$ and any $X\in A^{\otimes m}\otimes L$, its rank means the flattening rank against $L$ (not a many-way CP rank). Equivalently it is the real span dimension of its $L$-valued coordinate entries. Let $E_m(r)$ be the infimum, over all such $L,X$ of rank exactly $r$, of $\|X\|^2/\lambda_1(L)^2$.

**Theorem.** For $m\ge2$ and $r=2^{m-1}+1$,
$$
d_m(r)=2\cdot 3^{m-1}+2^{m-1},\qquad
E_m(r)=d_m(r)\ \ (m\le5),\qquad
E_6(33)=519=d_6(33)+1,
$$
and $E_m(r)\ge d_m(r)+1$ for every $m\ge6$. In fact every rank-$r$ tensor with exactly $d_m(r)$ nonzero entries satisfies, for $m\ge6$ and $h=2^{m-1}$,
$$
\frac{\|X\|^2}{\lambda_1(L)^2}-d_m(r)\ \ge\ \frac{2}{h}\left(3+\frac{h^2}{4}-3^{m-1}\right).
\tag{1}
$$
Each displayed equality in the theorem is attained for an explicit positive definite coefficient lattice of rank $r$. No exact claim for $E_m(2^{m-1}+1)$ with $m\ge7$, or for other non-power-of-two ranks, is made here.

Replay: `python3 verify_hexagonal_tensor_support_energy.py` (Python 3.10 or newer, standard library only).

## 1. Slicing the support hierarchy and extracting its equality cases

The scalar array model consists of the real arrays with every coordinate-line sum zero. The same description works over the additive group of $L$: the entries where every index is 0 or 1 determine an array by the line sums, and the integral root-basis tensors obtained from $e_0-e_2$ and $e_1-e_2$ give precisely all these arrays. For an $L$-valued array $X$, take the image of $(\mathbb RL)^*$ under contraction with $X$. Its support is exactly that of $X$ and its dimension is the specified rank. Thus $E_m(r)\ge d_m(r)$.

For $u>0$ put $F_u(n)=\sum_{i=0}^{n-1}u^{\operatorname{pop}(i)}$, where $\operatorname{pop}$ counts binary 1s, and set $f=F_{1/2}$. We will use the following weighted digit inequality:
$$
F_u(a+b)\le F_u(a)+uF_u(b)\quad(a\ge b\ge0,\quad 0<u<1);
\tag{2}
$$
for $u>1$ the inequality reverses. Prove the two directions simultaneously for $u,1/u$ by induction on $a+b$. For $b=0$ equality holds. Write $a=H+c$ with $H=2^j$, $0\le c<H$, and assume $b>0$.

* If $c+b\le H$, subtract the leading-$H$ block. The assertion reduces to ordinary subadditivity of $F_u$ at $(c,b)$ (superadditivity for $u>1$). This follows from the stronger induction inequality at the smaller sum, upon ordering the two arguments. Equality here holds exactly when $c=0$.
* If $b=H+v\ge H$ (including $v=0$), subtract the complete block $F_u(2H)=(1+u)F_u(H)$; after division by $u$ the assertion and equality reduce to $(c,v)$.
* Otherwise $b<H$ and $c+b>H$. Set $A'=H-b>0$, $B'=H-c>0$. By complementing the $j$ binary digits, the required comparison is ordinary superadditivity of $F_{1/u}$ at $(A',B')$ for $u<1$ (subadditivity for $u>1$). Indeed the comparison before complementing is $F_u(b)-F_u(b-B')\ge F_u(H)-F_u(H-B')$. The complemented sum is smaller than $H$, and the stronger induction inequality makes this comparison strict.

The overlap of the first two cases at $(c,b)=(0,H)$ simply gives equality in both. These facts also prove exactly the equality information used below.

Put $d_0(0)=0,d_0(1)=1$. Every $r$-dimensional subspace $D\subset V_m$ has three slices along a chosen factor. Let their ordered image dimensions be $b\le c\le d$. Any two slices determine the third, so $b+c\ge r$. If $b\le r/2$, the weight is at least $d_{m-1}(b)+2d_{m-1}(r-b)$; if $b>r/2$, it is at least $3d_{m-1}(b)$. Consequently induction using (2) and $f(2b)=(3/2)f(b)$ gives
$$
d_m(r)=2^mf(r)\qquad(0\le r\le2^m).
\tag{3}
$$
For completeness, attain the bound with a nested chain. In a new factor first fill the lower chain tensored with a root line, then append the same lower chain tensored with a second root line independent of it. In the second stage the new line adds only one slice, since its other nonzero location was already a full slice. With $H=2^{m-1}$ this has weight $2d_{m-1}(H)+d_{m-1}(b)$ in dimension $H+b$, equal to (3). The first stage doubles the weight in each dimension. In particular $d_m(2^j)=3^j2^{m-j}$, and $d_m(2^{m-1}+1)$ is as claimed.

We need **all** extremizers, not just the chain. When a sliced $D$ attains (3), $b\le r/2$, since otherwise $f(r)<f(2b)$. Strict increase of $d_{m-1}$ forces the other two slice ranks both to be $r-b$. The map to the smallest and either other slice is an isomorphism onto their direct product; denote the image spaces by $P,Q$ in the same copy of $V_{m-1}$. The third image is $P+Q$, of dimension $r-b$, so $P\subset Q$. Both slice images are individually extremal, and up to arranging positions the full array space is
$$
D=Q\otimes\mathbb R(e_1-e_2)\;\oplus\;P\otimes\mathbb R(e_0-e_2).
\tag{4}
$$

* At rank $2^j$, the equality cases of (2) give only $b=0$ or $b=2^{j-1}$ (when $j=0$, only $b=0$). In the second case $P=Q$. Induction in (4) shows that every extremizer is full in $j$ factors and a root line in each other factor. For the intermediate splits $0<b<2^{j-1}$, use the first case of (2) with $H=2^{j-1}$ and $c+b=H$.
* At rank $r=2^{m-1}+1$, the allowed values are just $b=1$ and $b=2^{m-2}$, coinciding when $m=2$. In fact $b=0$ is infeasible, since $r>\dim V_{m-1}$; for $1<b<2^{m-2}$, use the strict third case of (2) with $H=2^{m-2}$ and $c+b=H+1$. The two listed possibilities give equality by the first and second cases, respectively.

It follows by induction that every half-rank-plus-one extremizer has, after permuting factors and coordinate labels, the form
$$
D=(V_{m-1}\otimes\mathbb R(e_1-e_2))\;\oplus\;(\mathbb R u\otimes\mathbb R(e_0-e_2)),
\qquad u=(e_0-e_1)^{\otimes(m-1)}.
\tag{5}
$$
Indeed if $b=1$ then $Q=V_{m-1}$ and $P$ is an extremal rank-one product. For the alternative $b=2^{m-2}>1$, induction gives (5) for $Q\subset V_{m-1}$, with one exceptional factor there. If $m\ge4$, in that factor its smallest slice rank is 1. An extremal power-of-two $P$ that is full in the exceptional factor would project to dimension $2^{m-3}>1$, impossible. Thus it is full everywhere else, and must use the same exceptional root line, since any other line has that large a nonzero projection on the rank-one slice. Combining its full component across the new factor in (4) gives (5), and the additional product has a root line in the new factor. When $m=3$, $Q$ has dimension three in $V_2$ and one missing coordinate, so is the kernel of evaluation there. A rank-two extremizer $P\subset Q$ is full in one factor and a root line in the other, necessarily vanishing at the corresponding missing position. In this orientation $Q$ is $P$ plus a product of the other root line with the line vanishing at the missing position in the full factor. Thus the same combination in (4) works. This proves (5) in all cases.

## 2. The integral half-sums force extra squared norm

Normalize $\lambda_1(L)=1$ and put $s=m-1$, $h=2^s$. If the support exceeds the minimum, the required unit separation follows just by counting entries. Otherwise (5) says the three slices have the form
$$
(u_jv,\ X_j,\ -X_j-u_jv)_{j\in\{0,1,2\}^s},
$$
where $v\in L$ is nonzero, $X_j\in L$ span a space of dimension $h$ and have line sums zero, and $v$ is independent of their span. The independence follows from flattening rank $h+1$. Here $u_j=\pm1$ on $J=\{0,1\}^s$, with sign the parity of the number of 1s, and is zero elsewhere. The second and third slices are everywhere nonzero by (5).

Let
$$
x=\sum_{j\in J}(\|X_j\|^2-1),\quad
y=\sum_{j\in J}(\|X_j+u_jv\|^2-1),\quad
z=2\sum_{j\notin J}(\|X_j\|^2-1),\quad
d=\|v\|^2-1.
$$
All are nonnegative and the total excess is $\epsilon=x+y+z+hd$. For $U=\sum_{j\in J}u_jX_j$ the one-line identity
$$
\|a-b\|^2=2\|a\|^2+2\|b\|^2-\|c\|^2\qquad(a+b+c=0)
$$
iterates in the $s$ factors, since the remaining signed-sum arrays still have line sums zero. With $\ell(j)$ the number of coordinates of $j$ in $\{0,1\}$, it gives
$$
\|U\|^2=\sum_j2^{\ell(j)}(-1)^{s-\ell(j)}\|X_j\|^2
\le 3^s+hx+hz/8.
\tag{6}
$$
Indeed the coefficient is $h$ on $J$, and the largest positive coefficient outside $J$ is at most $h/4$. The coefficients sum to $3^s$. Also $2\langle U,v\rangle=y-x-h(1+d)$, by the difference of the two per-position squared norms. Hence
$$
\|U+(h/2)v\|^2\le 3^s-h^2/4+h(x+y)/2+hz/8-h^2d/4.
\tag{7}
$$

A bound from (7) alone misses an integrality constraint. Split $J$ into the two parity classes and take
$$
W_+=\sum_{u_j=1}X_j+(h/4)v,\qquad
W_-=-\sum_{u_j=-1}X_j+(h/4)v.
$$
These are both nonzero lattice vectors, by independence of $v$ and integrality of $h/4$. Their sum is the vector on the left of (7), and their difference is $\sum_{j\in J}X_j=(-1)^sX_{(2,\ldots,2)}$. If $\Delta=\|X_{(2,\ldots,2)}\|^2-1$, the parallelogram identity gives $\|W_++W_-\|^2\ge3-\Delta$. Since $\Delta\le z/2$ and $h/8+1/2\le h/2$, (7) implies (1). For $s=5$ the right side of (1) is $1$; it is greater than one for every $s>5$, since $2^{s-1}(1-4(3/4)^s)$ is positive at $s=5$ and more than doubles thereafter. This gives the uniform gap including tensors with larger support. In particular, the obstruction uses short **integer combinations** of coordinate entries, not just positive semidefiniteness.

## 3. Attaining the sharp values through six factors

Let $H_s=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}^{\otimes s}$, and put the following Euclidean squared norm on $L=\mathbb Z^h\oplus\mathbb Z$:
$$
Q(a,t)=a^TH_sa+\tau(\mathbf 1^Ta)^2-t\mathbf 1^Ta+t^2,
\qquad
\tau=0\ (1\le s\le4),\qquad \tau=1/64\ (s=5).
\tag{8}
$$
Below we establish $\lambda_1(L)=1$. Let $v=(0,1)$; in the first $h$ coordinates choose $X_j=u_j e_j$ for $j\in J$, then extend by line sums. Outside $J$ an $X_j$ is a tensor product of signed unit coordinate vectors and signed differences of the two basis vectors, with at least one difference, so its squared $H_s$-norm is one and its coordinate sum zero. On $J$, both $X_j$ and $X_j+u_jv$ have squared norm $1+\tau$ by (8). Form the three slices as above. This is an actual integral tensor of rank $h+1$ and its squared norm is $2\cdot3^s+h+2h\tau$. This attains all the claimed values.

**Exact minimum certificate.** With $\nu=(3/2)^s+h\tau$, $c=t/(2\nu)$ and $\delta=1-h/(4\nu)$, complete the square:
$$
Q(a,t)=(a-c\mathbf 1)^T H_s(a-c\mathbf 1)
      +\tau(\mathbf 1^Ta-hc)^2+\delta t^2.
\tag{9}
$$
In all five cases $\delta>0$, giving positive definiteness. To check that there is no nonzero vector of norm squared strictly below one it suffices by negation to take $t\ge0$ and $\delta t^2<1$; in these cases $c<1$. The smallest eigenvalue of $H_s$ is $2^{-s}$, so any counterexample has each $|a_i-c|<2^{s/2}<6$, hence $-5\le a_i\le6$. In (9) use the tensor triangular square expansion
$$
(a-c\mathbf1)^TH_s(a-c\mathbf1)=
\sum_{i\subseteq[s]}(3/4)^{|i|}
\left(\sum_{j\supseteq i}2^{-|j\setminus i|}(a_j-c)\right)^2.
$$
Assign coordinates in reverse binary order, prune when the subtotal already reaches $1-\delta t^2$, and test the nonnegative $\tau$ term at every leaf. The accompanying exact-rational script has no floating-point constants, external packages or input data. It rejects all nonzero candidates; $(0,1)$ has norm one. By the same construction on a full $j$-factor box, with only the coefficient form $H_j$ (no added direction), the bound at every power-of-two rank $2^j$ is also sharp for all $m$: $H_1$ is a unit-scaled copy of $A$, and induction on the zero-sum slices gives minimum one for $H_j$.

## Attribution and scope

The generalized support hierarchy is coding theory, not a new family of code weights. Wei–Yang introduced the product formula conjecture, Schaathun proved it for two chained factors, and Martínez-Pérez–Willems extended the chained formula to products of more than two factors. Here the simple digit/slice proof includes the equality case needed for Euclidean analysis:
* [Wei–Yang, *On the generalized Hamming weights of product codes* (1993)](https://doi.org/10.1109/18.259662).
* [Schaathun, *The weight hierarchy of product codes* (2000)](https://doi.org/10.1109/18.887876).
* [Schaathun–Willems, *A lower bound on the weight hierarchies of product codes* (2003)](https://doi.org/10.1016/S0166-218X(02)00449-3); [Randriambololona’s exposition, Theorem 38](https://doi.org/10.1016/j.jpaa.2018.10.006).
* [Martínez-Pérez–Willems, *On the Weight Hierarchy of Product Codes* (2004)](https://link.springer.com/article/10.1023/B%3ADESI.0000035465.76668.89).

The point of this note is the Euclidean separation, and the exact change from equality to a gap in the particular half-rank-plus-one family. The numerical values here are for the unscaled $A\subset\mathbb R^3$ and only when varying the coefficient lattice as defined above. They concern no cryptographic construction, implementation or hardness question.
