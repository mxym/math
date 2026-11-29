# Exact prefix rank counts for ramified Ring-LWE forward marginals

For a given linear marginal of a forward ring experiment, a full-rank
public design makes its finite signal grid exactly uniform. At a totally
ramified prime, multiplication has one repeated-root flag, not a
diagonal CRT description. We compute the exact first moment of the
number of projective kernel directions, also after arbitrary prescribed
low-coefficient prefixes. If this computable certificate is less than
one, a simultaneous full-rank public design can be constructed
deterministically in polynomial **bit** time with no field-size
restriction. Over large fields one does not enumerate the field or
solve a general polynomial identity problem.

Everything here is about a given forward model and public data.
The matrices are not obtained from noisy observations. No unknown
label, decision oracle, attack, or key recovery is involved.

## 1. Statement

Let $F=\mathbb F_Q$ be a supplied finite field in an explicit arithmetic
representation, $d\ge1$, and $R=F[t]/(t^d)$. Let $\ell$ be a positive row
count, and let the number $k$ of input ring coordinates be fixed. Standard
Ring-LWE is $k=1$. Fix a finite, explicitly listed family of $F$-linear
maps
\[
         B^{(s)}:R^\ell\longrightarrow F^{r_s},\qquad s=1,\ldots,L .
\]
Write $B^{(s)}_i$ for its restriction to the $i$th row block. For a
public matrix $A\in R^{\ell\times k}$ define the declared grid map
\[
        H_s(A):R^k\longrightarrow F^{r_s},\qquad H_s(A)x=B^{(s)}(Ax).
                                                                        \tag{1}
\]
All inputs and outputs here are in their additive coefficient spaces;
$B^{(s)}$ need not be $R$-linear.

For each row $i$, fix an integer $0\le b_i\le d$ and prescribed
prefixes for the low $b_i$ coefficients of all its entries. The
prefix values may differ across the columns. Under the independent
public ensemble, $a_{ij}$ is independently uniform in its prescribed
coset $a^{(0)}_{ij}+t^{b_i}R$. The prefix length is common within
that row only; for $k=1$ there is no constraint on the prefix pattern.
Put
\[
       \Psi(A^{(0)},\mathbf b)
          =\mathbb E_A\sum_{s=1}^L
                     \#\mathbb P(\ker H_s(A)^*),                     \tag{2}
\]
where the star means the transpose as an $F$-linear map (any perfect
pairing on the input space gives the same dimension), and
$\mathbb P(V)$ means its one-dimensional $F$-linear subspaces.

**Theorem.**
1. The rational number (2) is exactly computable in deterministic
   polynomial bit time in the explicit data. In particular it
   bounds the probability that *any* of the declared maps fails to
   have full row rank for the independent public ensemble.
2. If (2) is less than one, a single matrix within the specified
   cosets at which **all** the maps have full row rank can be
   constructed deterministically in polynomial bit time, for each
   fixed $k$, uniformly in $Q$. This uses the exact strict threshold,
   not a fixed positive slack from one.
3. With no imposed prefixes and $\ell\ge k+1$, if the matrices
   of the declared maps themselves are drawn independently with
   uniform $F$ entries, then
   \[
      \mathbb E_B\Psi\ \le\
          \left(1+\frac{1-Q^{-k}}{Q-1}\right)
                   \sum_{s=1}^L Q^{-kd}\frac{Q^{r_s}-1}{Q-1}.       \tag{3}
   \]
   Thus (2) is a typicality certificate at an explicit codimension
   margin in that stated ensemble of **declared maps**. The formula
   in item 1, not (3), is the test for a fixed prescribed map.

The certificate is sufficient, not necessary. It is distinct from
computing the maximum symbolic or attainable rank for every possible
input.

## 2. Compute the moment from a chain of exact ranks

Use the perfect $F$-pairing on $R$ given by the coefficient of
$t^{d-1}$ in $xy$. The power basis matrix is anti-diagonal with ones,
so it is nondegenerate also in characteristic two. Multiplication
is self-adjoint for this pairing: the coefficient of $t^{d-1}$ in
$(a x)y$ is that in $x(a y)$. For a test vector
$v\in F^{r_s}$ there are computed linear maps $w_i(v)\in R$ with
\[
     v^T B^{(s)}_i(x)=[t^{d-1}]\big(w_i(v)x\big).
\]
Thus the condition $H_s(A)^*v=0$ is precisely
$\sum_i a_{ij}w_i(v)=0$ for each column $j$. We now suppress $s$.

Let $\nu(0)=d$, and let $\nu(w)$ otherwise be its first nonzero
$t$-degree. Define
\[
 h(v)=\min_i\min\{d,b_i+\nu(w_i(v))\},\qquad
 W_h=\{v:h(v)\ge h\},\qquad
 m_j(v)=\sum_i a^{(0)}_{ij} w_i(v).
\]
The $W_h$ are nested $F$-subspaces: each is given by requiring a
prefix of each $w_i(v)$ to be zero. For any given $v$, the random
part in a column has uniform distribution on its image
\[
                \sum_i t^{b_i} w_i(v)R=t^{h(v)}R .                 \tag{4}
\]
The first uniformity is just the equal-fiber property of a linear
map of finite additive groups. The second equality uses the one
chain of ideals. Columns stay independent *conditional on this
specified* $v$; no independence between different test vectors is
needed. Consequently the probability of a zero at all columns is
$Q^{-k(d-h(v))}$ if all $m_j(v)\equiv0\bmod t^{h(v)}$, and is zero
otherwise.

