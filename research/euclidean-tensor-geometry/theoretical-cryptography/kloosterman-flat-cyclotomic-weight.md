# Flat rational power expansions of the Kloosterman sum at odd squarefree modulus

Let $N>1$ be odd and squarefree, put $\zeta_N=e^{2\pi i/N}$, and fix
the single-input sum
\[
                   K_N=\sum_{x\in(\mathbb Z/N\mathbb Z)^\times}
                             \zeta_N^{x+x^{-1}}.
\]
A **flat rational power expansion** means
\[
                   K_N=\sum_{t=0}^{N-1} b_t\zeta_N^t,
                       \qquad b_t\in\mathbb Q .
\]
Exponents are reduced modulo $N$ and equal powers are collected. The
powers in this dictionary are not linearly independent. We minimize
over all exact expansions, including those with negative or
unbounded rational coefficients.

**Results.** With $r=\omega(N)$, every such expansion has at least
$\varphi(N)/2^r$ nonzero coefficients. This is
$N^{1-o(1)}$ along the odd squarefree integers. Independently, the
**exact** minimum of $\sum_t |b_t|$ is $\prod_{p\mid N}(p-2)$.
For two different odd primes $p<q$, the exact minimum of the
support is
\[
       \begin{cases}
       (q+1)/2 & p=3,\\
       (p+1)(q+1)/4-1 & p=5,\\
       (p+1)(q+1)/4 & p\ge7 .
       \end{cases}
\]
There are integer expansions attaining the coefficient-weight minimum
and the stated two-prime support minima. These conclusions are
representation bounds for the specified dictionary only. They give no
lower bound for approximate evaluations, product expressions,
arithmetic circuits, other compressed formats, general running time,
or integer factorization.

## 1. Coefficient arrays and the cyclotomic kernel

For an odd prime $p$, write
\[
             c_p(u)=\#\{x\in\mathbb F_p^\times:x+x^{-1}=u\}.
\]
The equation is $x^2-ux+1=0$. The two fixed points $x=1,-1$ of
inversion give two distinct fibers of size one. Every other
nonempty fiber is an inverse pair. Consequently, for the values
$0,1,2$ the multiplicities are respectively
\[
                    \left(\frac{p-1}{2},\,2,\,\frac{p-3}{2}\right).
                                                        \tag{1}
\]
The formal coefficient array of the defining sum becomes
$C=\bigotimes_{p\mid N} c_p$ in Chinese-remainder coordinates
$(u_p)_{p\mid N}$. In fact the coefficient counts are independent
products because unit residues and the inverse map separate
coordinatewise.

For completeness, put $E_p=\mathbb Q^{\mathbb F_p}$ and let
$\mathbf 1_p$ be the all-one vector. Under the evaluation map to
$\mathbb Q(\zeta_N)$, the coordinate at $u_p$ evaluates to
$\zeta_p^{\lambda_p u_p}$ in the $p$th factor, where
$\lambda_p$ is the inverse of $N/p$ modulo $p$.
This map on $\bigotimes E_p$ factors through
$\bigotimes (E_p/\mathbb Q\mathbf 1_p)$, since each complete
prime-axis line sums to zero. The induced map is onto: every power
of $\zeta_N$ is a product of its local factors. The dimensions
of the source and target of this induced map are both
$\prod_{p\mid N}(p-1)=\varphi(N)$, so it is an isomorphism.
In particular, two rational coefficient arrays evaluate to the same
value if and only if their difference is a sum of arrays each
independent of at least one coordinate. This is the squarefree
rational version of the Rédei–de Bruijn–Schoenberg kernel theorem;
see Lam and Leung, Theorem 2.2 and its tensor proof.

## 2. A near-linear support bound and an exact coefficient weight

In each $p$ coordinate choose $(p-1)/2$ disjoint pairs, each with
one zero value of $c_p$ and one positive value. This is possible
by (1). The Cartesian products of one pair in each coordinate
give $\prod_{p\mid N}(p-1)/2^r$ disjoint boxes, each with two points
in every coordinate. On any such box take the alternating sum
over its vertices. It annihilates every array independent of one
coordinate. Applied to $C$ it is, up to sign, the product of
the nonzero local differences across the chosen pairs. Hence the
same alternating sum is nonzero for every representing array:
at least one vertex of every one of the disjoint boxes must have
a nonzero coefficient.

For the asymptotic, this lower bound is at least $N3^{-r}$, since
$(p-1)/(2p)\ge1/3$ for odd primes. The product of $r$ distinct
primes is at least $r!$, giving $r=O(\log N/\log\log N)$.
For comparison, shifting each $c_p$ by its most frequent value gives
a representing tensor with support at most
$\prod_{p\mid N} s_p$, where $s_3=1$ and $s_p=(p+1)/2$
for $p\ge5$. This upper construction is not always optimal at
composite modulus.

