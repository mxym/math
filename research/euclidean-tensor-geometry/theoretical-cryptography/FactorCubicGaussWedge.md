# Which conditional Gaussian eliminations preserve cubic degree?

**Result.** For a cubic Boolean phase, there is an exact linear
partner test for a constant-polar two-dimensional Gaussian
elimination that does not create quartic terms. After the common
cubic radical has been removed, a complete search needs only
rank-two and rank-four contraction directions. The two fixed
normalized regular H/CCZ stress cases have respectively six
eligible first planes (all terminal) and zero, even allowing all
binary linear directions. A broad structural obstruction applies
to **any** nondegenerate constant-polar block of a disjoint-cubic
phase: a nonzero eliminated block necessarily creates a genuine
quartic phase. This limits a specific proof route, not general
classical simulation or \(P\) versus \(BQP\).

## 1. A sharp degree test and physical scale

Over \(\mathbb F_2\) write
\(D_a f(x)=f(x+a)+f(x)\), and let
\(T(a,b,c)=D_aD_bD_c f(x)\) be the alternating third
polarization (constant in \(x\)). Put \(B(a)=T(a,\cdot,\cdot)\),
an alternating form, also the polar of the quadratic \(D_a f\).
Use the usual identification of alternating forms with exterior
2-forms. In any basis the coefficient \(x_i x_j\) of a quadratic
is the corresponding \(i,j\) entry of its polar.

An independent pair \(a,b\) has a constant nondegenerate conditional
polar precisely when
\[
                  B(a)b=0,\qquad D_bD_a f(0)=1.                     \tag{1}
\]
Indeed \(D_bD_a f(x)\) is affine with linear part \(T(a,b,x)\).
These two conditions force it to be identically one, and also
force \(a,b\) to be independent because repeating a derivative
gives zero. Choose a linear complement \(Z\) of their span.
With \(z\in Z,\ u,v\in\mathbb F_2\), the phase becomes
\[
 f(z+u a+v b)=f(z)+u\, D_a f(z)+v\,D_b f(z)+uv .
\]
Averaging over \(u,v\) is now a two-bit signed Gauss sum:
\[
 \Gamma\,\mathbb E_x(-1)^{f(x)}
       =\frac{\Gamma}{2}\,\mathbb E_{z\in Z}
                 (-1)^{\,f(z)+D_a f(z)\,D_b f(z)} .                  \tag{2}
\]
Thus a real physical path prefactor becomes \(\Gamma/2\);
we do not replace it by the unscaled Boolean bias.

The new phase in (2) has degree at most three **if and only if**
\[
                            B(a)\wedge B(b)=0.                      \tag{3}
\]
Products of quadratic monomials with a repeated coordinate
have degree at most three in the Boolean algebra. Products of
disjoint pairs give the exterior wedge coefficients of degree
four (the exterior algebra uses alternating products also in characteristic
two). Condition (1) makes both polars vanish on \(a,b\), so they
are forms on the quotient by their span. The wedge on that
quotient is zero exactly when the original wedge is zero, and
its restriction to any chosen linear complement is the degree-four
part of the right-hand phase. No quadratic part can contribute
a cancelling quartic term from \(f(z)\) alone.

This gives a **linear** search for the partner of a fixed \(a\).
First solve \(B(a)b=0\) and \(B(a)\wedge B(b)=0\) for \(b\):
\(B(b)\) is linear in \(b\). On the first kernel the map
\(b\mapsto D_bD_a f(0)\) is a linear character of \(b\), because
the quadratic \(D_a f\) has zero polar on its radical. A
compatible basis vector with character one is a witness; if
none exists then no partner exists. For the full partner set
the last test cuts out an affine hyperplane in the homogeneous
solution space whenever the character is nonzero.

## 2. Why only low-rank directions can matter

Suppose \(B(a)\) has rank \(2s\ge6\). In a symplectic basis write
\(\omega=B(a)=e_1\wedge f_1+\cdots+e_s\wedge f_s\), with any
radical coordinates added. The kernel of
\(\eta\mapsto\omega\wedge\eta\) on 2-forms consists of the
multiples of \(\omega\). For any nonmatching basis pair in
\(\eta\), choose a symplectic pair untouched by its two
indices. The coefficient on the union of these four indices
in \(\omega\wedge\eta\) is exactly that nonmatching
coefficient, since the union contains no other full matching
pair. Thus all nonmatching coefficients must vanish. On
\(\eta=\sum_i c_i e_i\wedge f_i\) the paired four-index
coefficient is \(c_i+c_j\), hence all \(c_i\) coincide.
Characteristic two gives \(\omega\wedge\omega=0\),
so these are indeed the whole kernel.

