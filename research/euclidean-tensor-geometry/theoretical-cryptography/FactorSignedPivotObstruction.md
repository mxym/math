# When a signed Clifford fault decoder becomes quadratic, and when a gap does not help

The [signed Clifford Fourier normal form](FactorSignedCliffordFourier.md) decodes each cubic phase from local exposed labels with a degree-four Boolean sign on unrestricted path pairs. A fixed nonzero **affine pivot** in the local data difference reduces this to degree two. A promised terminal decision gap, however, does not enforce such a reduction even on the exact nonzero Fourier support of a small physical circuit.

## 1. A local affine pivot gives degree two

Record all three \(d=a+b\) bits using single-wire phase flags, as well as the three pair flags \(k_{ij}=a_i a_j+b_i b_j\). These are only additional \(HH\)-generated classical flags, and every controlled operation is diagonal. Suppose a known nonzero linear form \(\ell\) satisfies \(\ell(d)=1\) on the relevant records at this gate. Choose \(A\in\mathrm{GL}(3,2)\) whose first row is \(\ell\). Applying \(A\) to the two path values transforms \(d,k\) linearly, since every pairwise product of new basis forms is a polynomial of degree at most two in the old coordinates. The change \(F(Aa)+F(a)\) for \(F(a)=a_1a_2a_3\) is quadratic: the alternating volume polarization is invariant under \(A\), as its determinant is one in \(\mathbb F_2\). Its path difference is therefore a known linear form of the exposed labels.

