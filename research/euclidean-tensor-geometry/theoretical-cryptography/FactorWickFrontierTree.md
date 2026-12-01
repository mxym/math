# Exact physical readout from tree ranks of the ordered Wick matrix

This is a sufficient deterministic simulation condition for
**interleaved non-Gaussian** circuits. The condition counts the
linear rank of covariance interactions across a supplied tree of
whole gate occurrences, not the number of non-Gaussian gates,
the support graph's treewidth, or the total dimension spanned by
the Majorana directions. It preserves the actual single-mode
occupation probability and never needs a full input or prefix
amplitude table.

## 1. The operator word after Gaussian transport

Start with a normalized even fermionic Gaussian state, pure or
mixed, given by its Majorana two-point function. Allow Gaussian
unitaries interleaved with explicit non-Gaussian unitaries of the
form
\[
       aI + b\,c(v_1)\cdots c(v_{2d}),
\]
on orthonormal real Majorana directions at each gate, with bounded
\(d\). For example, a rotation of a Hermitian Majorana monomial has
this form. The coefficients, covariance entries and Majorana actions
of the Gaussian unitaries are given exactly in a fixed represented
number field containing \(i\). There is no postselection. The final
observable is the physical \(Z=-i c_{2q}c_{2q+1}\) for one
occupation bit, with the standard \(X,Y\) Majorana convention.

Move the Gaussian unitaries to one end by their orthogonal actions
on the Majoranas, which also transport the final bilinear readout.
The resulting bias is the expectation of an **ordered** word of
factors \(a_jI+b_j\prod_{\ell\in I_j}c(v_\ell)\), with one factor
for each occurrence on either side of the readout. A fixed bilinear
is the case \(a_j=0\). Flatten the Majorana slots in this operator
order. Define the alternating matrix by
\[
 K_{uv}=\operatorname{tr}(\rho\,c(v_u)c(v_v))\quad (u<v),\qquad
 K_{vu}=-K_{uv}.
\]
For two arbitrary vectors the contraction has a real overlap term
and an imaginary antisymmetric covariance term. In general the
ordered definition is critical, including for repeated directions:
one must not use the antisymmetric part of the two-point function
alone.