For integers $a,h\in[0,d]$ define the computed dimensions
\[
 e_{a,h}=\dim_F\left(W_a\cap
                  \bigcap_{j=1}^k\{v:m_j(v)=0\bmod t^hR\}\right).
\]
For each depth $h<d$, the compatible vectors of **exact** depth $h$
are counted by $Q^{e_{h,h}}-Q^{e_{h+1,h}}$. In the two terms the
compatibility modulus remains $t^h$; increasing it in the subtracted
term would be wrong. At depth $d$ zero itself is compatible and must
be removed before counting lines. Both the depth and compatibility
conditions are invariant under nonzero $F$-scaling, so the desired
contribution is exactly
\[
 \Psi_s=
    \sum_{h=0}^{d-1} Q^{-k(d-h)}
             \frac{Q^{e_{h,h}}-Q^{e_{h+1,h}}}{Q-1}
        + \frac{Q^{e_{d,d}}-1}{Q-1}.                              \tag{5}
\]
The dimensions are obtained by stacking prefix linear equations and
ordinary field row reduction. Powers of $Q$ use $O((kd+r_s)\log Q)$
bits. Summing (5) proves the exact polynomial bit evaluation. If
a map has a left kernel, it has at least one line; this immediately
gives the first moment upper probability bound in the theorem.

A useful extra feature of (5) is its positive base-$Q$ expansion.
Since $e_{h,h}\ge e_{h+1,h}$, every divided difference in (5) is a
positive sum of powers of $Q$ with unit coefficients, allowing the
empty sum. There are at most $(d+1)r_s$ such terms after including
the final term. Thus, at **any** specified prefix, if
$\Psi=\sum_s\Psi_s<1$, every remaining exponent in that expansion
is an integer at most $-1$, and
\[
                  \Psi\le \frac{T_0}{Q},\qquad
                  T_0=(d+1)\sum_s r_s.                            \tag{6}
\]
The exponents may be negative, but no cancellation or numerical
decision enters (6). This automatically supplies room in the
large-field regime without adding any hypothesis on the original
strict inequality.

## 3. Complete the public design at full bit complexity

Let $V=\sum_i(d-b_i)$ be the number of whole row layers still to fill.
At a step choose one row with unfinished prefix and expose the next
coefficient in **all** its $k$ columns at once:
$\alpha\in F^k$. The resulting prefix lengths again match by row.
If the field is numerically of polynomial size in the template,
enumerate the $Q^k$ possibilities, evaluate (5) for each, and
choose a minimizer. The average is the former conditional moment
by ordinary conditional expectation, so it never increases.

For the large-field case let
\[
                     D_0=(2d+1)\sum_s r_s .
\]
At a step, the matrices whose ranks compute all the dimensions in
(5) are affine-linear pencils in $\alpha$. The $W_a$ constraints
are fixed at the new prefix lengths; the compatible fixed means
are affine-linear in the new coefficients. For each required
matrix take **in the proof only** one nonzero minor of its maximum
rank over $F(\alpha_1,\ldots,\alpha_k)$. Rank zero contributes the
constant 1. The product of these minors is a nonzero polynomial
of total degree at most $D_0$. Every point where it is nonzero
gives the whole vector of generic ranks. This has two consequences.

* In a grid of $D_0+1$ distinct elements in each coordinate,
  there is a common generic point. This follows by iterating the
  univariate root bound, using the fact that the degree in each
  variable is at most $D_0$. Evaluate numerical ranks at this
  whole grid. Each component-maximal rank in that list is its
  generic rank, and we can find one point realizing all those
  maxima. The minors need not be computed or factored. The grid
  size is polynomial for fixed $k$.