In the new coordinates \(d'_1=1\). Add \(d'\) to the chosen representative \(a'\) if necessary to make \(a'_1=0\), which leaves the pair labels and the sign unchanged. Then \(a'_j+d'_j=k'_{1j}\) for \(j=2,3\), so the cubic phase difference of the new coordinates is exactly \(k'_{12}k'_{13}\). The old phase difference is this quadratic plus the known linear correction. Degree two is sometimes necessary, already with \(d=e_1\) and the two pair labels free.

By contrast, on the nonzero part of a **linear** plane \(\ell(d)=0\), degree three is necessary in general, and sufficient on the whole plane. Transform to \(d=(0,b,c)\). When \((b,c)\ne(0,0)\) the allowed records include exactly
\[
                       k=(s b,\ s c,\ r), \qquad s,r\in\mathbb F_2,
\]
and their cubic phase difference is \(s r\). Indeed \(s=a_1\), with \(k_{23}\) freely varied by \(a_2,a_3\). This sign is cubic in visible bits since \(s=k_{12}+k_{13}+k_{12}k_{13}\) on this domain; the same formula gives zero on the zero-difference record. For a quadratic decoder, its derivative in the freely varying \(r\) would be affine in \((b,c,sb,sc)\) and equal \(s\). On \(s=0\) it must vanish on all three nonzero \((b,c)\), forcing its constant and its two \((b,c)\) coefficients to zero. On \(s=1\) it would then be a linear form equal to one on all three nonzero pairs, which is impossible. The linear correction through \(A\) does not change the minimum degree.

Thus a supplied collection of valid local affine pivots gives a global quadratic sign for the signed comparison. It does not in itself make the sum over the Clifford comparison coefficients tractable. Nor is an affine pivot at every gate known to follow from a general compilation.

## 2. A 48-character counterexample on actual support

Use three data wires numbered \(1,2,3\), input zero, and the displayed source
\[
             H^{\otimes 3},\ \mathrm{CCZ},\ H^{\otimes 3},\
                           \mathrm{CCZ},\ H_1,\ Z_1\text{ readout}.
\]
Apply the ordinary four-flag compiler from the preceding note, with the linear flag on wire 1 in both pads. Let the comparator delete the two source CCZs. Write \(B_1,B_2\) for the random quadratic pads and use \((\beta_{12}^2,\beta_{13}^2)=(b,c)\) for the two raw flags of the second pad incident to wire 1. Propagating the terminal Pauli backwards through that pad and the middle Hadamards gives \(Z_1 X_2^b X_3^c\), apart from a sign from the second linear flag and the middle \(H_1\) fault. The other mentioned faults do not affect this Pauli. To survive the first pad and have nonzero basis expectation after the first \(H^{\otimes3}\), one needs
\[
           (b,c)\ne(0,0),\qquad
           \beta_{23}^1=0,\qquad b\beta_{12}^1+c\beta_{13}^1=1.
\]
Indeed the \(Z\)-label after the first pad is \(e_1+B_1(0,b,c)\), which must vanish on the product \(X\) input. The first pad's intrinsic quadratic sign is zero on these surviving raw masks because \(\beta_{23}^1=0\).

Consequently the comparator has exactly the following 48 nonzero characters, in the order of the displayed gate list:
* the three initial Hadamard bits have character \((0,b,c)\), for any of the three nonzero choices of \((b,c)\);
* the first pad's three pair characters are \((s b,s c,r)\), with \(s,r\) arbitrary, and its linear character is zero;
* the middle Hadamard characters are \((1,0,0)\);
* the second pad's pair characters are \((A,B,0)\), with \(A,B\) arbitrary, and its linear character is one;
* the final Hadamard and all pad-dummy characters are zero.

This follows by taking the Walsh transform of the displayed affine restrictions on the first pad and the equality of the second pad's two flags with the chosen \((b,c)\); the comparator coefficient is \(2^{-4}(-1)^{s+A b+B c}\). The exact equality of supports from the signed normal form applies. On this support the two-gate phase correction is \(s r+AB\) by the local formulas. Fixing \(A=B=0\), the previous derivative argument shows that **no quadratic polynomial in all the exposed character bits** agrees with the phase correction on this actual support. In particular terminal output matching does not remove the cubic obstruction. There is a cubic representative, \((k_{12}+k_{13}+k_{12}k_{13})r+AB\).

Summing the signed coefficients gives the source value \(1/4\): the sum over \(r\) forces \(s=0\) and contributes two; the sum over \(A,B\) then contributes \(2(-1)^{bc}\), and the sum of these signs over the three \((b,c)\)'s is one.

## 3. The obstruction survives a standard decision margin

Keep the old output wire \(u=1\), prepare a fresh selector \(v\) by \(H\) on zero and a fresh target \(t\) in zero, apply Toffoli with controls \(v,u\) to \(t\), and read \(Z_t\). This is an ordinary circuit by \(H_t\,\mathrm{CCZ}(v,u,t)\,H_t\). The ideal expectation is \((1+1/4)/2=5/8\). Apply the same four-flag compiler to the new CCZ in order \((v,u,t)\), and keep all earlier flags.

In the comparator of the boosted circuit, denote its new \(v,t\) and \(u,t\) quadratic flags by \(\sigma,\tau\). The other new diagonal phases are on the two controls, hence irrelevant to this basis-diagonal controlled readout. If \(\eta\) is the fault immediately after the first target Hadamard, the comparator readout is
\[
   (-1)^\eta {\bf1}_{\sigma=0}
           \big({\bf1}_{\tau=0}+{\bf1}_{\tau=1}\,g_0(w)\big),
\]
where \(g_0(w)\) is the old comparator. This follows by reading \(X_t\) after the conditional diagonal phases on its \(|+\rangle\) preparation and averaging the independent fair selector. Its label at the new \(\eta\) is one; fix all other new character bits to zero, including the two flag characters \(\sigma,\tau\). Averaging those flags gives \((1+g_0(w))/4\), so each old nonzero supported character extends to a new supported character in this fixed affine slice, with coefficient one fourth of the old one. All 48 old supported characters are nonzero, due already to the middle \(H_1\) sign. The new CCZ decoder is zero on this slice, since all its pair-character bits are zero. Hence the old cubic obstruction survives the restriction. A quadratic decoder on the full boosted support would restrict to a quadratic decoder on the old support, which is impossible.

This rules out an automatic quadratic simplification of the signed decoder from the terminal decision promise in this normal form. It is not a lower bound on aggregation methods using different representations, or on compiling this simple circuit into an equivalent one that has a simpler solution. In particular it does not resolve P versus BQP.

Run `python3 verify_factor_signed_pivot_obstruction.py` in ordinary mode for an exact 48-label formula check and a literal finite quadratic-obstruction test.