Assume the common cubic radical \(\ker(a\mapsto B(a))\)
is zero, as ensured in the examples by prior size-reducing
Gaussian elimination. With (3) and \(\operatorname{rank}B(a)\ge6\),
injectivity gives \(b\in\{0,a\}\), contradictory to (1).
Thus both members of a cubic-preserving pair have
rank-two or rank-four contraction.

These small ranks can be found **completely**, not just
by trying a few shifts in a coordinate basis. Form the
allowed-edge graph of pairs which appear together in some
cubic monomial, with maximum degree \(\Delta\) and \(E\)
edges. It contains the support of every \(B(a)\).
An alternating matrix of rank \(2s\) has a nonsingular
principal submatrix of that size: pivot on any nonzero
off-diagonal pair and induct on the alternating Schur complement.
Its support contains a perfect matching, since in the
determinant expansion terms with a cycle of length exceeding
two pair off by cycle reversal in characteristic two.
Thus for \(s=1,2\) enumerate all candidate anchors from
the endpoint sets of \(s\) disjoint allowed edges.
Choose all allowed entries in the anchor rows (at most
\(2s\Delta\) binary choices), and reject if their principal
block \(J\) is singular. Writing \(C\) for the rectangular
matrix of those rows, the only possible full matrix of that
rank is \(C^{\mathsf T}J^{-1}C\), by the zero Schur complement.
Reject forbidden entries and solve the linear equation
\(B(a)=C^{\mathsf T}J^{-1}C\). With zero cubic radical there
is at most one \(a\) for each pattern. This gives a one-step
complete search in \(E^{O(s)}2^{2s\Delta}\operatorname{poly}(n)\)
bit time for \(s\le2\), with binary coefficient arithmetic.
Repeated eliminations can increase \(\Delta\); this does not
give a general polynomial bound on an unbounded recursive search.

There is also a coordinate-independent obstruction to a single
fixed-shift cancellation on an affine halfspace. If \(D_a f\)
is constant on an affine hyperplane, the polar restricts to
zero there and had rank at most two (adding a single basis
direction increases rank by at most two). With radical zero
and \(a\ne0\), this rank must be two. The hyperplane's linear
normal must then be one of the three nonzero vectors in the
two-dimensional row space of \(B(a)\): its direction is
maximal isotropic and contains the polar radical, as seen
in the symplectic two-dimensional quotient. Thus only six
affine hyperplanes need checking per rank-two direction.
A constant one on such a hyperplane would let a paired
shift cancel it, since \(a\) lies in the radical and preserves
the hyperplane. This is not a statement about more general
nonconstant or multi-shift signed cancellations.

## 3. Cubic components and a stronger disjoint-block obstruction

In a coordinate splitting by connected components of the cubic
allowed-edge graph, the map \(B\) is the direct sum of its
restrictions to the components. Quadratic cross couplings do
not enter \(T\). With zero cubic radical each component map
is injective. If \(a,b\) are independent and satisfy (3),
their supports must lie in one common cubic component.
Indeed, the exterior block \(\Lambda^2 V_i^*\otimes\Lambda^2 V_j^*\)
for distinct components must vanish:
\[
 B_i(a_i)\otimes B_j(b_j)=B_i(b_i)\otimes B_j(a_j).
\]
If \(a\) is nonzero on a component and \(b\) is nonzero
outside its support, this already fails. If \(a\) is
nonzero on two or more components, equality of rank-one
tensors forces on each such component \(B_i(b_i)=cB_i(a_i)\)
with one common \(c\in\mathbb F_2\), giving \(b=c a\).
If \(a\) is nonzero on just one component, \(b\) must be
in it too. For the surviving compatible pairs the check
\(D_bD_a f(0)=1\) also depends only on the same component's
terms, since any cross quadratic has at least one coordinate
not shifted by either direction.

In particular consider an entire phase whose cubic monomials
are disjoint triples covering every variable, with arbitrary
lower-degree terms. The obstruction extends to a **whole**
linear Gaussian block \(W\), not just a pair. Suppose \(W\ne0\)
and \(T(W,W,V)=0\), so the conditional polar on \(W\) is
constant, and suppose this polar \(J\) is nondegenerate. On
each triple the cubic polarization is a volume form in
three dimensions. The projection of \(W\) to that triple
has dimension at most one, since polarizing along two
independent vectors in the triple gives a nonzero functional
which can be tested on that triple alone. On the active
triples choose nonzero spanning vectors for those lines.
Let \(L:W\to\mathbb F_2^m\) map a vector of \(W\) to its
coefficient on each active triple line; \(m\) here counts
active triples. This map is injective because the triples
cover the original space.

