# Size 76 and maximum hyperplane width 46: every H46 has an anisotropic A31 pencil

Author: Zhang, Yongxian.

Let S be a 76-point binary Sidon set in \(\mathbb F_2^{12}\) in which the actual greatest affine eleven-section has exactly 46 points. Every actual 46-point eleven-section contains an actual 31-point affine ten-section. For this section the four physical parallel ten-banks the sizes are \(31,15,15,15\). The normals to the three true 46-sections in this pencil form the nonzero part of an anisotropic plane for the ambient quadratic restricted to \(g^\perp\), where \(g=\bigoplus S\). This in particular excludes restricted rank zero, and excludes rank two with zero radical restriction and hyperbolic nondegenerate quotient. It does not exclude all size-76 sets.

## 1. Every genuine H46, not only an optimally chosen section

Any actual affine ten-section of width a in S has three parallel companions each of width at most \(46-a\), because its union with any one companion lies in an actual affine eleven-section. Thus \(76\le a+3(46-a)\), hence \(a\le31\).

Now fix an **arbitrary** actual 46-point eleven-section H. Suppose that each of its own ten-sections has width at most 30. By the same four-companion geometry *inside H*, an actual width c in an affine nine-flat satisfies \(46\le c+3(30-c)\), hence \(c\le22\). The pinned standalone [Q22 local theorem](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/q22/README.md) excludes \(c=22\) inside any Sidon H46 of ten-cap 30, so the local nine-cap is at most 21.

The remaining local top ten-width is now disposed of by three separate arguments:

* At most 28: affine evaluation in the eleven-space gives a binary \([46,12,\ge18]\) code (or the Sidon set fails to affinely span and has a ten-section containing all 46 points). This parameter is impossible by the residual Jaffe deduction explicitly given in [upper79, “Independent compression through a classical code theorem”](https://github.com/mxym/math/blob/1b0d053b4eca9c8c0fe364673cbaa7df06a2d574/research/theory-2026-11-20/binary-sidon-twelve/upper79/README.md#independent-compression-through-a-classical-code-theorem). The primary coding result is [Jaffe, Optimal binary linear codes of length ≤30](https://doi.org/10.1016/S0012-365X(99)00135-1).
* Exactly 29: [upper79, assertion (I)](https://github.com/mxym/math/blob/1b0d053b4eca9c8c0fe364673cbaa7df06a2d574/research/theory-2026-11-20/binary-sidon-twelve/upper79/README.md) is precisely the standalone exclusion of a 46-point Sidon subset of dimension eleven whose greatest ten-section has width 29. Its physical search takes only these local assumptions.
* Exactly 30: take a true A30 in this H. Its true nine-cap is at most 21; [fixed T20/K9/K8-low inputs](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/proof.md#fixed-external-and-computational-inputs) force a genuine 21+9+8+8 split, with exact true peak normals. The [upper76 four-physical-bank and full ledger clauses](https://github.com/mxym/math/blob/428c93aeaf4d984774200976bb45bb069ece34b2/research/theory-2026-12-12/sidon12-upper-76/README.md#the-four-physical-banks) use only H46, the actual A30, ten-cap30 in H, and nine-cap21 in H. For actual peak span up to9 K8-low supplies the local rejection. For peak rank10 the complete 738-source computation covers the four banks. The published size77 reduction is only one previous way of producing these premises; no size77 ambient hypothesis or polarization condition is used in this local rejection.

This exhausts the assumption cap10≤30 in the chosen H, so it contains a true A31. Since \(76-31=45\), and each companion has at most \(46-31=15\), all three companions have size exactly 15.

## 2. Actual anisotropic pencil and rank consequences

Translate the A31 bank to quotient label \(00\). Let \(u,v\) be the independent frequency normals of its underlying ten-space. The four bank counts \(31,15,15,15\) imply each of the three nonzero frequencies \(u,v,u+v\) has Walsh coefficient \(+16\) in this normalization, and the corresponding 46 side contains the A31. Without this normalization their signs can differ; their absolute values remain 16 and all three hyperplanes are actual.

For any frequency w define \(k(w)=(76-W(w))/2\), and \(q(w)=\binom{k(w)}2\bmod2\). Its polarization is
\[
\beta(w,w')=\sum_{x\in S}(w\cdot x)(w'\cdot x)+(w\cdot g)(w'\cdot g).
\]
Let \(F=g^\perp\) if \(g\ne0\), and take \(F=\mathbb F_2^{12}\) if \(g=0\). In the latter case it is the full ambient polarization, not a restricted rank on an eleven-space. Each pencil frequency \(w\) has \(k(w)=30\) in the normalized coordinates (or 46 without orienting its actual 46 side). Both have even parity and \(\binom{k(w)}2\) odd. Since \(w\cdot g=k(w)\bmod2\), every w lies in F; \(q(u)=q(v)=q(u+v)=1\). Thus \(\beta(u,v)=1\), and the plane they span is anisotropic.

The original H is one of the three 46-sides through the chosen A31. Hence every actual H46 normal lies in some such plane and is not in \(\operatorname{rad}(\beta|_F)\). In particular the rank of \(\beta|_F\) is positive. If this rank is 2 and \(q\) is zero on the radical, q descends to its two-dimensional nondegenerate quotient. The actual anisotropic plane maps isomorphically to that quotient (its polar form is nonsingular). Therefore the quotient must be elliptic, not hyperbolic, in this rank-two subcase. If the radical restriction is nonzero, the quotient quadratic is not well defined: this argument does **not** discard rank two there.

## 3. Alignment in the remaining centered phase (no further exclusion claimed)

When \(g=0\) and the ambient rank is exactly 2, a true A31 plane is complementary to the radical. Use its two normal coordinates for the four labels and use a basis of the radical for the ten common coordinates. Write \(a_i\) for the XOR in the common coordinates of the genuine bank at label i. The mixed Gram blocks vanish, giving \(a_1=a_3\), \(a_2=a_3\); total XOR zero then gives \(a_0=a_3\). All four banks have odd size, so one actual common translation by that XOR makes every bank XOR zero and preserves q. If the radical restriction is also zero, each base-frequency lift has one \(q=0\) and three \(q=1\), with genuine Walsh palettes \(\{\pm4,\pm12\}\) and \(\{0,\pm8,\pm16\}\) away from the principal row. This last typed real alignment is not asserted for \(g\ne0\) or for nonzero radical restriction.

