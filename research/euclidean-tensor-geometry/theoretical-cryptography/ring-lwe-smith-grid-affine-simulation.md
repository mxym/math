# Bit-exact null preservation for declared affine Gaussian torus steps

Proofs about continuous Ring-LWE often say that real numbers are represented at sufficiently high precision. We give a finite-bit theorem for one elementary part of such comparisons: a **declared** integer affine map of a torus with an independently added, known Gaussian. Matched input and output grids make the null output **exactly** uniform, even if the integer map is not onto modulo any chosen working modulus. On a specified Gaussian input family the approximation error depends on the covariance of the affine input image before added noise, not separately on the size or divisibility of the integer map.

## 1. Model and result

Take integers \(r\ge d\ge1\), \(q\ge2\), and a supplied full-row-rank integer matrix \(D\in\mathbb Z^{d\times r}\). We compare a mathematical affine channel on tori,
\[
                 x\ \mapsto\ D x+b+Z \pmod{\mathbb Z^d},                   \tag{1}
\]
where \(b\) is a supplied rational vector and \(Z\) is an independent centered Gaussian of supplied rational positive-semidefinite covariance. The input law is either Haar on \(\mathbb T^r\), or a known-covariance wrapped Gaussian with positive-definite rational covariance \(\Sigma\) and an arbitrary translated center. The uniformity of our estimate in the center is a mathematical property, not a procedure to find that center. These are standalone forward channels, not inverse problems or tests against a system.

