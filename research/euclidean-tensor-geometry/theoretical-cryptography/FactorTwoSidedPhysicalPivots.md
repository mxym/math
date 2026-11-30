# Two-sided nonlinear pivot contraction at physical precision

For a normalized Hadamard overlap of two explicit bounded-degree Boolean phase states, multipliers on **both** sides can pay the physical normalizer even when neither side has enough affine-in directions alone. A constructive certificate permits coupling between the two multiplier sets, nonlinear dependencies among the pivot equations, and residual feedback equations. On the certificate class below, it gives a deterministic polynomial-time additive estimate of the actual overlap. There is a scalable quartic, already promise-gap circuit example for which any one-side affine-in space falls linearly short of half the width; the certified two-side contraction pays exactly the whole Hadamard normalizer. This does not assert a suitable pair of spaces for arbitrary BQP.

## 1. Two simultaneous multiplier sets

Let the two phase states on \(n\) wires have signs \((-1)^f,(-1)^g\) and equal known magnitude \(2^{-n/2}\) in the written bases. Let \(H_B\) be a normalized Hadamard matrix whose character kernel is a nondegenerate binary bilinear form between the two \(n\)-bit spaces (ordinary Hadamards composed with a reversible binary-linear map). Then the physical overlap is
\[
 A=2^{n/2}\mathbb E_{x_{\rm all},y_{\rm all}}
             (-1)^{f(x_{\rm all})+B(x_{\rm all},y_{\rm all})+g(y_{\rm all})}.
 \tag{1}
\]
Choose a space of \(u\) multiplier directions on the first side and a space of \(v\) on the second, such that the respective full phase is affine on **each** coset of that space. This is a certificate from the actual ANFs, not only a statement about their highest degree. In linear coordinate charts,
\[
 f=f_0(x)+s\cdot P(x),\qquad g=g_0(y)+t\cdot Q(y)
\]
for multiplier words \(s,t\) and complementary data \(x,y\). If the phase degrees are at most fixed \(D\), the \(P,Q\) coordinates have degree at most \(D-1\). Changes of basis and checking these ANF conditions are polynomial-time for fixed \(D\).

Let \(r\) be the rank of the pairing between the two multiplier spaces. Change their bases to pair exactly \(r\) coordinates, \(s_1,t_1\), with a dot product and no coupling to the remaining multipliers \(s_0,t_0\). Put \(a=u-r,\ b=v-r\). The complete phase has the form
\[
 R(x,y)+s_1\cdot t_1+s_1\cdot L_1(x,y)+t_1\cdot K_1(x,y)
  +s_0\cdot[P_0(x)+C_0 y]+t_0\cdot[Q_0(y)+D_0x].
\]
Here \(L_1,K_1\) contain the local phase multipliers and the corresponding linear cross terms, and \(R\) contains the data phases and data pairing. Averaging the paired words gives
\[
 \mathbb E_{s_1,t_1}(-1)^{s_1\cdot t_1+s_1\cdot L_1+t_1\cdot K_1}
      =2^{-r}(-1)^{L_1\cdot K_1}.
\]
Averaging the unpaired words enforces their stated constraints exactly. In particular the \(r\) coupled pairs pay \(r\), not \(2r\), powers of two.

Both \(C_0\) and \(D_0\) are surjective onto their respective \(a\)- and \(b\)-dimensional row coordinate spaces. For instance a left unpaired multiplier direction annihilating the right data already annihilates the right multiplier space, hence annihilates all right directions, contradicting nondegeneracy unless it is zero. Use systematic data coordinates \(p=C_0 y,\ q=D_0 x\) and write the remaining data as \(w,z\). The constraints become the two coupled nonlinear equations
\[
     p=P_0(q,z),\qquad q=Q_0(p,w).
 \tag{2}
\]
The residual sign is \(R+L_1\cdot K_1\) in these coordinates; one must keep it.

## 2. Nonlinear solving gives the precise normalizer