The exact coefficient-weight bound uses a different certificate.
For each $p$, take $\lambda'_p=-1$ on $c_p=0$, $+1$ on $c_p=2$,
and $+1$ on just one of the two sites with $c_p=1$ (zero on
the other). Its coordinate sum is zero by (1), and
\[
      \langle \lambda'_p,c_p\rangle
      =\langle \lambda'_p,c_p-1\rangle=p-2,\qquad
      \|\lambda'_p\|_\infty=1 .
\]
The tensor $\bigotimes_{p\mid N}\lambda'_p$ annihilates the kernel
in Section 1 and has entries of absolute value at most one.
Its pairing with any representing array is therefore
$\prod_{p\mid N}(p-2)$ and cannot exceed $\sum_t|b_t|$ in absolute
value. The representing tensor $\bigotimes_{p\mid N}(c_p-1)$
attains that bound, with integer coefficients in $\{-1,0,1\}$.
Coefficient weight and number of nonzero coefficients are distinct
objectives.

## 3. Exact support at a two-prime modulus

Let $N=pq$ with $p<q$. Every representing matrix is of the form
\[
               c_p(u)c_q(v)+\alpha_u+\beta_v
\]
for rational row and column potentials, by Section 1. With column
potentials fixed, all rows of a given $c_p$ value have the same
optimization problem for their row potential. Replacing their
potentials by one common best choice cannot increase the support.
Then the same argument applies to the columns, while the row
choices remain constant within type. Starting at a minimum (the
attainable support sizes are a nonempty finite set) proves there
is an optimum with potentials constant on value classes.

If $p=3$, take one row of type 0 and one of type 1. Their difference
is $c_q(v)$ plus a constant, so it is nonzero in at least
$(q+1)/2$ columns by (1). Every such column has a nonzero in that
row pair. Shifting the local $c_3$ by 1 and keeping $c_q$ unshifted
attains that bound.

For $p\ge5$, write $A=(p-1)/2$ and $B=(q-1)/2$. All three
types are present, and their row and column weights are
$(A,2,A-1)$ and $(B,2,B-1)$. Work on the $3$ by $3$
matrix of types. Its entry at $(i,j)$ is $ij+\alpha_i+\beta_j$.
Its zero positions define a bipartite graph. No four-cycle can
consist of zeros: the alternating difference on its rectangle is
$(i-i')(j-j')\ne0$. A nonzero position contributes its row
weight times its column weight to the full support.

If a vertex has degree three in the zero graph, say row $i$ of
weight $a_i$, each other row has at most one zero position.
The total zero weight is at most $a_i q+(p-a_i)B$, and since
$a_i\le A$, the nonzero weight is at least
$(p-A)(q-B)=(A+1)(B+1)$. The column case is symmetric.

Otherwise all zero-graph degrees are at most two. If there is a
cycle it is already a six-cycle. Otherwise the components are
paths, including isolated vertices; they can be extended, in
the complete bipartite graph on these vertices, to a six-cycle.
Indeed the numbers of paths with both endpoints on the left or
both on the right are equal, since the sides have equal total
size; joining those in pairs makes all components have opposite
endpoints. Concatenate all the resulting paths and close the
cycle. The complement of the six-cycle is a perfect matching of
three positions, all necessarily nonzero in the original
matrix. Its minimum possible weight pairs the row and column
weights in opposite sorted order (by the usual exchange
inequality).

If $A\ge3$, this minimum weight is
\[
                    2B+(A-1)(B-1)+2A=(A+1)(B+1).
\]
The unshifted coefficient tensor already attains that support.
If $A=2$ and $B\ge3$, the minimum matching weight is
$B+2(B-1)+4=3B+2$, one less than the degree-three bound.
It is attained by the potentials
$\alpha=(0,0,-2)$ and $\beta=(0,0,-2)$: the only nonzero
positions in the type matrix are $(0,2),(1,1),(2,0)$.
This completes the exact formulas with integer coefficients.

## Square moduli and earlier tools

The squarefree hypothesis cannot be removed. The classical
prime-square formula, in this special case of
[Salié's prime-power evaluation](https://doi.org/10.1007/BF01180579),
is
\[
                       K_{p^2}=p(\zeta_{p^2}^{2}+\zeta_{p^2}^{-2}).
\]
Indeed write each unit as $u+pv$ for a representative $u$ of its
nonzero residue. Expanding the inverse modulo $p^2$, the sum over
$v$ vanishes unless $u^2=1\bmod p$; using $u=1,-1$ for these
two classes gives the displayed terms. Thus even a large prime
square admits a two-term flat expansion.

The general description of rational relations was used above in its
squarefree form; its source is [Lam–Leung, *On Vanishing Sums for
Roots of Unity*, Theorem 2.2 and the proof around (2.3)](https://arxiv.org/abs/math/9511209).
The CRT identity for Kloosterman sums and prime-modulus discriminant
coefficients are also standard. For an explicit nearby reference,
see [Yang Zhang, *On the Distinction Between Kloosterman Sums and
Multiplicative Functions*, Lemmas 2.2 and 2.5](https://arxiv.org/abs/2510.10721),
the latter using the prime-modulus coefficients for distinctness.
Here those tools are used for the different optimization question
over equivalent flat expansions.

Independent finite checks covered the 512 possible zero patterns
in the type matrix, 276 different prime pairs, 42 exact polynomial
remainders modulo $\Phi_N$, and 2,760 disjoint-box alternating
tests on equivalent signed coefficient arrays. The assertions
above do not rely on that enumeration.