Let \(U D V=[S\ 0]\) be a [Smith normal form](https://doi.org/10.1137/0208040) with multipliers \(U,V\) unimodular and \(S=\operatorname{diag}(s_1,\ldots,s_d)\), \(s_i\ge1\). All are computable in polynomial bit time without factoring any modulus. The declared output coordinates are \(U y\), and the active input coordinates are the first \(d\) coordinates of \(V^{-1} x\). Choose any working grid count \(m\ge3\) divisible by \(q\). In active input coordinate \(i\) record its index in \(s_i m\) equal circular bins; in output coordinates record \(m\) equal bins. Thus the chart is part of the specified bit experiment, not changed using a sampled response.

**Theorem.** There is a fair-bit stochastic procedure on the finite input indices, whose output is on the \(m^d\) element grid. Its time-bounded version, for any \(P\ge1\), takes time polynomial in the supplied binary lengths, \(\log m\), and \(P\), and satisfies:

1. On the Haar input, its output is **exactly uniform** on the finite output grid. On every input index, its law commutes exactly with translations of the incoming and outgoing torus coordinates by the corresponding \(q\)-grid shifts. This includes shared factors between the \(s_i\), \(m\), and \(q\).
2. For the given Gaussian input family, its output law is within TV
   \[
           C m^{-2}\operatorname{tr}\big((U D\Sigma D^{\mathsf T}
                                                U^{\mathsf T})^{-1}\big)
                   +2^{-P}                                                 \tag{2}
   \]
   of the declared discretization of (1), uniformly in the translated center. Taking \(\log m\) larger by \(O(P+\log(1+\operatorname{tr}[(UD\Sigma D^{\mathsf T}U^{\mathsf T})^{-1}]))\) than \(\log q\) suffices for error \(O(2^{-P})\). The trace is a computable supplied-data quantity; there is no assumption on numerical eigenvalue sizes.
3. An untruncated version generates exactly the finite law of the particular positive reconstruction described below, in expected polynomial bit time. The \(m^{-2}\) term is the difference between that reconstruction and the continuous target, not an assertion of equality with the target.

The same bounds can be conditioned and averaged over any independent shared input covariance choice, or added over a declared finite batch. This statement concerns the one affine step and its chosen charts; it does not assert that charts for an arbitrary adaptive reduction all coincide, that arbitrary continuous oracles accept the encodings, or that an entire quantum reduction becomes classical.

## 2. The exact finite affine identity

Use bins indexed from zero with centers \(c_i=(i+1/2)h\bmod1\), \(h\) the bin spacing. The reconstruction from one index is center plus a triangular dither on \([-h,h]\) with density \(h^{-1}(1-|u|/h)_+\) on the line, then wrapped. Equivalently the dither is \(h(U_1-U_2)\) for independent uniforms \(U_1,U_2\) on \([0,1]\). This is a positive kernel. The equal-weight average of its centered hats is Haar, since the piecewise-linear hat functions sum to one on every interval between centers.

In active input coordinate \(i\) the reconstructed point is
\[
                         (I_i+1/2)/(s_i m)+\Delta_i/s_i,
\]
where \(\Delta_i\) are now independent triangular dithers at spacing \(1/m\), **independent of every input index**. After the Smith-diagonal multiplication, the reconstructed affine output in declared coordinates is therefore
\[
                          I/m+\mathbf1/(2m)+\Delta+U b+U Z
                                 \pmod{\mathbb Z^d}.                       \tag{3}
\]
The integer index vector \(I\) may have different moduli \(s_i m\) across its components, but \(I/m\) in (3) depends only on \(I\bmod m\). Hence the finite output is exactly
\[
               I\bmod m+W\bmod m,\qquad
               W=Q_m\big(\mathbf1/(2m)+\Delta+U b+U Z\bmod1\big),           \tag{4}
\]
where \(W\)'s law is independent of \(I\). The finite procedure samples an exact or \(2^{-P}\)-accurate approximation to this one stipulated innovation \(W\).

If the input is Haar, its active indices are independent uniform on the rectangular grids of sizes \(s_i m\); their reduction modulo \(m\) is independent uniform. Thus (4) is exactly uniform for **any** independent choice of the innovation law, including the time cutoff discussed below. No postselection on a possibly rare residue class is required. Likewise shifting an active torus input by \(g/q\) shifts its indices by \((s_i m)g_i/q\); reducing modulo \(m\) gives precisely the declared output index shift \((m/q)s_i g_i\), so the finite kernel is exactly equivariant. The unimodular chart changes preserve the \(q\)-grid as a subgroup. Both algebraic properties hold even for nonunit \(s_i\bmod q\) and for composite \(q\).

## 3. A second-order approximation that cancels the scales

We record a one-dimensional positive reconstruction estimate. For any smooth periodic density \(f\) with integrable second derivative, let \(Q_h\) be bin quantization and \(K_h\) the triangular-hat reconstruction with spacing \(h\). Then
\[
                \|K_hQ_h f-f\|_1\le C h^2\|f''\|_1 .                     \tag{5}
\]
Indeed the reconstruction is the piecewise-linear interpolant of the **cell averages** at the centers. Split its error into the interpolation error for \(f\)'s center values and the error incurred by replacing those values by cell averages. On a center-to-center interval the interpolation error is the Green-kernel integral of the second derivative with zero endpoint values. Its \(L^1\) norm is at most \(h^2\) times the \(L^1\) norm of the second derivative on that interval. For each average error, integrate Taylor's formula about the center; the signed linear term cancels, and the error is bounded by \(C h\) times the second-derivative integral over that cell. Weight by the \(L^1\) norm \(h\) of its hat and sum. These estimates are unaffected by the circle wrap. They extend to smooth densities depending on other coordinates by integration in those coordinates.

Each coordinate reconstruction is a Markov operator on densities, hence an \(L^1\) contraction. Apply the one-coordinate operators telescopically, whether or not the underlying input coordinates are independent. With possibly different spacings \(h_i\) and density \(f\) in \(d\) dimensions,
\[
                  \|(\prod_iK_{h_i}Q_{h_i})f-f\|_1
                             \le C\sum_i h_i^2\|\partial_{ii}f\|_1.         \tag{6}
\]
For a real Gaussian of positive covariance \(M\), the \(L^1\) norm of the \(ii\) derivative is at most \(2(M^{-1})_{ii}\). In fact the second derivative is its density times \(((M^{-1}x)_i)^2-(M^{-1})_{ii}\), giving the bound by the Gaussian second moment, after recentering. Periodization cannot increase that norm, by the triangle inequality on a fundamental cell. Thus (6) applies uniformly to a wrapped Gaussian with any translate.

Take \(M\) to be the upper-left \(d\times d\) covariance block of \(V^{-1}\Sigma V^{-\mathsf T}\). The inactive coordinates are irrelevant for the affine step and need not be reconstructed. Since \(h_i=1/(s_i m)\), the right side of (6) is bounded by
\[
  C m^{-2}\sum_i \frac{(M^{-1})_{ii}}{s_i^2}
              = C m^{-2}\operatorname{tr}((S M S^{\mathsf T})^{-1})
              = C m^{-2}\operatorname{tr}((U D\Sigma D^{\mathsf T}
                                                  U^{\mathsf T})^{-1}).    \tag{7}
\]
It is the **scale matching** that cancels the separate Smith multipliers. Apply the affine channel and output quantization to both the actual input and its positive reconstruction. These are Markov maps, including independent added error, so they preserve the upper bound in TV. Approximating \(W\)'s law by at most \(2^{-P}\) then gives (2). The operator estimate also applies conditionally to any shared choice of covariance for which the indicated trace is bounded, and mixture averaging gives the asserted extension.

## 4. Real-free generation of the finite innovation

Here is why (4) is a bit algorithm rather than a new assumption about real sampling. A rational Gaussian covariance, including a singular positive-semidefinite one, has a pivoted rational \(L D_0 L^{\mathsf T}\) factorization with diagonal \(D_0\ge0\). Zero pivots in the remaining positive-semidefinite form have zero row and column, so they can be dropped. Rational intermediate bit lengths are polynomial in the input length (use rational elimination and determinant bounds). The innovation's Gaussian part is obtained mathematically by taking a standard real independent Gaussian vector, multiplying each coordinate by the square root of its diagonal value, and applying the rational \(L,U\). Only the output bin labels are needed.

Generate continuous uniforms lazily from independent streams of fair bits. Produce the Gaussian coordinates mathematically by the usual [Box–Muller](https://doi.org/10.1214/aoms/1177706645) pairs \(\sqrt{-2\log v}\cos(2\pi w)\), \(\sqrt{-2\log v}\sin(2\pi w)\) from independent uniforms \(v,w\), and produce the two uniforms in each triangular dither as above. Use interval arithmetic to determine all rounded labels. We give a uniform tail for the needed precision. At refinement stage \(h\), arrange an absolute coordinate uncertainty at most
\[
                       \rho_h=2^{-(h+10)}/(d m^2)
\]
except on a probability \(O(d\,2^{-h})\). Indeed exclude \(v\) within \(2^{-h-O(1)}\) of 0 or 1, which occurs with at most that probability (allow a uniformly comparable guard band for uncertain endpoints). On the remaining region the derivatives of the Box–Muller expressions are bounded by \(2^{O(h)}\) and their values by \(O(\sqrt{h+1})\). The rational matrix operator norms and covariance square roots have binary size bounded by a polynomial in the supplied data. Thus polynomially many bits in \(h\), the input lengths, and \(\log m\) give the requested uncertainty by ordinary convergent series and range reduction; the possible large numerical values still have polynomial binary height. No conditioning on a sampled bin is needed.

Each scalar dither has wrapped density bounded by \(m\) for \(m\ge3\), independently of the Gaussian and other innovation coordinates. After independent Gaussian addition its scalar marginal still has that bound. On the circle the union of all \(m\) intervals of radius \(\rho_h\) about bin boundaries has Haar length at most \(2m\rho_h\). Thus the chance that any exact innovation coordinate lies too near a bin boundary is at most \(2d m^2\rho_h\). The probability any label remains undecidable at stage \(h\) is bounded by \(O((d+1)2^{-h})\) using the two preceding estimates. In particular ties at exact boundaries have probability zero, even for a singular added Gaussian, because the independent triangular dither is present. The refinement procedure has expected polynomial bit time, and its exact finite output has precisely the law of \(W\) in (4). Capping the stages at \(P+O(\log(d+2))\) using sufficiently large constants and using any fixed innovation on timeout changes its law by at most \(2^{-P}\), while leaving exact uniformity on the Haar input and exact grid equivariance intact. This proves the time-bounded statement.

## 5. Relation to known reduction components

[PRSD, §2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) states a sufficiently high real precision convention. [The LPR toolkit](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) uses lattice-translation-equivariant discretization in concrete ring reductions. Gaussian affine transformations and addition of a compensating known Gaussian are established operations; we do not claim those principles. The positive scalar hat estimate is also used for the [quantized wrapped experiment](ring-lwe-quantized-experiment-deficiency.md), there for a different question about reconstruction accuracy and a product experiment. The additional facts here are (4) for matched Smith grids, an **exact** Haar-null law even after time capping and for nonunit multipliers, and the cancellation of separate scale dependence in (7) for anisotropic input. The elementary bit theorem thus covers a declared sampling/arithmetic subroutine of abstract continuous comparisons under its stated chart assumptions. It does not implement the learning oracle, the hidden-offset manipulations of a hardness reduction, or any end-to-end reduction or procedure on a concrete scheme.

## 6. One fixed bit encoding for a finite family of declared maps

There is also a version without per-map input or output coordinate charts. Let a finite supplied family \(\{D_j\}\) consist of full-row-rank integer maps with the same input dimension \(r\), possibly different output dimensions, and take the same ordinary output grid count \(m\) in their original coordinates. Choose an integer \(R_0\) divisible by every nonzero Smith invariant of every \(D_j\), for example their product, and allow any further integer refinement of \(R_0\). Use **one** ordinary input grid count \(M_0=mR_0\) in all \(r\) original coordinates, for every map. Then:

* the finite procedure for any declared member of the family outputs exactly the uniform law at the Haar null and commutes with the \(q\)-grid shifts, including after its time cutoff;
* its error for the Gaussian input family is at most \(C M_0^{-2}\operatorname{tr}(\Sigma^{-1})+2^{-P}\) in TV;
* all preprocessing, and a single capped call on any member, have polynomial bit time in the family description, \(\log M_0\), and \(P\). There is no requirement to factor \(R_0\). Each call is a single mapped sample; this does not assert independence between separately reconstructed uses of the same encoded sample.

Here the expense of one common encoding is the extra bit length of the shared multiple, rather than the scale cancellation for a single chart in (7). Its bit length is polynomial in the listed matrix sizes, since the Smith invariants have polynomial bit lengths. Dyadic refinement can also enforce the stated TV accuracy for any supplied covariance. One can equivalently start with a supplied multiple certified to cover the declared maps; the reasoning for an individual call does not enumerate other maps.

To prove the exact properties, write \(D\) for the chosen map and \(I\) for the input bin vector modulo \(M_0\). The common positive reconstruction is \(I/M_0+\mathbf1/(2M_0)+\Delta_0\) with independent triangular dithers at spacing \(1/M_0\). Compute the modular residue \(u=D I\bmod M_0\) with entries in \([0,M_0)\), and write by ordinary coordinatewise division
\[
                            u= R_0 j+v,\qquad
                  0\le j_i<m,\quad 0\le v_i<R_0 .
\]
Thus the declared output has the form \(j+W_v\pmod m\), where
\[
              W_v=Q_m\big(v/M_0+D(\mathbf1/(2M_0)+\Delta_0)+b+Z\bmod1\big)
\]
depends on \(v\) but not on \(j\). For a Haar input, \(u\) is uniform on \(H=\operatorname{im}(D\bmod M_0)\). This image contains the full subgroup \(R_0(\mathbb Z/m)^d\). Indeed in an integral Smith chart the equation \(D x=R_0 h\) has an integer solution for every \(h\in\mathbb Z^d\), since each Smith invariant divides \(R_0\). It follows that conditional on any attained \(v\), \(j\) is exactly uniform on the whole output grid. Adding any independently generated approximation of \(W_v\) conditional on \(v\) preserves that law exactly. An input \(q\)-shift changes \(u\) by \((M_0/q)Dg\) modulo \(M_0\), a multiple of \(R_0\) since \(q\mid m\), so \(v\) is unchanged and \(j\) translates by the exact prescribed output shift.

Formula (6), now with common spacing \(1/M_0\) directly in the original input, gives the asserted reconstruction error. For finite-bit generation use the same lazy dither and Gaussian expressions as before. Every row of a full-row-rank \(D\) has a nonzero integer entry \(a\). Conditional on the other dither coordinates, the corresponding contribution to that output coordinate is a scalar triangular dither scaled by \(|a|\ge1\). Its wrapped density is at most \(2M_0+3\), since its line support has length \(2|a|/M_0\) and its line height is at most \(M_0/|a|\). This uniform bound survives the other independent dithers and added Gaussian. Consequently output bin boundaries have the same exponentially small unresolved probability if the absolute precision in §4 is tightened to \(O(2^{-h}/[dm(M_0+1)])\), still with polynomially many bits. A fallback chosen from \(v\) alone retains both exact algebraic properties. This finishes the common-grid version.