With a set of complete gate factors chosen, Wick's rule gives the
principal Pfaffian on their selected slots, multiplied by the true
coefficients. We do not list those \(2^{\#\text{factors}}\) choices.
Instead introduce one exterior variable \(\theta_u\) per slot and
put \(\omega=\sum_{u<v}K_{uv}\theta_u\theta_v\). The whole scalar is
the top coefficient
\[
     [\Theta]\ \exp(\omega)\prod_j
                  (b_j+a_j\Theta_{I_j}),                 \tag{1}
\]
where \(\Theta_S\) is the ordered product of the indicated variables.
Indeed choosing the constant \(b_j\) leaves those slots to the
Pfaffian, while choosing the monomial supplies the unselected
block. Every occurrence has even size. Therefore regrouping whole
occurrences permutes selected slots with positive sign, even when
occurrences are noncontiguous in time. **Permute \(K\) as a matrix
from the original operator order** along with these labels. This
is not a reordering of noncommuting physical gates.

## 2. Exact tree contraction with a bounded covariance interface

Supply a binary tree whose leaves partition the **whole**
occurrences. Let \(b_0\) bound the number of slots in any leaf.
At each node \(A\) let
\[
 U_A=\mathrm{colspan}(K[A,\overline A]),\qquad
 W=\max_A \dim U_A .
\]
We view columns of \(U_A\) as degree-one exterior forms on the
slots of \(A\). Both \(U_A\) and the width \(W\) are computable
from the gate list, input covariance and tree before any
expectation is evaluated. Store at a node only the linear
functional on \(\bigwedge U_A\)
\[
 m_A(\eta)=[\Theta_A]\left(\eta\exp(\omega_A)
              \prod_{j\text{ in }A}(b_j+a_j\Theta_{I_j})\right).
\]
It has at most \(2^{\dim U_A}\) coordinates. At a leaf it is
obtained by an ordinary \(b_0\)-variable exterior calculation.

For children \(L,R\), restrict each parent generator to the two
sides. These restrictions lie in \(U_L,U_R\), since the parent
exterior columns occur among the children's exterior columns.
Also the two-sided form with coefficients \(K[L,R]\) belongs
to \(U_L\wedge U_R\): its column space is in \(U_L\), and its
row space is in \(U_R\) by skew symmetry. Thus express the
cross form \(\omega_{L,R}\) in the two child bases and calculate
\[
 m_A(\eta)=(m_L\otimes m_R)
                \bigl(\eta_{\rm restricted}\exp(\omega_{L,R})\bigr).
\]
The child ordering fixes the exterior signs in this formula.
All remaining exponential and factor polynomials are even, and
the top volumes regroup with positive sign as in (1).
At the root the space \(U_A\) is zero and its one entry is the
actual bias. The occupation probability follows with the true
factor \((1\pm\beta)/2\).

This costs \(2^{O(b_0+W)}\operatorname{poly}(N)\) bit time for
input length \(N\). A direct implementation uses an explicit
polynomial-sized \(K\) and the finite exterior arrays at the
nodes, not \(2^{\text{modes}}\) amplitudes. To see the exact bit
bound, choose each node's basis from literal columns of \(K\).
In its defining expression each stored coefficient is a
polynomial of total degree linear in the slot count in the
input entries of \(K,a_j,b_j\), with at most exponential
\(2^{\operatorname{poly}(N)}\) monomials including multiplicity.
Clearing the input denominators and using the fixed field
therefore gives polynomial bit lengths. The basis restrictions
and cross coefficients require only the corresponding small
linear solves, whose minors likewise give polynomial bit
lengths. Local exterior products use polynomially many such
denominator factors. In particular logarithmic width and leaf
size suffice, without any assumption that the optimal tree can
be found efficiently.

## 3. Dense overlaps where pairing the echo is essential

There are \(k\) quartic rotations on \(n=2k+1\) modes
arranged as alternating link and private modes. Rotation \(j\)
uses the four standard Majoranas in positions
\((4j,4j+2,4j+3,4j+4)\), for \(0\le j<k\), with coefficients
\(a=3/5,\ b=4i/5\). Neighboring quartics share exactly one
direction and anticommute; the rotations are genuinely
non-Gaussian. Read the occupation of the last link mode.

In \(C_{ab}=\delta_{ab}+i\Gamma_{ab}\), take \(\Gamma\) equal
to the disjoint within-mode blocks of strength \(1/2\) plus
the dense skew term \((b-a)/(64n^2)\). The latter has rank two
and operator norm at most \(1/8\), so this is a valid mixed
Gaussian input with \(\|\Gamma\|\le5/8\). Indeed any such
antisymmetric covariance reduces by a real orthogonal change
to independent physical Gaussian one-mode thermal factors.
Every off-diagonal ordered Wick entry is nonzero: the
ordinary support graph is complete.

Put each gate and its adjoint in the same leaf, including the
bilinear in the final leaf, and group leaves by spatial
intervals. Across an interval cut only the at most two
boundary link directions contribute the ordered real overlap
part. Each contributes rank one because the two occurrences
of one gate are nested with those of its neighbor in the
physical echo. The local within-mode covariance stays inside
the paired leaves, and the dense part adds at most two to the
rank. Thus \(W\le4\), with at most ten slots in one leaf.
In contrast, the middle chronological cut separating
adjoints from forward gates has rank \(3k+1\): all \(3k+1\)
distinct Majorana directions appear on both sides, and
\(I+i\Gamma\) is positive definite on them.

| Quartic gates | Modes | Paired-tree width | Chronological middle rank |
|---:|---:|---:|---:|
| 3 | 7 | 4 | 10 |
| 12 | 25 | 4 | 37 |
| 30 | 61 | 4 | 91 |

The exact 61-mode physical bias is about \(-0.140010609661\),
not the no-gate value \(1/2+1/(64n^2)\). The checker recovers
its exact rational using CRT, with 77 primes and a proven
denominator \(5^{2k}(64n^2)^{4k+1}\) and numerator bound from
\(|\beta|\le1\). It does not enumerate its \(2^{60}\) echo gate
choices. Small cases verify against direct Wick expansion and
against conjugation in the Majorana algebra, including a
permuted order of the whole occurrence groups. This example
separates the rank criteria, not all alternative algorithms for
this particular chain.

## 4. Scope on the frozen H/CCZ words

There is an exact representation through dual rail:
\(|0_L\rangle=|10\rangle,\ |1_L\rangle=|01\rangle\). The logical
Hadamard acts as a two-mode Gaussian single-particle rotation,
an occupation sign is a Majorana bilinear, and the complete
CCZ can be written as the product of the commuting rotations
in \(\exp(i\pi(1-Z_a)(1-Z_b)(1-Z_c)/8)\). The initial encoded
plus product is a Gaussian Slater state.

However, in this literal expansion, a cut separating **two
complete even banks**, with each occurrence paired with its
own adjoint, has rank at least \(2n\) for the original \(n\)
logical wires. Each bank contains the singleton-\(Z\)
rotation of every wire, and two even banks use the same
unchanged rail Majorana plane on each wire in the interaction
picture. Select the two axes per wire on the adjoint side of
one bank and the forward side of the other. The cross block
is the identity: different logical cells have zero two-point
correlations and each measured rail of the encoded plus
state is half occupied. This gives a \(30\) or \(36\) lower
bound at such cuts on the original 15- and 18-wire fixtures.
It is a representation-specific obstacle to the straightforward
paired-bank application, not a bound on alternative trees of
individual factors or other simulations. No new frozen-word
speed or memory result, and no general P versus BQP result, is
claimed here.

~~~sh
python -B verify_factor_wick_frontier.py
python -B verify_factor_wick_frontier.py --scaled
~~~