Choose a complement \(Z\) to \(W\) containing the two free
coordinates of every active triple (split off its line),
all inactive triples, and a complement to \(W\) in the
direct sum of the active lines. Write the phase as
\(f(z)+q(w)+\ell(z)(w)\), where \(q\) is the fixed quadratic
on \(W\) and \(\ell(z)\in W^*\) is a linear functional in \(w\).
Its vector of degree-two parts in \(z\) is
\(L^{\mathsf T}(\omega_i)_i\); \(\omega_i\) is the nonzero
two-coordinate quadratic top form on the other coordinates
of active triple \(i\). The \(\omega_i\)'s have disjoint
pairs of basis variables. The nondegenerate Gauss sum on
\(W\) gives the factor \(2^{-\dim W/2}\) times a known
constant sign, and a dual quadratic in \(\ell(z)\) with
polar \(J^{-1}\). This is the usual completion of the
quadratic square in the characters of \(W\).
The cross-triple degree-four coefficients of the retained
phase are consequently the off-diagonal entries of the
alternating matrix
\[
                            L J^{-1} L^{\mathsf T}.
\]
It cannot be zero: a left inverse of \(L\) would then
annihilate \(J^{-1}\). Its diagonal is zero, and the
products \(\omega_i\wedge\omega_j\), \(i<j\), are independent.
So the output phase has **exact degree four**.
The signed fibre function is intrinsic on \(V/W\),
so changing the affine complement cannot remove that degree.
This does not exclude degenerate blocks that enforce
constraints, transformations changing the original phase
representation, or an algorithm that works through quartics.

## 4. Complete results on the actual stress residuals

Use the [fixed physical H/CCZ echo phases](FactorSignedRoleContraction.md).
The 9-wire residual has 69 variables at scale \(2^{30}\)
and the 12-wire residual has 86 at scale \(2^{37}\).
Both have zero cubic radical. The complete low-rank search
above and an independent enumeration by cubic components agree:

| fixed residual | rank-two directions | rank-four directions | constant-hyperplane directions | cubic-preserving two-planes |
|---|---:|---:|---:|---:|
| regular 9-wire | 171 | 13890 | 0 | 6 |
| asymmetric 12-wire | 204 | 20049 | 0 | 0 |

The component replay simply enumerates local directions with
a binary Gray code, determines their true matrix ranks,
and adds ranks on the direct sum. Rank four is a local rank
four or two local rank twos. It does not assume the sparse
principal-anchor method. In the older echo all six planes
are supported in the five-variable cubic component
\(\{29,30,33,42,43\}\) (zero-based labels), whose top phase is
\(x_{33}(x_{29}x_{30}+x_{42}x_{43})\). Its internal quadratic
contains \(x_{42}x_{43}\). The six plane choices have ordered
witnesses
\[
\begin{array}{c|c|r|r|r}
 a\text{ support}& b\text{ support}&\text{ANF terms after (2)}
       &\text{rank-two directions}&\text{rank-four directions}\\
 30,42&29,43&88&145&10107\\
 30,42&29,30,43&98&136&8986\\
 29,30,42&29,43&98&136&8986\\
 29,30,42&30,43&108&127&7902\\
 29,42&30,43&102&127&7919\\
 29,42&29,30,43&108&127&7902
\end{array}
\]
Every child has 67 remaining variables and zero cubic
radical, and none has a further cubic-preserving pair.
All use the complement with coordinates 29 and 30 zero,
and use physical prefactor \(2^{29}\).
Fresh signed integer bucket contraction from each reduced
cubic ANF has induced width 11 or 12 and gives the same
signed count \(111031615488\), hence the original physical
bias \(3309/8192\). No estimate from an unscaled cubic bias
is substituted. The independent triangular route already
replayed both circuits with many more substitutions by
**allowing higher degrees**; the present negative
statements do not contradict it and are specific to this
constant-polar operation.

The standard-library checker (run
`python3 verify_factor_cubic_gauss_wedge.py` in the full
research checkout, without -O) compares exhaustive truth-table
pairs against the algebraic search on 41 small zero-radical
phases, tests 12 noncoordinate simultaneous blocks, then
rederives the two actual stress examples and all six children.
It imports the existing exact circuit and bucket fixtures.

**Prior work.** The Hadamard/Gauss rewriting itself is
classical; see [Amy's path-sum rewriting](https://arxiv.org/abs/1805.06908),
[Vilmart's dyadic rewriting](https://lmcs.episciences.org/13200)
and the earlier [physical cubic path-sum work](FactorEchoQuadraticAggregation.md).
[Montanaro](https://arxiv.org/abs/1607.08473) provides the
degree-three circuit correspondence. The additions here are
the exact degree-preservation test, complete sparse low-rank
search, and the disjoint-triple obstruction for whole
nondegenerate blocks, together with the finite physical
replays. They do not decide the complexity of a general
phase that permits quartic intermediates.
