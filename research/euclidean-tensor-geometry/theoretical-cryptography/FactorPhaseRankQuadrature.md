# Readout Fourier quadrature without enumerating a computational column

A polynomial Pauli \(\ell_1\) bound on an actual readout is useful
even when its computational column has exponentially many nonzero
entries and the uncancelled unitary path weight is exponential.
Here is a deterministic scalar algorithm in that setting, based on
a binary cut-rank test on the **ordered gate phase graph**. It is
not a small-coefficient cutoff and does not compute the full column.

The input is any explicit native Clifford+\(T\) circuit \(U\) on
\(|0^n\rangle\), with output \(Z_t\). Write
\(O=U^\dagger Z_t U\) and assume a known numerical bound
\(\|O\|_{P,1}\le L\) in the usual Hermitian Pauli basis. An all-native-cut
promise implies this endpoint promise; no claim is made that it
implies the cut-rank condition. We give a canonical tree from the
gate list, or the algorithm may verify a supplied alternative tree.
If its cut rank \(w\) is logarithmic in the gate-list length, we
can deterministically estimate the actual pure-input bias to
additive \(\epsilon\) in
\[
 \operatorname{poly}(N,n,L,1/\epsilon)\, 2^{2w}.
\]
There is no assumption of polynomial raw path mass, no state or
coefficient oracle, and no exponentially weak readout contrast.

## 1. Form the exact ordered phase graph

Move Clifford gates to the left to write \(U=CW\), where \(W\)
is a product of signed Pauli \(T\)-axis rotations in order from
the actual native list. Clifford tableau conjugations compute
these axes explicitly. Absorb the readout into the signed Pauli
\(R=C^\dagger Z_t C\), and move it to the far left of
\(W^\dagger R W\) by conjugating the left half's axes by \(R\).
The two halves are matched by the original rotations, in
reverse orders. In the phase-free (not necessarily Hermitian)
label convention \(M(x,z)=X^xZ^z\), this yields an exact expression
\[
 O=c_0 M(x_0,z_0)
          \prod_{j=1}^s \big(a_j I+b_j M(x_j,z_j)\big),       \tag{1}
\]
where matrix product order will be the variable order.
The signed Pauli phases are absorbed into the constants and
the folded list has two factors per original \(T\).
For example the native single-qubit \(T\) is
\(\tfrac{1+\zeta_8}{2}I+\tfrac{1-\zeta_8}{2}Z\), so the
coefficient field may be \(\mathbb Q(\sqrt2,i)\) throughout.
The proof also applies to explicit Pauli rotation words over
any fixed exactly computable number field. No gate expansion
beyond the \(O(s)\) factors in (1) is done at this stage.

