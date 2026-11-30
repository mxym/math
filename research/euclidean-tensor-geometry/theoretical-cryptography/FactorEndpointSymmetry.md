# Endpoint-only obstruction for the two frozen matching periods

Both frozen nonflat circuits repeat the same three-bank period
\[
 T=K D_2 K D_1 K D_0,\qquad K=H^{\otimes n},
\]
on the physical plus seed \(v=|+\rangle^{\otimes n}\). The final bank appears after \(T^5v\) or \(T^3v\). We show:

* Any unitary monomial in the computational basis that commutes with \(T\) and fixes the input ray is scalar.
* The same holds for any unitary monomial in the **Fourier basis** that commutes with \(T\) and fixes the input ray. In particular every Clifford with those two properties is scalar.

There is **no requirement on the intermediate conjugated operator** at any time within the period. Thus this is stronger than [step-by-step monomial transport](FactorMonomialTransportObstruction.md) in the two listed bases. It does not rule out arbitrary non-Clifford endpoint symmetries in other bases, symmetries that move the input ray, or approximate quotienting.

## 1. Endpoint signatures and exact arithmetic

Normalize a candidate symmetry by a global phase so that \(Vv=v\). If \(V\) commutes with \(T\), it fixes all vectors \(T^\ell v\), including negative powers. As the period is real orthogonal, moving backwards uses \(T^T\) exactly.

In the computational basis a monomial \(V\) fixing the full-support constant plus vector has no entry phase at all after that normalization. It can therefore permute only coordinates sharing the same tuple of amplitudes in \(Tv,T^{-1}v,T^2v,T^{-2}v\). A single coordinate tuple class must be fixed. Our certificate shows there are no nonsingleton classes in this basis.

In the Fourier basis the seed is \(e_0\). A monomial maps \(|x\rangle\) to \(f(x)|\pi(x)\rangle\). On any coordinate supported by any fixed real probe, \(f(x)\) must be real and equal to \(+1\) or \(-1\), and the same signed correspondence holds for every probe. Thus one may label coordinates by a common-sign class of their real-probe tuple. If every nonzero coordinate is classified in a unique class, the permutation is identity there and the local phase is one. A singleton with a nonzero witness also permits an **anchor**: its basis vector is itself fixed, so \(T\) applied to that basis vector gives one more fixed probe. This does not assume the anchor is a second initial state of the circuit.

For exact verification, drop the common positive powers of \(\sqrt2\) for each probe and use the integer Walsh \(W=2^{n/2}K\). With \(\widetilde T=W D_2 W D_1 W D_0\), the two bases share all four main probes: the Fourier-coordinate coefficients are just \(W\) times the computational integer coefficients, up to an irrelevant column scale. Use signed residues modulo \(p=2147483647\), reducing after each bank. No signed int64 transform temporary overflows because \(2^n p<2^{49}\) here. A nonzero residue is a certificate of a genuinely nonzero coefficient. Replacing the exact tuples by residue tuples can merge classes but cannot split a symmetry class. For a common-sign tuple choose the representative whose first nonzero residue lies in \(1,\ldots,\lfloor p/2\rfloor\), retaining zero if all residues vanish.

The implementation deterministically folds residue tuples into unsigned 64-bit integer words for faster sorting. This is not an assumption about hash collision probability: equal necessary labels always fold to equal words. A claimed singleton fact is verified by **distinctness of those words**; any collision can only prevent a successful certificate, never create a false singleton.

## 2. Frozen result

The one-period count uses both signs of the period power; the two-period count uses all four signed powers. The Fourier counts also include the known Fourier seed. All probes and the choice of anchor are computed from the specified bank tables.

| Wires / banks | Computational 1 / 2 periods | Fourier 1 / 2 periods | Fourier anchor | Final Fourier classes / support coverage |
|---|---:|---:|---:|---:|
| 15 / 16 | 2,579 / **32,768** | 232 / 32,765 | \(e_1\) | **32,768 / 32,768** |
| 18 / 10 | 11,385 / **262,144** | 1,530 / 262,138 | \(e_1\) | **262,144 / 262,144** |

The anchor was chosen as the least nonzero supported singleton after the four probes; it was index 1 in both fixtures. In the final Fourier columns, the distinct classes and full coverage are exact. No leg on the original seed reaches \(T^3v\) or \(T^5v\); the extra anchor probe uses just one period. The test never uses the final measured observable or any known bias. The verifier separately checks 16 small period tables against exact integer matrix products in both orientations, including conversion between bases.

To see the Clifford implication, the signed stabilizer group of \(v\) is exactly the set of all \(X(a)\) with positive sign. A Clifford fixing \(v\)'s ray carries this group to itself. Its joint eigenspaces are one-dimensional and form precisely the Fourier basis, so that Clifford must be monomial in the Fourier basis. It was therefore covered by the second distinctness certificate, even if it is not computational-basis monomial.

Representative end-to-end verification was about 0.07 / 0.61 s, including matching generation, residue probes, conversion, anchor validation and sorting. This is a diagnostic, not production use of a symmetry: it finds **no** reduction here and still uses exponential-size arrays. It suggests changing to a genuinely different middle representation rather than pursuing an input-preserving Clifford endpoint orbit quotient.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_endpoint_symmetry.py --test**.