* Over uniform $F^k$, the probability of a simultaneous generic
  rank vector is at least $1-D_0/Q$ by the ordinary total-degree
  root estimate ([Schwartz, 1980](https://doi.org/10.1145/322217.322225)).
  Since the objective is nonnegative and constant on the
  simultaneous generic-rank set, its value $g$ there is at most
  $\Psi_{\rm before}/(1-D_0/Q)$.

If $Q<4(V+1)(D_0+T_0+1)$, use the small-field enumeration at every
step. This threshold is numerically polynomial, and the exponent
$k$ is fixed. Otherwise (6) applies at the initial prefix, and
successively choosing a common generic point all $V$ times gives
a final moment at most
\[
        \frac{T_0}{Q}(1-D_0/Q)^{-V}
                      \le \frac{T_0}{Q}e^{2VD_0/Q} <1.             \tag{7}
\]
The intermediate moments need not be monotone; (7) bounds
their total possible increase. The final moment is an actual **integer** count of
kernel lines in the chosen matrices, so being less than one means
zero. This proves the constructive claim. If $V=0$ the objective
is already the required count. Zero-dimensional marginals may
always be omitted. Generating the $D_0+1$ field elements takes
polynomial bit time in any usual explicit finite-field basis.

The method is not a deterministic general symbolic determinant
test on the entire $\ell d k$-variable instance. It uses only
constant-dimensional grids (one row layer) plus the explicit
conditional moment. Neither the probability statement nor the
certificate assumes all different kernels or public columns have
independent events.

## 4. Typical declared maps, and a strict boundary

For the ensemble in item 3, fix nonzero $v$ in one declared output
dual space. Each $w_i(v)$ is independent uniform in $R$ because
each block of $B^{(s)}$ is uniform and $v$ defines a nonzero
linear functional on every column of that block. With no prefixes
$m_j=0$, and $\Pr(h(v)\ge a)=Q^{-\ell a}$ for $0\le a\le d$.
Thus
\[
 \mathbb E\,[Q^{k h(v)}]
     =1+(1-Q^{-k})\sum_{a=1}^d Q^{-(\ell-k)a}
     \le 1+\frac{1-Q^{-k}}{Q-1}.
\]
Multiply by $Q^{-kd}$, count all projective lines and sum the
marginals to obtain (3). Markov bounds the probability over the
**declared maps** of failure of the test by its displayed right
side. In particular for a fixed field it is small with a growing
codimension margin compared with $\log_Q L$. For a fixed number of
maps over a growing field it already tends to zero when all
$r_s\le kd$. Neither conclusion says anything about a prescribed
projection which is not in that declared ensemble; (5) directly
tests that case.

A simple feasible case outside the threshold is one row and one
column with $B=I$ on $R$ and no prefix. Choosing $a=1$ gives full
rank. Under the random design the exact projective moment is $d/Q$:
at each depth $h<d$ there are
$(Q^{d-h}-Q^{d-h-1})/(Q-1)$ lines and each is in the kernel with
probability $Q^{h-d}$. Thus (5) is inconclusive whenever $d\ge Q$,
including the dimension-two binary example. The theorem does not
advertise a test for maximum rank in all instances.

## 5. Ramified standard forward application

For an integer prime $p$ and $a\ge1$, with
$K=\mathbb Q(\zeta_{p^a})$ and $d=\varphi(p^a)$,
\[
 \mathcal O_K/p\mathcal O_K
      \simeq \mathbb F_p[X]/((X-1)^d)
      =\mathbb F_p[t]/(t^d),\qquad t=X-1 .
\]
This follows directly from $\Phi_{p^a}$ modulo $p$. It covers the
dyadic case as well. The same application works in any supplied
monogenic coefficient chart whose monic defining polynomial reduces
to this one repeated-root algebra (after a supplied shift).
The codifferent module in the standard dual convention can be
coordinatized as a rank-one $R$ module here using its supplied
prime-power cyclotomic generator; the chart can be composed with the
declared additive projection. Such a computation does not assume
unchanged Gaussian independence after changing basis.

At any integer modulus $p^u$, $u\ge1$, reduce a stipulated public
coefficient and linear projection modulo $p$. A matrix presentation
over $\mathbb Z/p^u\mathbb Z$ is onto an additive free target exactly
when its reduction has full row rank: one unit minor gives an
inverse on those columns, and reduction proves necessity. Thus
the probability statement transfers to independent uniform
public rows modulo $p^u$, or to rows in supplied cosets with the
same reduced ensembles. Every certified completed design modulo
$p$ also admits lifts at $p^u$ retaining this rank; if additional
higher constraints are stipulated they must allow the chosen
lifts. No claim about a modulus with other prime factors is made.

For a given integer linear projection of a response torus, if a
particular full-rank public design passes this check then the
projected finite mean for a stipulated uniform input prior is
exactly a uniform shift on the full smaller grid. The projected
noise is simply its given pushforward, independent of that grid.
This is a direct forward comparison for any provided heat or
indeed any known independent noise. A nondiagonal projected noise
need not factor. The construction gives a **deterministic witness
design** in the predeclared cosets, not a substitute for the
joint law when the public design itself must remain iid uniform.
The probability bound is the separate statement about that law.

This extends the public rank-completion toolkit in the direction
not covered by the earlier [odd, separable modal-rank criterion](./ring-lwe-forward-modal-rank-certificate.md).
That work addresses general maximal rank in a different ring
geometry; here the first-moment criterion and the exact prefix
derandomization use the one repeated-root ideal flag.
The equal-fiber argument and conditional expectations are
classical, and the related finite-module collision estimates are
already known. The new part is the exact compatible-depth
conditional rank count and the resulting no-slack, bit-polynomial
deterministic completion without enumerating a large field.
None of these statements evaluates a general noisy full-dimensional
density or supplies a Ring-LWE decision or search procedure.
They do not alter the oracle or quantum requirements of existing
worst-case reductions.

The adjacent checker uses only synthetic exact finite matrices.
It compares the conditional moment to exhaustive enumeration and
verifies completed designs in both field-size branches, including
two input columns. It is not a test on any observed data.
