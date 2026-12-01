# A dense literal-angle spectrum witnessed by a single Clifford slice

The [sparse winding receiver](FactorWindingSparseDeterministicRetrieval.md)
is useful when the actual bias function has little Fourier mass
outside a small list. Here is an independent, gate-table-only
obstacle for one natural compilation of the two frozen H/CCZ
words: exposing every Pauli rotation in the CCZ identity as a
separate angle leaves at least \(2^{15}\) and \(2^{18}\) Fourier
terms for the physical one-bit bias. Even a best coefficient list
needs at least 31,130 and 249,037 terms, respectively, to have
omitted absolute mass at most \(0.05\). The certificate does not
run either non-Clifford prefix and does not assume its answer.

## 1. Literal angles and Clifford reachability

Expand each original CCZ on \(a,b,c\) as the commuting factors in
\[
 \exp\bigl(i\pi(1-Z_a)(1-Z_b)(1-Z_c)/8\bigr).
\]
The empty factor is a global phase; give the other seven
occurrences separate, independently variable angles
\(R_S(\theta)=\exp(-i\theta Z^S/2)\). Their actual values are
\(-(-1)^{|S|}\pi/4\). Keep the Hadamards between banks, the
all-plus input and the true terminal \(X_t\) in the original
frame (last physical Hadamard and \(Z_t\)). Denote the resulting
physical bias function by \(F\). Each angle occurs once, so its
possible Fourier exponents are \(0,\pm1\); the four-point
Clifford grid \(\theta=k\pi/2\) has no alias among these.

Backward Clifford propagation is particularly simple. For a
Pauli \(i^p X^uZ^v\), a quarter-turn about \(Z^S\) with
indicator \(s\) adds \(s\,s^{\mathsf T}u\) to \(v\).
A singleton makes one diagonal entry of this binary shear.
A pair rotation plus the two singleton toggles makes the
pure symmetric off-diagonal entry. Thus **every symmetric
binary shear** within a true triple is available at grid
angles, preserving \(u\).

If \(u\) is nonzero on a triple, its new \(v\) can be prescribed
arbitrarily there. For completeness choose a pivot \(j\) with
\(u_j=1\). To add a vector \(\delta\), set the off-diagonals
\(K_{ij}=K_{ji}=\delta_i\) for \(i\ne j\), and choose the
remaining pivot diagonal to get \((Ku)_j=\delta_j\).
If \(u\) is zero, all these shears leave \(v\) unchanged.
A Hadamard on all wires next swaps \(u,v\), with just the
known Pauli sign.

Start at \(X_t\) and go backwards through all banks except the
first. At each bank make the new \(v\) equal to ones on every
triple touched by the current \(u\), then swap. This is a
monotone growth of the \(u\) support, with \(v\) always
supported on it. In fact its reachable support is maximal:
for any other Clifford assignment all earlier \(u,v\) supports
lie in the same greedy growing set, and a shear can only add
a triple touched by \(u\). Thus this preflight has no mask or
reference-state search. In the first bank take singleton
offsets to clear \(v\), resulting in the exact Pauli
\(\varepsilon X^U\) at the input up to the sign
\(\varepsilon\in\{\pm1\}\).

For the 15-wire word the growing support sizes start
\(3,9,15\), and for the 18-wire word \(3,9,15,18\); they
stay full thereafter. The exact grid settings are generated
by the verifier. These settings are just a test slice of
the literal angle family, **not** the proposed replacement
physical gates at the true angles.

## 2. Flat restriction and an absolute-tail lower bound

Leave the singleton rotations on \(U\) in the first bank
free, with offsets from the preceding construction; all other
angles stay fixed at the chosen Clifford settings. Because the
first bank is diagonal the offset and free rotations commute.
Then for arbitrary real extra angles \(\alpha_i\) on these
singleton factors, the restriction is exactly
\[
                  F_{\rm slice}(\alpha)
                    =\varepsilon\prod_{i\in U}\cos\alpha_i .
\]
A sine term puts a \(Y\) component on that wire with zero
expectation against plus, while the cosine term contributes
\(X\). This is a continuous identity, not an extrapolation
from samples. Its \(2^r\) coefficients, \(r=|U|\), all have
absolute magnitude \(2^{-r}\).

After restricting angles, a Fourier coefficient of \(F_{\rm slice}\)
is a sum of coefficients of the full \(F\), times unit phases,
from modes having the specified projected exponent. Thus
a list of at most \(K\) full coefficients touches at most
\(K\) of these flat output buckets. Using the triangle
inequality in the untouched buckets gives the exact inequality
\[
 \sum_{\lambda\ {\rm omitted}}|\widehat F(\lambda)|
                     \ \ge\ \max(0,1-K/2^r).
\]
In particular the true literal-angle Fourier support has at
least \(2^r\) terms. This lower bound already allows arbitrary
cancellation **within** each occupied bucket; it does not
treat the raw number of sine/cosine paths as a support size.

| Actual word | Independent angle occurrences | \(r\) | Literal support floor | Needed terms for omitted absolute mass \(\le0.05\) |
|:---|---:|---:|---:|---:|
| 15/16 | 560 | 15 | 32,768 | 31,130 |
| 18/10 | 420 | 18 | 262,144 | 249,037 |

This closes a small-list absolute-tail screen for the literal
compilation. It does **not** lower-bound the error at the
single fixed non-Clifford angle assignment, where discarded
coefficients could cancel. It is also not a bound on tied
angles, another compilation, evaluation using an implicit
factorization, or P versus BQP. Neither time nor space of
full simulation is improved by this offline diagnostic.

The checker reconstructs both exact matching tables and
propagates one signed Pauli from the gate list, checks 100
local shear constructions, and replays 400 Clifford points
of the flat restrictions against their product formula. The
degree and restriction arguments supply the actual continuous
and exact Fourier conclusions.

~~~sh
python -B verify_factor_literal_angle_slice.py
~~~
