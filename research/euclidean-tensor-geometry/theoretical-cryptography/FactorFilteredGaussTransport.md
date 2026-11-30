# Filtered data translations and exact radical-support contraction

For a phase quadratic in the data word and with bounded-degree
coefficients in a public flag word, there is a deterministic
polynomial-time algorithm to find **all** public translations
transportable by a bounded-degree data displacement. It uses a
degree filtration of a quotient of coefficient spaces, not an
exhaustive search over translations. Multiplier-fixed displacements
also give exact zero certificates even when their data direction
depends on the public word. In the two fixed physical H/CCZ charts
this latter operation reduces the number of flag words visited by
the exact signed contraction from \(2^{21},2^{27}\) to
\(124416,5184000\). The result has controlled physical weights on
each fibre but does not give a general BQP circuit compiler.

## 1. A complete shift search in the specified class

Write the supplied normalized circuit value as
\(\beta=\Gamma'\mathbb E_{y,z}(-1)^{F(y,z)}\), with uniform
\(y\in\mathbb F_2^a\), \(z\in\mathbb F_2^d\), and explicit
coefficient polynomials
\[
        F(y,z)=c(y)+\ell(y)^\mathsf{T} z+q_{B(y)}(z),\qquad
        q_B(z)=\sum_{i<j} B_{ij} z_i z_j .
\]
The alternating polar \(B(y)\), the vector \(\ell(y)\),
and \(c(y)\) have fixed bounded Boolean degree. For a
fixed degree bound \(b\ge0\), seek displacements
\(s:\mathbb F_2^a\to\mathbb F_2^d\) of degree at most \(b\)
and a constant public word \(\lambda\) such that
\[
     F(y+\lambda,z+s(y))=F(y,z)+h_\lambda(y)                       \tag{1}
\]
for a sign phase depending only on \(y\). The change on data
is a translation for each fixed \(y\); this is not a search
over arbitrary data rotations or more general circuit gauges.

The quadratic-in-\(z\) coefficients first force
\(\lambda\in P=\{\lambda:B(y+\lambda)=B(y)\ \text{for all }y\}\).
Then the linear-in-\(z\) coefficients in (1) are equivalent to
\[
                    B(y)s(y)=D_\lambda \ell(y).                    \tag{2}
\]
Make the binary linear map \(L:s\mapsto B(\cdot)s(\cdot)\)
on the space of degree-at-most-\(b\) vector polynomial shifts,
in explicit square-free coefficient coordinates. Let
\(J=\operatorname{im}L\) in a vector polynomial ambient space
\(E\) of fixed degree at least
\(\max(\deg\ell,\deg B+b)\). For every \(\mu\in P\), \(J\) is
translation-invariant: translating \(L(s)\) by \(\mu\)
gives \(L(s(\cdot+\mu))\), and the latter shift stays of
degree at most \(b\). Thus the translations and differences
act on \(E/J\).

**Degree-filtered stabilizer calculation.** Denote by \(F_j\)
the image in \(E/J\) of vector polynomials of degree at most
\(j\), and \(F_{-1}=0\). These spaces are translation-invariant
and \(D_\lambda F_j\subseteq F_{j-1}\).
Begin with all of \(P\), since \(D_\lambda\ell\) has degree
at most \(\deg\ell-1\). At an intermediate step suppose a
linear subspace \(P_j\subseteq P\) is exactly the directions
with \(\overline{D_\lambda\ell}\in F_j\), where a bar denotes
the quotient class. On \(P_j\) the map
\[
           \lambda\longmapsto
                  \overline{D_\lambda\ell}\pmod{F_{j-1}}
\]
is linear. Indeed the identity
\(D_{\lambda+\mu}=D_\lambda+D_\mu+D_\lambda D_\mu\)
holds for commuting Boolean translations, and the last
term applied to \(\ell\) lies in \(F_{j-1}\) in this
quotient. Evaluate the map on a basis of \(P_j\) and take
its kernel. Descend until \(F_{-1}=0\). The result is
precisely the set of \(\lambda\)'s for which (2) has a
solution. The same degree-filtered calculation with
\(J=0\) and the vector of all entries of \(B\) first
computes \(P\). A constant coefficient vector has
all periods and needs no filtration steps.

This uses only polynomially many coefficient operations
and binary linear solves at fixed degrees; the number
of available monomials of each bounded degree is polynomial
in \(a\). For instance membership modulo \(F_{j-1}\)
can be calculated by truncating every column of \(L\)
and every test vector to monomials of degree at least \(j\).
For each direction in the output basis, find an actual
\(s\) solving (2) by the same binary system. Its exact
sign polynomial in (1) is
\[
 h_\lambda(y)=D_\lambda c(y)+q_{B(y)}(s(y))
                        +\ell(y+\lambda)^\mathsf{T}s(y).            \tag{3}
\]
No condition about its degree beyond this formula is
assumed.

Let \(G(y)=\mathbb E_z(-1)^{F(y,z)}\).
Equation (1) implies \(G(y+\lambda)=
(-1)^{h_\lambda(y)} G(y)\) by the data bijection.
On the discovered shift span, a basis translation
sequence combines these signs exactly: for quotient
representative \(y_0\) and orbit bits \(u_j\), the orbit
sign is the sum in \(\mathbb F_2\) of
\(u_j h_{\lambda_j}(y_0+\sum_{i<j}u_i\lambda_i)\).
When this resulting polynomial is quadratic in the
orbit bits (check the actual coefficients), one can
use one signed Gaussian sum for the whole orbit of
each representative, even with coefficients depending
on that representative. No such low-degree orbit
promise holds in general. This extends a different
class from the earlier
[triangular affine pencil maps](FactorTriangularPencilGroup.md):
here the data displacement may depend on **public**
variables, and the polar can be nonlinear in them;
the proof insists on leaving the polar pointwise
unchanged under the public translation.

## 2. Data-dependent radical constraints without public shifts

Even if the discovered public shift span is zero,
compute the whole kernel of the same linear map \(L\).
For any \(s\) in that kernel, (1) with \(\lambda=0\)
has sign
\[
                 e_s(y)=q_{B(y)}(s(y))+\ell(y)^\mathsf{T}s(y).
\]
At every \(y\) with \(e_s(y)=1\), the bijection
\(z\mapsto z+s(y)\) independently pairs opposite
signs, so \(G(y)=0\). The output map \(s\mapsto e_s\)
is linear on this kernel: the additional cross term
for a pair of shifts is their polar pairing, zero at
each \(y\). Thus a kernel basis gives all such
degree-\(b\) constraints. The conditions may still
be nonlinear functions of \(y\); declaring all of
them affine would be incorrect. They are sufficient
to discard only definitely zero words, not necessary
to recognize all zeros of the conditional Gaussian.

Suppose a set of \(q\) public guard coordinates makes
every \(e_s\) affine on every guard fibre. Coordinate
supports give a simple sufficient check: each written
monomial in any basis sign has at most one coordinate
outside the guard set. More general affine guards
can be verified by substitution. For each guard
assignment \(\eta\), solve the resulting affine system
of \(e_s=0\) in the \(a-q\) other flags. If it has
rank \(r_\eta\) and is consistent, express its solution
space by a representative and a binary basis of
dimension \(f_\eta=a-q-r_\eta\). The exact signed
identity is then
\[
    \beta = \sum_{\eta\ {\rm consistent}}
                \Gamma'\,2^{-q-r_\eta}
                      \mathbb E_{v,z}(-1)^{F(y_\eta(v),z)}.         \tag{4}
\]
The residual data phase is still quadratic for
each \(v\). The factors in (4) are the correct
guard and support probabilities. Inconsistent
fibres and all discarded flags are known zero;
there is no postselection or hidden rescaling by
the size of the allowed support. All remaining
signed Gaussian values still have to be combined.
The number of flag words visited by exact contraction
of the indicated fibres is
\(\sum_\eta 2^{f_\eta}\), not \(2^a\). No general upper
bound on this number, or efficient guarantee for
finding a small guard set, is asserted.

## 3. Synthetic shift and physical-scale regression

Use \(m\) even and public bits \(t_1,t_2,u_1,\ldots,u_m\).
Use data bits \(x_i,z_i\) and \(p,q\). Consider the sign phase
\[
 \sum_i x_i z_i + \sum_i u_i t_1 z_i
            + \sum_{j=1}^{m/2} u_{2j-1}u_{2j}
            + t_1 t_2 p q .
\]
The data polar depends genuinely quadratically on
\(t_1,t_2\). Translations in the \(u_i\)'s are its
full public period space, and each has a displacement
\(x_i\mapsto x_i+t_1\) that matches the required linear
coefficient. No nonzero such translation can be
implemented by a **constant** data displacement,
because the discrepancy \(t_1 z_i\) is on a fixed
hyperbolic pair. The resulting orbit sign is the
nondegenerate matching quadratic on \(u\), with possible
lower chirps when a different basis or representatives
are chosen. Its full orbit average can be calculated
with two remaining flag coordinates, even when an
invertible public change hides the displayed variables.

The work part (all terms except \(t_1t_2pq\)) for fixed
data \(t_1,t_2,p,q\) is a nondegenerate quadratic on
\(3m\) work bits. It differs from a matching quadratic
by the invertible conditional shear \(x_i\mapsto
x_i+t_1u_i\). Its Gauss value is \(2^{-3m/2}\), with
positive sign. The true scalar has a coherent work
realization at prefactor \(2^{3m/2}\): prepare all work
bits in plus, phase by the work quadratic, apply their
Hadamards, cancel the dual quadratic phase on **all**
Fourier outputs, and apply their Hadamards again to
reset the work. The dual is the ordinary dual matching
phase in inverse-transpose shear coordinates, hence
requires only bounded gates. This is a work identity
for every data value with no postselection. Add the
controlled diagonal phase \(t_1t_2pq\) and read its
one-bit interference. The physical value in this
deliberately structured fixture is \(7/8\), not its
exponentially small raw sign average. It is a regression
for the hidden shift and for true normalization,
not an asymptotic claim against simulating the
obvious identity work gadget.

## 4. Further signed contraction of the fixed echo phases

Reconstruct the two fixed chart phases of the
[signed Gaussian census](FactorSignedGaussCensus.md).
In both forward orientations there are **no** nonzero
public polar periods; the reverse orientations have
period dimensions 4 and 6 but no transportable
nonzero public shift for \(b=1\). These are exact
results for the specified displacement group.
The forward affine-shift kernels have dimensions 10
and 13, giving genuinely quadratic and cubic forced
support equations, with no nonzero affine equation
in their coefficient span. Choose respectively the
9 and 11 listed public guard coordinates, which make
these equations affine on every guard fibre. The
guard sets are verified, not claimed least possible.

| Echo | Original flags | Surviving flag words verified by (4) | Largest free flag fibre | Old physical exponent | Largest fibre exponent in (4) |
|---|---:|---:|---:|---:|---:|
| 9 wires | \(2^{21}\) | 124416 | 12 | 19 | 10 |
| 12 wires | \(2^{27}\) | 5184000 | 16 | 24 | 13 |

The verifier explicitly recomputes the signed
conditional Gauss accumulations on all those
affine fibres. The physical biases are again
\(3309/8192\) and \(34425/131072\); the absolute
masses are also unchanged, because every removed
branch is zero. There remain substantial sign
cancellations. The improvement is a provable
reduction in the inspected flag domain for this
exact representation (approximately \(17\) and
\(26\) times fewer words than the previous chart
enumeration), not a claim about elapsed time
against dense simulation of small-wire circuits,
or about all BQP circuits. It depends on the
explicit signed path normalization, the special
conditional polar, and the verified guard fibres.

## Replay

Run `python3 verify_factor_filtered_gauss_transport.py`
in the full research directory without `-O`.
It checks the complete periods/shift solutions on
84 exact small phases against fixed-direction
membership and directly verifies data-independence
of the residual signs. It replays four hidden
shift fixtures through \(m=24\), and follows the
real echo support compression with a full signed
calculation. `--quick` skips only the larger
echo's final fibre summation. No assertion depends
on numerical tolerances.
