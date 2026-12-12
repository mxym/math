# Intrinsic rank-two elliptic B32 with a genuine g-pair is impossible

**Zhang, Yongxian.** Let \(B\) be a binary Sidon set of 32 points in \(F_2^{11}\), with \(g=\operatorname{XOR}(B)\ne0\) and \(|W_B(u)|\le12\) for every \(u\ne0\). Write \(h(u)=u\cdot g\) and \(q_B(u)=\binom{(32-W_B(u))/2}{2}\bmod2\). If the unique possible genuine pair with sum \(g\) exists, then the restriction \(q_B|_{h=0}\) cannot have polar rank two with trivial radical restriction and elliptic sign. No other bank, ambient Sidon set, maximum-section hypothesis, ambient phase floor, or global Sidon upper bound occurs in this certificate.

Combined with the corrected analytic arguments for rank zero, hyperbolic rank two, and every rank-two case at \(\varepsilon=0\), and with the independent intrinsic parity proof for nonzero radical at rank two and \(\varepsilon=1\), this gives the intrinsic rank floor four for all \(B\) satisfying the displayed hypotheses.

## Necessary physical case reductions

Use the actual pair-, triple- and quadruple-sum arrays \(\eta,\tau,T\) of distinct unordered points as in Sections 1–3 of [the main proof](README.md). Translate B by a real \(g\)-pair endpoint so the pair is \(\{0,g\}\), and let \(D=B\setminus\{0,g\}\). In the elliptic rank-two case the even kernel \(K\) on the quotient by \(g\) is supported on a two-space U and equals \(-1/2\) at 0 and \(+1/2\) at the other three labels. The odd inverse kernel \(K_o\) is antisymmetric under translation by \(g\) and is supported on four projected labels in one affine coset of U. Put \(k=\sum_{u\in U\setminus0}\bar\eta(u)\); this is the true number of pairs with nonzero projected difference in U. The already derived exact even moment equation
\[
\bar T=40-24\delta_0-16K-6\bar\eta-4K*\bar\eta
\]
at zero gives \(T(g)=20-2k\), using the real \(\eta(g)=1\).

Let \(s\) count actual points of D in the odd support, and let \(z=2\sum_{b\in D}K_o(b)\) be their positives minus negatives. Each D-point occupies a unique \(g\)-fiber; \(s\le4\) and \(\binom{s}{2}\le k\), since each of its actual support pairs gives a true nonzero U difference. The physical odd identity bounds \(\tau(b+g)\) below by 3 off support, by 9 at a positive support point, and by 1 elsewhere (the true triple \(\{b,0,g\}\)). The exact output thus satisfies
\[
110-8k = 4T(g)+30 = \sum_{b\in D}\tau(b+g)\ \ge\ 90+2s+4z.
\]
The unrefined lower bound is \(90-2s\ge82\), so \(0\le k\le3\). The parity argument's before-saturation modular identity works for **every** shape with a genuine pair:
\[
\sum_{b\in D}\tau(b+g)=210+68\sum_{b\in D}K_o(b)+6\sum_{\{b,y,z\}\subset D}K_o(b+y+z).
\]
It counts repeated b with the actual true pair at the appropriate place; for the convolution version, pairs with one endpoint cancel, and the true endpoint pair contributes \(-K_o(b)\); the other repeated terms contribute \(29\sum K_o\). The three-distinct terms each count three times. As \(6K_o\) is divisible by 3, this gives \(z\equiv2+k\pmod3\). With \(z\equiv s\pmod2\), \(-s\le z\le s\), and the displayed inequalities, the complete actual necessary list is \((k,s,z)=(0,1,-1),(1,0,0),(1,2,0),(2,2,-2)\). The checker independently regenerates the finite list; these counts are only necessary, not points presumed realizable.

## Two complete odd extension cases and exact verifier

Make a true linear frequency chart of \(h=0\) with \(q_B|_{h=0}=x_0x_1+x_0+x_1\). Its odd extension differs by an affine linear form on those even coordinates. Change the coordinate splitting by a linear shear in the \(h\) direction to remove its linear term on the two active coordinates (invertibility of the active polar form); this true coordinate change keeps both actual pair endpoints fixed in their canonical roles, because the physical \(g\) remains dual to \(h\). The remaining linear form on the even radical is either zero or a single independent coordinate. A B-translation by \(g\), which simply swaps 0 and \(g\) in its true pair, removes the remaining odd constant: on \(h=1\) the binomial sign flips, and on \(h=0\) it is unchanged. This exhausts \(\ell=0,1\), where the normalized canonical phase is \(x_0x_1+x_0+x_1+h\ell x_2\), with the \(x_2\) bit absent for \(\ell=0\). In particular the two true groups preserve h and the physical g. Check all six \(GL(2,2)\) active maps and their inverse-transpose actions against each actual dot pairing. The active elliptic form is zero only at 0, so both actions give the same orbit partition in each lane, as checked exactly.

Use the true 11-space four moment expansions \(W=\hat f,\ W^2=32+2\hat\eta,\ W^3=94W+6\hat\tau,\ W^4=3008+368\hat\eta+24\hat T\). Sum over all inactive frequencies to produce a necessary identity on the actual physical dual slice, retaining all multiplicity and exact principal powers. Its physical arrays are not point-set projections. Standard Sidon rows are \(f,\eta\le1\), \(\eta(0)=T(0)=0\), \(\tau(x)\le10(1-f(x))\), and \(6T(x)+60\eta(x)\le496\), the last via \((\eta*\eta)(x)\le496\) for x≠0 and trivial at 0. Add the genuine equalities \(f(0)=f(g)=\eta(g)=1\). Elsewhere \(f(x)+f(x+g)\le1\), and that sum is a lower bound on both \(\eta(x)\) and \(\eta(x+g)\), because each occupied singleton yields its two genuine endpoint differences. Add the actual U pair count \(k\), the support counts of true B-members outside the endpoints \((s+z)/2,(s-z)/2\) by sign of \(K_o\), and the actual \(T(g)=20-2k\). Every added count is an average/sum of physical values on the real active dual slice. Paired orbit averaging only combines real necessary rows; it never imposes symmetry on B.

The supplied eight exact positive-integer combinations have nonnegative coefficients on every nonnegative variable, and RHS strictly negative; minimum gap 147456. The source recomputes all rows and legal type equations and verifies the eight simultaneous contradictions using only Python's standard library. The initial numerical optimizer proposed multipliers only; it is neither invoked by, nor relied on by, the checker. Reproduce with `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py`; the fixed actual replay exited zero and reproduced all eight rows.
