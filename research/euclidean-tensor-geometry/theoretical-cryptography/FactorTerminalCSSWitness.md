# A short obstruction to noncoordinate Fourier charts for the four-bank detector

The exact [three-bank permutation detector](FactorTerminalPermutation.md)
on the frozen 18-wire, 10-bank word can be used in two local charts,
53186 and 53194. Its proof did not rule out a monomial detector
*returning* after a fourth bank using a noncoordinate chart. Starting
from either of those two charts, that extension is impossible in
**every CSS Fourier basis**. In fact, the actual four-bank effect \(O\)
has operator distance at least \(1/16\) from every unitary monomial in
such a basis. The certificate uses only six exact (nonzero or
different) matrix entries of adjoint Pauli images, not a search over
affine coordinate changes or the true input state.

## Format and robust local tests

Let \(W\le\mathbb F_2^n\) be arbitrary. Fourier-transform the directions
of \(W\) in any linear coordinate system splitting off \(W\).
Equivalently, the basis vectors are the normalized additive characters
on each affine coset of \(W\). They may be reordered or individually
rephased. The full matrix algebra diagonal in this basis is
\[
\mathcal D_W=\operatorname{span}\{X^u Z^v:u\in W,\ v\in W^\perp\}.
\]
Each matrix in \(\mathcal D_W\) has nonzero entries only on
displacements in \(W\), and every two members commute. This covers
noncoordinate subspaces, including entangled CSS bases. It does not
include general stabilizer bases with a quadratic phase on the cosets.

If \(P\) is unitary monomial in this basis, \(PAP^\dagger\in\mathcal
D_W\) for all \(A\in\mathcal D_W\). For any norm-one \(A\), writing
\(\delta=\|O-P\|_{\rm op}\) gives
\[
\|OAO^\dagger-PAP^\dagger\|_{\rm op}\le 2\delta.
\]
Consequently:

1. If an entry of \(OAO^\dagger\) has absolute value at least
   \(\eta\) for \(A\in\mathcal D_W\), then its displacement belongs
   to \(W\) whenever \(2\delta<\eta\).
2. If \(A=X^u\) with \(u\in W\), then every pair of entries of
   \(PAP^\dagger\) related by the simultaneous row/column shift
   \(u\) is equal, by commutation with \(X^u\). The corresponding
   entries of \(OAO^\dagger\) differ by at most \(4\delta\).

## The actual readout, and the six entries

Index wires from zero and use little-endian binary masks. The true
four-bank effect is the physical target observable pulled back through
banks 9, 8, 7, 6 in that order (zero-based). After the known
three-bank permutation \(P_3\), it is \(O=G_6^\top P_3G_6\). The
witness below uses only labels with bit 5 zero, an invariant slice of
this effect in each of the two stated charts. Both charts give the
same numbers on the queried matrix entries. Write \(M=64O\) on this
slice, \(B_{u,v}=M X^u Z^v M\), and \(z_a=(-1)^{v\cdot a}\); thus each
listed entry of \(B\) is at scale \(2^{12}\).

| \(u\) | Column \(x\) | Row \(y\) | \((B_{u,v})_{y,x}\) | Use |
|---:|---:|---:|:---|:---|
| 0 | 262047 | 129439 | \(256(z_{262047}-z_{261535})\) | General \(v\) |
| 0 | 262047 | 129951 | \(256(z_{261535}-z_{262047})\) | General \(v\) |
| 512 | 102996 | 251476 | \(512\) at \(v=0\) | Force a displacement |
| 512 | 102996 | 235092 | \(-1536\) at \(v=0\) | Force a displacement |
| 16384 | 262047 | 78239 | \(768\) at \(v=0\) | Shift test |
| 16384 | 245663 | 94623 | \(-768\) at \(v=0\) | Shift test |

Suppose \(\delta<1/16\).

* For \(v\in W^\perp\), the observable \(Z^v\) is diagonal in the
  candidate basis. If \(v\cdot512=1\), the first two entries both
  have actual magnitude \(512/4096=1/8\). Both displacements would
  have to lie in \(W\), yet their XOR is 512 and has \(v\)-parity
  one. Thus \(W^\perp\subseteq512^\perp\), i.e. \(512\in W\).
* Now \(X^{512}\in\mathcal D_W\). The next two entries have
  magnitude at least \(1/8\) after unscaling. Their displacements
  lie in \(W\), and their XOR is 16384, so \(16384\in W\).
* The last two entries compare \(O X^{16384}O^\dagger\) and its
  simultaneous row/column shift by 16384. Their difference is
  \(1536/4096=3/8\), larger than \(4\delta<1/4\). This is impossible.

This handles the whole four-bank effect, not gate-by-gate transport
through the fourth bank, and the monomial \(P\) may use arbitrary
complex phases. A uniform operator-norm substitution at \(0.05\)
bias precision is therefore unavailable within this chart family.
This **does not** rule out \(0.05\) error specifically on the actual
prepared input, nonmonomial reductions, non-CSS charts, CSS bases in
arbitrary other starting frames, or yet earlier endpoint returns. It
is not a result on 15/16 and not a universal complexity lower bound.

## Exact replay

Run `python -B verify_factor_terminal_css_witness.py` in this directory.
The verifier reconstructs the frozen matchings, verifies **every**
last-three-bank column it queries against independently applied literal
local Walsh kernels, and obtains the six sparse two-copy entries by
integer intersection of the actual four-bank columns. The result
requires 384 queried last-three-bank columns and 18 four-bank columns
in total across both charts; there is no dense original state or
operator and no reference expectation. This is a gate-only
preflight rejecting a proposed fourth-bank window, not a replacement
end-to-end solver.