Choose \(j\) pivot bits of \((p,q)\) to leave free, removing their equations **only** from the solve order. For the other pivot bits require a verified dependency order: each defining polynomial in (2) uses only the free data, reserved pivot bits, and previously solved pivot bits. The right sides may include products of two previously solved pivot bits, unlike a matrix pencil affine in the latent variables. This is a finite check from the ANFs; the empty reserved set is allowed. Keep the \(j\) removed equations as a final consistency condition.

For each setting of the free words there is exactly one solution of the \(a+b-j\) ordered equations, by direct recursion. This contributes \(2^{-(a+b-j)}\) to the normalized data average before the last consistency test. Thus, with \(E\) the residual vector of the \(j\) equations after substitution and \(S\) the substituted \(R+L_1\cdot K_1\), the actual quantity is
\[
 A=2^{\,n/2-u-v+r+j}\;
     \mathbb E_{\rm free}(-1)^S\,1_{\{E=0\}}.
 \tag{3}
\]
An inconsistent feedback core gives zero, not the value obtained by discarding its equations. Multiple compatible assignments of the **reserved** bits are averaged at their written uniform weights and no correction for their number is assumed.

Assume fixed phase degree and bounded substituted ANF degrees. A dependency order of constant chain length is one sufficient certificate: repeated substitution through a fixed number of degree-\((D-1)\) right sides preserves a fixed bound. A longer order is also permitted if each intermediate ANF can be checked to stay within a supplied fixed degree bound. All expanded ANFs then have polynomial size. If the factor in (3) is at most polynomial in input size, the result can be deterministically estimated to physical additive accuracy \(\epsilon\) in \(\operatorname{poly}(L,1/\epsilon)\) time. Use a fixed-degree [Viola generator](https://eccc.weizmann.ac.il/report/2007/132/download/) and enumerate its seeds. The indicator is \(2^{-j}\sum_{\lambda\in\mathbb F_2^j}(-1)^{\lambda\cdot E}\); this only proves the error, and there is no enumeration of the characters. On each seed, check \(E=0\) directly. Every combined sign polynomial has bounded degree, and the total weight of its indicator expansion is one. For physical error \(\epsilon\), use raw tolerance \(\epsilon\) divided by the actual factor in (3). If that factor is already smaller than \(\epsilon\), zero is certified instead. The all-zero outcome probability in the corresponding return circuit is \(A^2\); for real amplitudes clipped to \([-1,1]\), its absolute error is at most twice the amplitude error. Powers of \(\sqrt 2\) can also be represented or evaluated with guaranteed dyadic precision; their bit lengths are polynomial. No BPP oracle or randomized estimate is used in this certificate.

## 3. A constant-gap example paying all scale from both sides

Let \(M\) be the number of 12-bit modules on each side. In module \(j\), write left coordinates \((u_i,A_i,B_i,X_i)_{i=1}^3\) and right coordinates \((v_i,C_i,D_i,Y_i)_{i=1}^3\), omitting the module index. The cross pairing within a module is
\[
  \sum_i (u_iY_i+X_iv_i+A_iC_i+B_iD_i).
\]
Two additional bits on the left are \((\ell,t)\), and the right has \((\rho,s)\); their cross pairing is \(\ell s+t\rho\), also nondegenerate. The left and right diagonal phases are, respectively,
\[
 \begin{aligned}
 f &= \ell t+\sum_{\rm modules}[(1+t)f_0+t f_1]
                       +\vartheta(1+t)A_{1,\rm first},\\
 g &= \rho s+\sum_{\rm modules}[(1+s)g_0+s g_1]
                       +s v_{1,\rm first}Y_{2,\rm first}Y_{3,\rm first},
 \end{aligned}
\]
where the marker \(\vartheta\) is 0 or 1, and the local pieces are
\[
 \begin{array}{ll}
 f_0=\sum_i(u_i A_i+X_i B_i), &
 g_0=\sum_i(v_i D_i+Y_i C_i),\\
 f_1=\sum_i u_i A_i B_i+X_1X_2X_3, &
 g_1=\sum_i v_i C_i D_i+Y_1Y_2Y_3 .
 \end{array}
\]
Every phase has degree at most four and an explicit uniform reversible Clifford+CCZ implementation, using clean scratch to apply quartic signs. This is not postselected. A polynomial number of phase terms and the cross-matrix form define the physical circuit.

Take multipliers \((\ell,u)\) on the left and \(v\) on the right. Their mutual rank is zero. The \(\ell\) equation sets \(s=t\), the \(u\) equations next set
\[
        Y_i=(1+t)A_i+t A_iB_i,
\]
and the \(v\) equations set
\[
        X_i=(1+t)D_i+t C_iD_i,
\]
with the additional \(tY_2Y_3\) term for \(X_1\) in the first module. This last equation depends genuinely on two other pivot bits, but the solving order is acyclic. The \(\rho(s+t)\) phase then vanishes. As \(n=12M+2\) and the solved counts are \(3M+1\) and \(3M\), (3) has factor exactly one. Both selector values are still uniform; the certificate has not postselected the easy sector.

For \(t=0\), cross terms on \((A_i,B_i)\) and \((C_i,D_i)\) cancel against \(Y_i C_i+X_i B_i\) after substitution. The sector bias is 1 for \(\vartheta=0\), and 0 for \(\vartheta=1\) by the remaining balanced marker bit. For \(t=1\), the ordinary module's residual sign on two independent six-bit words \(x,y\) is
\[
 (-1)^{x\cdot y+1_{\{x=\mathbf1\}}+1_{\{y=\mathbf1\}}}.
\]
Its mean is \(2^{-6}+4\cdot2^{-12}=17/1024\), by expanding the two indicators: the individual nonzero-word terms have zero character average. The first module's defect flips exactly on the subcube with the four last bits of each word equal to one. On its remaining four bits the sign sum of the old expression is \(8\), by the two-bit quadratic Hadamard identity. Thus the defect subtracts \(16\cdot2^{-12}\) and changes that mean to \(13/1024\).

The two actual amplitudes are therefore \((1+\lambda)/2\) and \(\lambda/2\), with \(\lambda=(13/1024)(17/1024)^{M-1}\). Repeating the all-zero test four times and accepting if at least one trial succeeds gives YES probability at least \(1-(3/4)^4=175/256>2/3\), and NO probability at most \(\lambda^2<1/3\). This is a genuine constant-gap circuit family, even though its chosen expression is explicitly tractable. The composed path phases after elimination have bounded degree independently of \(M\).

In contrast, the full left phase has **no** affine-in space of dimension greater than \(4M+2\). Intersect a prospective space with the selector hyperplane of directions \(\ker t\), of loss at most one, and evaluate second differences in the slice \(t=1\). The third symbol of the resulting data phase is the direct sum of \(4M\) distinct cubic triple volumes. For each block, its projection must have dimension at most one: two independent projected directions have a third-symbol contraction witnessed by a direction in just that block. Add at most one \(\ell\) direction and one selector direction. The same right bound is \(4M+10\): apply the triple argument to the unaffected \(M-1\) modules, allow all 12 data directions in the first defect module, and add the two selector/scratch directions. Hence neither side alone can pay \(n/2=6M+1\) even up to \(O(\log n)\) for growing \(M\). This comparison is for affine-in-on-all-cosets single-side contraction, not a lower bound on classical simulation after manually conditioning on the selector or using another representation.

## Replay and limits

Run `python3 verify_factor_two_sided_physical_pivots.py` in normal mode. It checks 90 full exact double sums with nondegenerate cross pairings, varying paired ranks and reserved feedback bits, against (3), including inconsistent residuals. It checks the exact module means and gap-family scaling. The [joint-nilpotent pencil elimination](FactorNonlinearNilpotentQuotient.md) concerns constraints affine in the latent block after fixing external parameters; (2) allows actual products of pivot bits while preserving a verified solve order. [Bravyi–Gosset–Grier–Schaeffer](https://arxiv.org/abs/2102.06963) treat graph Forrelation by different structural simulation methods; the present deterministic scope is explicit bounded-degree phases and a two-side pivot certificate, not a statement about oracle Forrelation. We do not claim efficient discovery of those spaces or reduction of arbitrary BQP to this restricted certificate class.
