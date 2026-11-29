# All-width Gaussian sampling in a nested trace geometry

The present calculation concerns the **supplied** Gaussian stock in
[Peikert--Regev--Stephens-Davidowitz, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf),
not its decision oracle or its outer quantum step. It applies to the
canonical integer and codifferent lattices of tame cyclic number fields
with nested inertia, in particular every tame cyclic field of prime-power
degree with an explicit period chart. It also applies to subfields of
prime-power cyclotomic fields. These classes are not restricted to full
cyclotomic rings. The mechanism is an exact tree of orthogonal mean
differences, combined with positive sums over integer totals modulo subtree
sizes; there is no restriction on the height or branching indices.

No unknown center, signal, scheme, or implementation is part of the
computational problem. Arbitrary ideal lattices without the specified
structure are not covered.

## 1. A general positive computation in a hierarchy

Partition $d$ coordinates by a supplied rooted balanced tree. At each
depth $j-1$ every node has $r_j\ge2$ children of equal size; the $r_j$ can
vary with depth and with the input. Let $b$ be the height, $P_0$ the
orthogonal projector onto constants, and $P_j$ the averaging projector
on the depth-$j$ leaf blocks, so $P_b=I$. Take positive rational
$\lambda_j$ with no required monotonicity. Let
\[
     Q=\lambda_0 P_0+\sum_{j=1}^b\lambda_j(P_j-P_{j-1}).              \tag{1}
\]
In the chart $\mathbb Z^d$, for a supplied rational $c$ define the exact
Gaussian normalizer
\[
               Z(c,Q)=\sum_{x\in\mathbb Z^d}e^{-\pi(x-c)^TQ(x-c)}.    \tag{2}
\]
A scalar lattice, with $b=0$, is included.

**Theorem.** For any such input and precision $P\ge1$, one can compute
$\log Z(c,Q)$ within additive $2^{-P}$ deterministically in polynomial
bit time in $d$, the input length and $P$. One can also sample from the
normalized weights in (2) within TV $2^{-P}$ in bounded classical
randomized polynomial bit time. Arbitrarily large or small positive
weights in binary notation are allowed. A supplied Gram matrix can be
checked against (1) using exact rational arithmetic: the level
eigenvalues are the corresponding projector traces divided by the
ranks, and then check positive values and the matrix identity.

The inverse metric of a matrix of form (1) has the same form with
reciprocal eigenvalues. Thus the theorem handles a given lattice with
this Gram matrix and its Euclidean dual in their respective primal
and dual coordinate bases. It is not a recognition algorithm for
finding such a basis under arbitrary unimodular changes.

## 2. Condition on a total, not on all the child residues