Define the symmetric zero-diagonal binary matrix \(A\) by
\[
          A_{ij}=A_{ji}=z_i\cdot x_j\quad (i<j).              \tag{2}
\]
It is a directed-order phase made symmetric for cut-rank
calculations, **not** the Pauli anticommutation graph.
Absorb the phase \(z_0\cdot x_j\) from the leading \(M(x_0,z_0)\)
as a sign in \(b_j\). Then a path choosing bits \(u_1,\ldots,u_s\)
has phase \((-1)^{\sum_{i<j}A_{ij}u_iu_j}\), by
\(M(x,z)M(x',z')=(-1)^{z\cdot x'}M(x+x',z+z')\). Its
output basis label on \(|0^n\rangle\) is
\(x_0+\sum_j u_j x_j\).

A binary tree on the \(s\) variables has width
\[
 w=\max_{D\ \mathrm{subtree}}\operatorname{rank}_{\mathbb F_2}
                          A_{\overline D,D}.
\]
This is the standard binary cut-rank interface
([Oum–Seymour rank decomposition](https://sangiloum.github.io/pdf/2006approxfullrev.pdf))
applied to the ordered phase graph. A supplied tree is
verified by elimination. One fully prescribed choice needs
no additional input: pair the two variables of each native
\(T\), then build a balanced interval tree over its chronological
indices, with each pair split into one leaf per occurrence.
A subtree of this specific tree is a union of at most two
intervals of the full folded order. We do not need to solve
the graph's optimal rank-width problem.

## 2. Compute a Fourier sample directly, with no column expansion

For \(v\in \mathbb F_2^n\) let
\[
   F(v)=\sum_{x\in\mathbb F_2^n}(-1)^{v\cdot x}
                                     \langle x|O|0^n\rangle.
\]
This is an **unnormalized** Fourier sample; there is no call
for a normalized amplitude at exponential precision. Using
(1), its exact value is the quadratic partition sum
\[
 F(v)=c_0(-1)^{v\cdot x_0}
     \sum_{u\in\mathbb F_2^s}
        (-1)^{\sum_{i<j}A_{ij}u_iu_j}
         \prod_{j=1}^s f_{j,v}(u_j),
 \quad f_{j,v}(0)=a_j,\quad
       f_{j,v}(1)=b_j(-1)^{v\cdot x_j}.                     \tag{3}
\]
In particular the linear syndrome condition that \(x=0\)
does not appear as a high-rank factor in (3).

Evaluate (3) bottom up in the tree. At node \(D\) keep
one complex sum \(B_D(h)\) of the internal weighted
assignments per external syndrome
\(h=A_{\overline D,D}u_D\). There are at most \(2^w\)
such syndromes, represented by a computed image basis.
Leaf weights are immediate. At two child sets \(D_1,D_2\),
the phase across them
\(u_{D_1}^{\mathsf T} A_{D_1,D_2} u_{D_2}\)
is determined by their two syndromes: replacing either
representative by a kernel vector gives zero pairing with
the sibling. Choose representatives by elimination; multiply
the sums with that sign and add into the parent's restricted
sum of syndromes. Over the root the syndrome is empty.
This requires at most \(2^{2w}\) pairs at a node, and accounts
for all signed cancellations before any quadrature. Matrix
elimination and exact fixed-field arithmetic take polynomial
bit time per pair. To see the bit bound directly, each number
is a sum of at most \(2^s\) monomials in the explicit weights,
each monomial using each factor at most once. A common
denominator over all factors has polynomial bit length,
and the numerator in a fixed number-field basis grows by
at most exponential-in-polynomial size. No approximate
subtraction of nearly equal large path weights is required.

## 3. Only the *actual* mass pays for affine syndrome selection

The Fourier coefficients of the function \(F\) are
\(\langle x|O|0^n\rangle\), hence
\[
 \sum_x |\widehat F(x)| \le \|O\|_{P,1}\le L.                 \tag{4}
\]
Each true Pauli sends \(|0^n\rangle\) to a single basis vector
up to phase, which proves (4) with cancellations already done.
The uniform mean is exactly the physical bias
\(\langle0^n|O|0^n\rangle\). For comparison,
[the earlier anchored-column quadrature](./FactorLowPauliColumnQuadrature.md)
uses computable columns on many stabilizer basis inputs;
here each evaluation is (3), not a basis-column simulation.

Use a deterministic \(\delta\)-biased multiset with
\(\delta=\epsilon/(2L)\). For completeness take a binary
field of order \(Q\ge 1+n/\delta\) rounded to a power of
two and use all \(Q^2\) pairs \(a,b\), with bits
\(v_j=\operatorname{Tr}_{\mathbb F_Q/\mathbb F_2}(ab^j)\).
For any nonzero label the average character bias is at most
\((n-1)/Q\): averaging \(a\) kills all nonroots of the
nonzero label polynomial. Constructing the binary field by
trial irreducibility checks is polynomial in \(Q\).
Then the average of the exact (3)'s has error at most
\(L\delta\) by (4); take its real part and, if desired, convert
to the physical probability. This is ordinary additive
precision and closes the deterministic polynomial algorithm
for this gate-list subclass when \(w=O(\log N)\) and \(L\)
and \(1/\epsilon\) are polynomial. It does not say that the
norm can be recognized without the promise, and gives no
general \(\mathsf{BQP}\) compiler or separation.

## 4. A native family with exponentially dense columns and a nonvanishing tail

Use one output \(t\) and \(m\ge2\) data bits. Put
\(\alpha=1/m\) and first describe the ideal gates
\[
 A_j=\exp(i\alpha X_j/2),\qquad
 B_j=\exp(i\alpha Y_t Z_j/2).
\]
Use chronological blocks \(A_j\) then \(B_j\), for increasing \(j\).
The \(A_j\)'s commute with the other tags' \(B_i\)'s and the \(B_i\)'s
commute with each other, so \(U_{\rm id}=BA\) with products over
the two types. Then
\[
 O_{\rm id}= Z_t\prod_j
   \big(\cos\alpha\,I+i\sin\alpha\,Y_t D_j\big),
 \qquad D_j=A_j^\dagger Z_j A_j
                   =\cos\alpha\,Z_j-\sin\alpha\,Y_j .
\]
For every even set \(K\) of flipped data wires and target row zero,
the corresponding column entry equals
\[
       (\sin^2\alpha)^{|K|}
       \operatorname{Re}\big(\cos\alpha+
                       i\cos\alpha\sin\alpha\big)^{m-|K|}.   \tag{5}
\]
The real factor is uniformly at least \(3/8\): the argument is
at most \(m\alpha=1\) and the modulus is at least
\(\cos^m\alpha\ge3/4\). Thus the actual ideal column has at
least \(2^{m-1}\) nonzero entries. In particular an evaluation
by writing the entire column is not polynomial. The \(K\)
empty value tends to \(\cos1\). The heavy diagonal coefficient
of \(Z_t\) alone tends to 1, while every other diagonal
coefficient is \(O(m^{-2})\). Their **signed sum** changes the
physical bias by a fixed nonzero amount.

This behavior survives a uniform native Clifford+\(T\)
implementation. Use
[Solovay–Kitaev synthesis](https://arxiv.org/abs/quant-ph/0505030)
in a single-qubit alphabet of Pauli-axis \(\pi/8\) rotations
and their inverses to approximate \(A_j\), and to approximate
the \(Y_t\) rotation followed by Clifford-\(\mathrm{CZ}_{t,j}\)
dressing for \(B_j\). The alphabet is dense: it generates the
rotation about \(Z\) and about \(X\), and contains \(\pi/2\)
coordinate Cliffords; equivalently it generates single-qubit
Clifford+\(T\) up to phase. Use error
\(\delta_m=2^{-10m\lceil\log_2(m+2)\rceil}\) per block, reached
with polynomially many native gates and polynomial synthesis
time. The target \(Y_t Z_j\) arises by conjugating \(Y_t\) by
\(\mathrm{CZ}_{t,j}\). All Clifford dressing is uncomputed
within each block, so the actual dressed native axes for
tag \(j\) have labels supported only on \(t,j\); private
\(j\) coordinates occur in no other tag. On the always
computed fold-pair tree, any subtree's chronological
interval splits at most two tag blocks. In a cross-submatrix
only the common \(t\) and these at most two private coordinates
can contribute. In each of the at most two time intervals,
earlier and later complement variables each give an outer
product per coordinate in (2). Thus \(w\le12\).
The individual-pair leaves also have this bound.

Every complete weak block is \(O(1/m)\)-close to identity
(up to scalar phase), so its adjoint Pauli \(1\to1\) norm
is \(1+O(1/m)\). This follows by bounding the difference from
identity per local Pauli in operator norm and then converting
to Pauli mass on the at most two active wires. Within a
partially traversed block the entire native partial unitary
is still on at most two wires and has adjoint mass norm at
most 4. This bounds **every** native readout cut by a
constant, independent of synthesis length. At the final
readout the operator error from the ideal is at most
\(4m\delta_m\), smaller than the lower bound
\((3/8)(4m^2)^{-m}\) in (5). The exponentially many column
entries remain nonzero, and the same operator error bounds
each diagonal coefficient and the physical bias separately.
Thus the signed tail still has constant total effect, not
only approximate numerical sparsity. Both signs of a
constant promise gap are available by appending \(X_t\).

Meanwhile the product of the individual absolute path
weights of the **written folded** Pauli expression is
exponential: each nonempty \(\pi/8\) rotation contributes
\(\cos(\pi/8)+\sin(\pi/8)>1\), and exponentially fine
synthesis of each nonzero small rotation uses a nonempty
word. This is not a lower bound on every possible simplification
of this known source; it shows why (4), not the written
path cost, controls the proposed quadrature. The remaining
unresolved step for general low-mass readouts is a constructive
replacement for the low phase-rank tree, not more accurate
rounding of the individual tiny coefficients.

## Reproduction

Run `python3 verify_factor_phase_rank_quadrature.py` (standard library
only). It checks exact complex partition sums on interleaved tree
cuts against direct Pauli multiplication, the deterministic readout
Fourier averaging bound against the actual endpoint column, and
the dense-column formula with exact rational half-angle rotations.
The native-family extension uses the proved synthesis and cut
bounds, not a claim that the checker performed exponentially
precise synthesis empirically.
