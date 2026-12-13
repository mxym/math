# The Type II double-twelve profile must have all three cross weights sixteen

Keep the hypotheses of the [cross-histogram dichotomy](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md): a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, 36+40 split, projected 40-side rank two, λ=1/8, Z empty, L nonconstant. Assume **Type II with physical sizes 12,12,8,8**. We exclude the cross-weight case (16,16,24) in order of label differences 1,2,3. This does not exclude (16,16,16).

Suppose the 24 case holds. Write qᵢ=Fᵢ/4 modulo two for each ordinary projected cell transform, including the principal position. Use the **linear** coordinates (y,b) of [the ordinary peak table, §§1–4](https://github.com/mxym/math/blob/b7d183ed7f88edbd78b33812bf1d84b1242e836d/research/theory-2026-12-13/sidon12-type-II-twenty-four-peak-table/README.md), with y four-dimensional and b=(l,w). The two twelves are N and Y, where Y is either H or D. Consider

    A_Y = q_N + q_Y.

By equation (2) of the dichotomy, this is f₂+f₃ when Y=H, and f₁+f₃ when Y=D (since q_N+q_D=q_H+q_C). In both cases the disjoint supports give weight 40. By §3 there, A_Y depends only on y. On the four-space it therefore has weight ten. Its polar is nonsingular by (5) there: it is that of Q if Y=H, and that of Q+y₂y₄ if Y=D.

At zero, A_Y=1+1=0 because both lengths are twelve. The peak table gives distinct nonzero e,f and a nonzero two-bit m such that (e,m),(f,0) are peaks of Y and all four ordinary parities agree above e and above f. Thus A_Y(e)=A_Y(f)=0. The two peaks pair to zero under the polar of q_Y, by minority-index disjointness. They also pair to zero under the polar of q_N: it is the polar of lw and the second b vector is zero. Adding gives B_{A_Y}(e,f)=0. Consequently A_Y(e+f)=0 as well.

But the zero set has size six. For every nonzero direction t the derivative is a nonconstant affine function and hence has weight eight. Thus the zero set and its translate by t have intersection of size (6+6−8)/2=2: there is only one unordered pair in that direction. The four zeros 0,e,f,e+f give two in direction e, a contradiction.

This closing step uses ordinary spectra and the stated earlier reductions. It does not require any additional marked sign or lift tests.

Proof archive: `sidon12-size76-40-type-II-double-twelve-no-twenty-four.zip`, SHA-256 `d174d595d197c903bd8a467984a661c276303bb66a41afa985bd5c70a360d322`.