For a node $v$ with $n_v$ leaves put $C_v=\sum_{\ell\in v}c_\ell$.
Let $H_v(T)$ be the mass of the contrast energies inside the subtree
of $v$, at specified integer sum $T$ of its leaf coordinates. Do not
include its own mean or contrasts involving neighbors outside $v$.
At a single leaf $H_v(T)=1$ for every integer $T$. Translating every
leaf coordinate in $v$ by one proves exact periodicity
\[
                            H_v(T+n_v)=H_v(T).                       \tag{3}
\]
For a node of depth $j-1$ let its $r=r_j$ children each have $s$ leaves.
Set $a=\lambda_j/s$ and $C_i'=C_{v_i}+(T-C_v)/r$; these centers sum to
$T$. The energy of the level-$j$ contrast between the child means
is exactly $a\sum_i(S_i-C_i')^2$, where $S_i$ is the child total.
This gives
\[
 H_v(T)=\sum_{\substack{S_1,\ldots,S_r\in\mathbb Z\\\sum S_i=T}}
       \prod_i H_{v_i}(S_i\bmod s)
       \exp\!\left(-\pi a\sum_i(S_i-C_i')^2\right).                  \tag{4}
\]
In particular each child table has $s$ entries, no matter how large
its width or how far the given center has been translated.
All other terms in (1) are either deeper contrasts or the root mean.
At the root $v$ the latter contributes an independent scalar Gaussian
sum in each of the $d$ classes:
\[
      Z(c,Q)=\sum_{u=0}^{d-1} H_v(u)
        \sum_{k\in\mathbb Z}
          e^{-\pi \lambda_0 d(k+(u-C_v)/d)^2}.                      \tag{5}
\]
Sampling uses the same positive sums in reverse.

The main point in (4) is that neither enumerating all integer totals
nor enumerating all residue tuples is necessary. Choose a local
integer accuracy budget $B\ge P+100\lceil\log_2(d+2)\rceil+100$.
Set $W=1/\sqrt a$. We split according to $W^2\le s^2 B$ or
$W^2>s^2B$.

## 3. The narrow contraction: a relative tail with arbitrary periodic weights

Consider the probability distribution in (4), using the exact child
tables or **any** prescribed positive periodic weights of period $s$.
Fix a child $i$ and a value $S_i=z$, with
$D=|z-C_i'|\ge4rs$. The deviations sum to zero. There is a child $i'\ne i$
of opposite sign with magnitude at least $D/(r-1)$. Choose the first
such child and move a multiple
\[
                         u=s\left\lfloor D/(2rs)\right\rfloor
\]
from the high-deviation coordinate toward the other coordinate.
In the negative case reverse the signs of both changes. The move
keeps the total and every residue. Since $D/(4r)\le u\le D/(2r)$,
the energy at $i'$ does not increase, and the increase in weight
from child $i$ is at least $\exp(\pi aD^2/(4r))$. For fixed $i,z,i'$
this map is injective, being a fixed translation. Comparing the
image to the whole positive sum and aggregating over $i'$ shows
\[
                  \Pr(S_i=z)\le r\,e^{-\pi aD^2/(4r)}.              \tag{6}
\]
This relative bound is independent of all table magnitudes. Directly
lower bounding (4) by one test point could instead give a bad bound
depending on all the narrow directions.

In the narrow regime keep integers at distance at most
$16rsB+2$ from $\lfloor C_i'\rfloor$ at every child. Splitting the
tail exponent in (6) in half, using the centered scalar Gaussian
sum as a uniform upper bound for the residual shifted sum, and
$W\le s\sqrt B$, bounds the deleted probability by
\[
             r^2(1+\sqrt{8r}\,s\sqrt B)\,e^{-32\pi rB}<2^{-B}.       \tag{7}
\]
For example the scalar bound used here is
$\sum_{k\in\mathbb Z}e^{-q(k-c')^2}\le 1+\sqrt{\pi/q}$:
Poisson maximizes the lattice sum at the integer center, where
an integral bounds the two tails. The exponent in (7) comes from
$(16rsB)^2/(8r W^2)\ge32rB$ before multiplication by $\pi$.
Floors and the extra two positions only enlarge the kept set.

Now use the ordinary positive sum dynamic program on the offsets
$S_i-\lfloor C_i'\rfloor$, not on the absolute sizes of $S_i$.
The admissible total of offsets is fixed and has a polynomial-size
range. Store the weighted coefficients of that ordinary convolution.
This evaluates the truncated mass and, by the corresponding
backward conditional probabilities, samples the truncated tuple.
Every table size is polynomial in $d$ and $B$. No numerical bound on
$1/W$ or the encoded center is imposed.

## 4. The wide contraction: sum residues by cyclic convolution

For a fixed residue tuple $u_i\in\{0,\ldots,s-1\}$, write
$S_i=u_i+s k_i$. The necessary and sufficient residue compatibility
condition is $\sum u_i\equiv T\bmod s$. On that condition the $k_i$ have
a prescribed integer sum and have real centers
$b_i=(C_i'-u_i)/s$ whose sum is exactly that integer. Thus the inner
mass is that of a shift of
$A_{r-1}=\{k\in\mathbb Z^r:\sum k_i=0\}$ at width $W/s$, in its
ordinary Euclidean metric. The lattice has covolume $\sqrt r$.
The basis $e_i-e_r$ has all Gram--Schmidt lengths at most $\sqrt2$,
so the reversed dual basis has lengths at least $1/\sqrt2$. Successively
summing on that latter triangular basis, using the centered scalar
upper bound on each fiber, gives for $W/s\ge1$
\[
 \sum_{y\in A_{r-1}^*\setminus0} e^{-\pi(W/s)^2\|y\|^2}
       \le (1+4e^{-\pi(W/s)^2/2})^{r-1}-1.                          \tag{8}
\]
Poisson summation therefore gives the inner mass
$(W/s)^{r-1}/\sqrt r$ up to relative $2^{-B}$, uniformly over **all**
compatible residues, centers and totals in the wide regime.
The numerical choices in $B$ imply this directly from (8).

It follows that (4), with relative error at most $2^{-B}$, is
\[
 \frac{(W/s)^{r-1}}{\sqrt r}
           \sum_{\sum u_i\equiv T\bmod s}\prod_i H_{v_i}(u_i).       \tag{9}
\]
Compute (9) by iterative **cyclic convolution of length $s$**; do
not enumerate $s^r$ tuples. This is the uniform algorithm even when
the branching index grows. Sampling chooses the tuple using the
same cyclic convolution states and then samples $k$ on its prescribed
affine sum hyperplane. Given that tuple, this is just a shifted
Gaussian on $A_{r-1}$ in its wide range. Indeed sequential discrete
Gaussian draws in the above root basis, using the Gram--Schmidt
conditional centers and widths, have weight proportional to the
desired total Gaussian energy multiplied by the reciprocals of
their scalar normalizers. Each scalar width is at least
$W/(s\sqrt2)$, so its center-dependent factor differs from its
continuous Gaussian mass by $O(e^{-\pi(W/s)^2/2})$ uniformly.
Their product changes the likelihood by $O(r e^{-\pi(W/s)^2/2})$.
The normalized output is thus within $2^{-B}$ of the conditional
root-lattice Gaussian, allowing a fixed local precision guard.
This is the familiar wide-basis Gaussian calculation; the new
step here is the particular finite residue contraction (9).

There is no hidden integral constraint on centers. Periodicity (3)
lets us evaluate the table at the representative $T\bmod n_v$;
to generate at another allowed total, translate all leaves in the
sample from that representative by the corresponding common integer.
The contrast laws are unchanged by this operation.

## 5. Scalar work, rounding and stability of the tree

For clarity, the needed scalar operations at width $u$ also admit
elementary polynomial-bit implementations. Evaluate a scalar log mass
by factoring out a nearest integer term before summing a polynomial
window if $u^2\le B$; for $u^2>B$, Poisson gives the mass $u$ to relative
$O(e^{-\pi u^2})$. In the narrow case, if $m$ is a nearest integer,
the difference of squared distances at $m+j$ and $m$ is at least
$j^2-|j|$, which gives the uniform relative tail after that rescaling.
For scalar sampling the narrow branch uses the same truncated
positive weights. In the other branch, propose the bilateral
geometric law with weights $e^{-|j|/u}$ about $m$. For $u\ge1$ the
ratio of $\rho_u(m+j-c)$ to $e^{-|j|/u}$ is bounded by $e$, by completing
the square and using $|m-c|\le1/2$. The rejection coin with probability
this ratio divided by $e$ therefore gives the desired law, with
probability of acceptance bounded below by an absolute constant:
the exact Gaussian mass is bounded below by a constant times $u$
by Poisson, and the geometric normalizer is $O(u)$.
To implement the proposal, a nonnegative geometric variable can be
generated as $\lfloor-u\log V\rfloor$ for uniform $V\in(0,1)$; choose
a fair sign and reject half of the zero proposals before normalization.
The resulting proposal has the stated bilateral weights.

Capping at $O(uB)$ magnitudes deletes $O(e^{-\Omega(B)})$ of the
proposal, and distinguishes at most that many thresholds of $V$.
The uniform probability of falling within $2^{-h}$ of any of those
thresholds is $O(uB\,2^{-h})$ (and the near-zero tail can also be
deleted). Thus $h=O(B+\log(2+u))$ plus the input guard suffices to
evaluate the geometric sample without rounding ambiguity except
with negligible target error. The log coin for Gaussian rejection
is computed by rational operations and ordinary elementary
functions, clipping very negative arguments, and it can be compared
to a fresh uniform coin using absolute precision. Similar interval
comparison for any finite positive table avoids precision issues
when a cell has extremely small mass. A polynomial cap on the number
of independent trials costs another exponentially small error.
These scalar procedures apply to real widths given by rational
squares, as throughout the tree.

All tables in (4), (5), and (9) can be evaluated on the log scale.
Products add log errors, and log-sum-exp changes by at most the
maximum log perturbation of its terms. Each exact or replaced
local transition has relative error $O(2^{-B})$ before propagated
child errors. The accumulated log error at the root is at most
$O(d\,2^{-B})$ with per-operation guard for its polynomial number
of additions. When sampling, one may charge conservatively
$O(d\,2^{-B})$ per node for the conditional distribution change
from approximate child tables, in addition to local truncation,
wide-basis and finite-bit errors. A tree coupling uses at most
$d$ such nodes, so the total is below $2^{-P}$ with the stated guard
(or increasing its absolute constant).

For an explicit intermediate bit bound, a feasible integer tuple
for each constrained total can be obtained by rounding every leaf
center and adjusting one coordinate. Its energy gives a lower log
bound of magnitude at most $2^{\operatorname{poly}(\mathcal B,d)}$
for input bit length $\mathcal B$. An upper bound follows by
projecting the supplied center onto the corresponding affine
sum hyperplane and bounding the detail quadratic form there below
by its smallest positive $\lambda_j$ times the squared norm.
The Gaussian sum over the resulting integer subset is bounded
above by the corresponding product of scalar upper bounds on
$\mathbb Z^{n_v}$. Its logarithm likewise has polynomial encoded
length. Computing a scalar exponent or log of a magnitude with
that length to the required absolute precision is polynomial.
The number of states is bounded by the sum of subtree sizes, at
most $d(1+\log_2d)$, times the polynomial local windows; the wide
convolutions have length $s\le d$. Sampled totals have polynomial
binary length after the scalar tail caps. These give an actual
polynomial bit algorithm at all widths, not an arithmetic count
that hides the size of the Gaussian precision.

## 6. Tame cyclic fields with arbitrarily many conductor primes

Let a tame abelian number field $K$ have squarefree conductor $M$,
$L=\mathbb Q(\zeta_M)$, $H=\operatorname{Gal}(L/K)$, and
$G=\operatorname{Gal}(K/\mathbb Q)$. Equip $K$ with the positive
canonical inner product $\operatorname{Tr}_{K/\mathbb Q}(x\bar y)$.
For a CM field this is **not** the unmodified possibly indefinite
bilinear trace form. The squarefree conductor convention for tame
fields is standard, as in [Bolaños--Mantilla-Soler, Lemma 3.1](https://arxiv.org/pdf/1904.10080v3).

For each prime factor $p$ of $M$ the powers
$\zeta_p^u$ for $u\in(\mathbb Z/p)^\times$ form an integral basis
with Euclidean trace Gram $pI-J$. Tensoring these local bases
gives the integral basis of primitive powers in $L$:
the prime conductors are coprime, the powers generate the whole ring,
and there are exactly $\varphi(M)$ such basis elements.
The Galois group acts by permutations, hence the **integer**
fixed sublattice has the sums over $H$-orbits as a basis for
$\mathcal O_K$. These are the usual Gaussian periods.
There is no rational-to-integral index issue: in an invariant
integer vector its coefficients are exactly constant on each orbit.

For the full Gram matrix the normal characters diagonalize the
tensor action; the factor from $p$ is 1 at the trivial local
character and $p$ at any other. On $H$-invariants the characters are
exactly those of $G$. The trace from $L$ is $|H|$ times the trace
from $K$ on these vectors, and the squared norm of each orbit
indicator in the raw coefficient basis is $|H|$. These factors
cancel in the period Gram computation. Thus the eigenvalue of
the Euclidean period Gram on character $\chi$ is
\[
                   f_\chi=\prod_{p:\chi|_{I_p}\ne1}p,              \tag{10}
\]
where $I_p$ is the image of the local inertia group in $G$.
This calculation is consistent with the trace-form work:
see [Bolaños--Mantilla-Soler, §3](https://arxiv.org/pdf/1904.10080v3)
on tame cyclic prime-power degree,
and [Zhang, §§2 and 5](https://arxiv.org/pdf/2610.29876) for
conductor and parity in the more general integral trace form.
Here (10) concerns its positive conjugate-coordinate version.

Suppose the nontrivial $I_p$ are nested. Their union generates $G$
by the product description of the ambient Galois group, so the largest
is $G$ (and it is cyclic). List the distinct subgroups in decreasing
order as $G=H_0>H_1>\cdots>H_b=1$. The coordinate subgroup cosets
are a tree with equal branch sizes at each level; the projector
$P_j$ averages over the cosets of $H_j$. Its Fourier support is
the set of characters trivial on $H_j$. A detail character in
$P_j-P_{j-1}$ kills the groups $I_p\subseteq H_j$ and does not kill
the groups $I_p\supseteq H_{j-1}$. Those cases exhaust the inertia
chain, so (10) is constant on that detail space. The trivial
eigenvalue is 1. This is exactly (1). In particular for cyclic
prime-power degree all subgroups are nested, irrespective of the
number of distinct ramified rational primes. One could also
use the full cyclic subgroup chain in prime-power degree:
skipped inertia levels simply repeat eigenvalues.

The Euclidean dual of $\mathcal O_K$ is its codifferent
$\mathcal O_K^\vee$ since conjugation preserves $\mathcal O_K$.
Its Gram is the inverse Gram in the dual period basis, and the
same hierarchy applies. We therefore obtain the theorem at every
spherical width, every prescribed rational center and every
positive rational overall scale on both actual trace lattices.

The effective input distinction matters. Given the period basis
in an explicit arithmetic chart and the chain (or the cyclic
prime-power ordering), one can verify and extract (1) from the
exact Gram; the Gaussian calculation does not factor $M$ or $q$
and takes polynomial time in the **supplied** data even if $M$
is numerically huge. Given the full ambient cyclotomic basis and
an explicit subgroup, the orbit sums and chart can instead be
built in polynomial time in the ambient dimension. This is not
a claim of constructing a period basis from an arbitrary compact
description of $K$ in time polynomial in $\log M$ alone.

## 7. Natural wild examples: subfields of one prime-power conductor

Let $L=\mathbb Q(\zeta_{p^a})$ with effective conductor and $K=L^H$
a subfield of the same effective conductor. A subfield with a
smaller conductor can be described at its own level.
For odd $p$ and $a\ge2$, the cyclicity of the ambient Galois group
implies $h=|H|\mid p-1$: otherwise $H$ contains the order-$p$
kernel of descent to level $a-1$, contradicting effectiveness.
Write $e=p^{a-1}$ and $F=\mathbb Q(\zeta_p)^{H\bmod p}$.
In the relative power basis the ambient canonical lattice is
\[
              \mathcal O_L=\mathop{\perp}_{j=0}^{e-1}
                    \zeta_{p^a}^j\mathbb Z[\zeta_p],
\]
with each block scaled in length by $\sqrt e$, by relative trace.
The group $H$ permutes the block residues $j\bmod e$; it acts
freely on nonzero residues because $h$ is prime to $p$ and any
nonidentity element reduces nontrivially modulo $p$.
On a free orbit, an invariant integral vector is uniquely the
sum of the conjugates of its arbitrary entry in one block.
The orbit has $h$ orthogonal entries, and restriction of the
ambient trace to $K$ divides by $h$, so retaining one entry gives
the metric of $\sqrt e\,\mathbb Z[\zeta_p]$. On the zero orbit the
integer fixed space is $\mathcal O_F$ and the same trace
normalization gives the metric of $\sqrt e\,\mathcal O_F$.
Consequently in the canonical inner product
\[
      \mathcal O_K\ \simeq\
       \sqrt e\,\mathcal O_F\ \perp\
          \big(\sqrt e\,\mathbb Z[\zeta_p]\big)^{\perp (e-1)/h}.     \tag{11}
\]
For $a=1$ only the tame prime part is needed. The factor $F=\mathbb Q$
is a single scalar block. Both full prime and prime-conductor
subfield factors are two-level instances of (1). Formula (11)
passes directly to the dual by inverse scaling.

For $p=2$, work in the orthogonal dyadic power basis. Any ambient
Galois subgroup acts by signed permutations. The fixed integer
space has one signed orbit-sum vector for each orbit whose
stabilizer acts with positive sign; an orbit with a negative
stabilizer must have zero coefficient. Distinct nonzero sums
are orthogonal and have explicitly known length, after dividing
squared lengths by $|H|$ to pass to the $K$ trace. This also
gives the dual and all spherical widths. These extensions are
to actual fixed **integer** lattices, not to the real invariant
space with an assumed induced grid.

## 8. Gaussian-stock consequence and its boundary

For one of these trace lattices $\Lambda$ (including a supplied
rational scale), let a spherical width $r\ge\eta_{1/8}(\Lambda)$
be supplied, with this smoothing premise promised, not tested.
All wider metrics of the form $S=r^2I+TT^*$ with a supplied
bit-computable factor $T$ and binary precision bounds can then
be sampled classically at the same requested covariance, using
the already proved known-center spherical mass and sampler.

For completeness, use the width convention
$\rho_r(x)=e^{-\pi\|x\|^2/r^2}$. Propose a continuous Gaussian shift
$Y=T Z$ with $Z$ of width one. The desired unnormalized weight at
$x$ is a constant, independent of $x$, times
$\mathbb E_Y \rho_r(x-c-Y)$, by Gaussian convolution. Accept the
shift with probability
$Z(c+Y,r)/(2r^d/\det\Lambda)$ and then use the shifted spherical
sampler. Poisson bounds that acceptance between $7/16$ and
$9/16$ at every shift. The marginal of the produced lattice atom
is therefore exactly the convolved normalized weight in the
ideal real experiment. The input lattice determinant is obtained from the known Gram;
no theta evaluation for the wider metric is needed.

For finite precision, the same Poisson bound and exponential
tilting at the spherical width give
\[
 \mathbb E_{X\sim D_{\Lambda,r,c'}}
 e^{\langle t,X-c'\rangle}
   =e^{r^2\|t\|^2/(4\pi)}
       \frac{Z(c'+r^2t/(2\pi),r)}{Z(c',r)}
   \le \tfrac97 e^{r^2\|t\|^2/(4\pi)} .
\]
Hence directional first absolute moments of $(X-c')/r$ are
uniformly bounded. Differentiating the mass and the normalized
weights along any unit direction (the corresponding Gaussian
sums converge normally) shows that the acceptance probability
and the shifted sampling law are Lipschitz with bounds $O(1/r)$
in absolute probability and TV respectively. Thus rounding $Y$
to Euclidean error $2^{-P-O(1)}r$ suffices after the usual
independent trial cap and precision guard. One can generate this
rational shift with polynomial bit length by approximating the
known continuous Gaussian coordinates and their stated factor.
The deterministic log-mass theorem evaluates the acceptance ratio
to the required absolute accuracy, even for very broad supplied
widenings. The synthesis is the usual positive Gaussian mixture
and smoothing correction, not a new Gaussian convolution identity.

There is also a simple smoothing-regime extension to any supplied
full sublattice $J\subseteq\Lambda$ of **numerically polynomial**
index. At $r\ge\eta_{1/8}(J)$, the same bound holds for $\Lambda$,
since $\Lambda^*\subseteq J^*$. Use the above sampler on $\Lambda$
at the stated $S$, and condition on membership in $J$ by exact
integer lattice arithmetic. The Poisson formulas on the two
lattices bound success below by
$7/(9[\Lambda:J])$, also with a supplied shifted center and
$S\succeq r^2 I$. Capping the trials and per-trial TV error with the
known index gives bounded polynomial bit time. No promise about
a large-index lattice follows from a short binary encoding of its index.

In particular these explicit classes can generate the supplied sample
family of PRSD Definition 6.4 at its very baseline
$r\ge\sqrt2 q\,\eta(I)$, rather than receiving draws at each
one-place widening. The width and Gaussian-factor bounds still
apply, and the conclusion is about replacing a **given stock**
on stated matrices, not an argument for every ideal in the
theorem or for removing its decision oracle or quantum step.

For comparison, the earlier [full prime-power trace-lattice sampler](./ring-lwe-prime-power-full-gaussian-mass.md)
uses a single integer-sum constraint on prime-field root blocks.
The present algorithm is genuinely multilevel: a node only passes
its contrast mass modulo the subtree size; for wide transitions
one avoids enumerating a large Cartesian product of child residues,
and for narrow ones the relative bound works with arbitrary child
messages. The classical [Espitau--Wallet--Yu filtration and root
samplers](https://opencryptology.org/2023/1654/versions/20260428T172000Z.pdf)
already use lattice quotients and broad Gaussian samplers.
We do not claim the trace arithmetic, Gram--Schmidt Gaussian draws,
or wide-root estimates as new. The scoped addition is the
all-width polynomial-bit computation on the nested mean metric,
together with its trace-field and stock interfaces.
The adjacent checker verifies toy exact Gram matrices, mixed-radix
energy splits, formal finite Gaussian convolutions and tail shifts.
