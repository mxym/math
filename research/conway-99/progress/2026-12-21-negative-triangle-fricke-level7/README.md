# A two-cusp level-seven identity for negative triangles

Zhang, Yongxian

This note adds a scalar identity to [the harmonic negative-triangle observable](../2026-12-21-negative-triangle-harmonic-theta.md). Keep its notation \(K=E\cap\mathbb Z^{99}\), \(K'=K+\mathbb Z\lambda\), and
\[
 \Phi(x)=\sum_{T\in\mathscr T}\Big(\sum_{i\in T}x_i\Big)^4+
         \frac{585}{1351}\sum_i x_i^4-\frac{24}{193}\|x\|^4 .
\]
The identity applies below to a rank-38 graph on the six-type face \(\{016,020,125,127,226,337\}\). In particular there are no \(018,024,026,121,228,230\). It is an exact necessary relation, not a nonvanishing result.

## The coefficient on the original and dual sides

Let \(F=\Theta_{K',\Phi}=\sum_n A_n q^n\) and \(W_7=\begin{pmatrix}0&-1\\7&0\end{pmatrix}\). Let \(Y_m=\{y\in 7K'^*:\|y\|^2=m\}\) and \(R_m=\sum_{y\in Y_m}\Phi(y)\). The harmonic theta is a scalar cusp form of weight \(44/2+4=26\) at level 7, with trivial character. Here the determinant is \(7^a\); indeed locally at 7, the projection gives \(K'^*_{(7)}=P_E\mathbb Z_{(7)}^{99}\). The saturated embedding \(K'_{(7)}=E\cap\mathbb Z_{(7)}^{99}\) lets one read the rank of \(7K'^*_{(7)}/7K'_{(7)}\) in the ambient \(\mathbb F_7^{99}\). Since \(7P_E=(27I-9A+J)/9\), whose numerator reduces to the Seidel matrix \(J-I-2A\), this dimension \(a\) is the Seidel rank. In our application \(a=38\), so the determinant is a square and the standard theta character is trivial.

Poisson summation with the homogeneous harmonic degree four gives
\[
 F|_{26}W_7=-7^{11-a/2}\Theta_{\sqrt7 K'^*,\Phi},\qquad
 B_n:=[q^n](F|_{26}W_7)=-7^{\,9-a/2}R_{14n}.
\]
The first factor uses \((-i)^{22}=-1\) in the Fourier transform; the second formula uses \(\Phi(y/\sqrt7)=\Phi(y)/49\). Thus for \(a=38\), \(B_n=-7^{-10}R_{14n}\).

We have \(A_1=\cdots=A_6=0\): the shortest nonzero neutral norm is 14, and \(\pm\lambda\) only have norms at least 22 (the integer representative has charge \(\pm3\), so its square sum is at least 33). Also \(B_1=0\): a vector of \(Y_{14}\) must be in \(K\) by the same coset bound; it would be a native-zero \(014\) field, which is forbidden. Finally \(A_9=0\), by absence of \(018\), and
\[
 A_{13}=24\sum_{b\ {\rm true}\ 337}\theta(b).
\]
For the last assertion the norm-26 neutral shell of \(K\) is empty. A unit vector would be a \(026\). Otherwise change the sign if needed to have \(f_i\ge2\); subtracting \(d_i\) gives charge \(-1\) and cost \(49-14f_i\), so \(f_i=2\) by the absolute-sum floor and the new cost is 21. Such a charge-\(-1\), cost-21 field \(g\) is unit: if \(g_j\le-2\), adding \(d_j\) gives neutral cost at most 12; if \(g_j\ge2\), subtracting \(d_j\) gives charge \(-2\), cost at most 20, below its absolute-sum floor 22. Hence \(g\) up to sign is a \(121\), absent on the face.

## Modular calculation

Use
\[
 t(z)=\left(\frac{\eta(z)}{\eta(7z)}\right)^4,\qquad
 M(z)=(\eta(z)\eta(7z))^{24}\frac{7E_2(7z)-E_2(z)}6 .
\]
The standard eta transformation formula gives \(t=q^{-1}+O(1)\), a weight-zero modular function with no zeros or poles in the upper half-plane, and \(t(W_7z)=49/t(z)\). The weight-2 combination is modular for \(\Gamma_0(7)\), with Fricke sign \(-1\), and its constant coefficient is 1 at infinity. The group has two elliptic points of order three and none of order two. The transformation law of weight \(2\bmod6\) forces a zero of order at least two in the upper-half-plane coordinate at each order-three point. For the displayed weight-2 form, these two zeros already use its entire valence \(2(8)/12=4/3\), so it has no additional zeros. After multiplying by the eta product, \(M\) has order 8 at both cusps and no other interior zeros beyond those two obligatory zeros. Thus \(F/M\) is a modular function with poles only at the cusps. The pole bounds of the preceding section are order one at infinity and order six at zero. Since \(t\) has one simple pole at infinity and one simple zero at zero, removing these polar terms leaves a constant on the compact modular curve. Consequently
\[
 F=\sum_{j=-6}^1 c_j M t^j,\qquad
 (Mt^j)|_{26}W_7=-49^j Mt^{-j}.
\]
The second identity follows from the Fricke transformations of \(t\), the weight-2 form, and the product of eta functions.

Here is the complete coefficient check. Columns run \(j=1,0,-1,-2,-3,-4,-5\); \(j=-6\) contributes nothing to these seven rows.
\[
\begin{array}{c|rrrrrrr}
 n&1&0&-1&-2&-3&-4&-5\\\hline
7&1&0&0&0&0&0&0\\
8&-24&1&0&0&0&0&0\\
9&250&-20&1&0&0&0&0\\
10&-1440&168&-16&1&0&0&0\\
11&4725&-736&102&-12&1&0&0\\
12&-7480&1610&-304&52&-8&1&0\\
13&594&-1008&323&-80&18&-4&1
\end{array}
\]
For hand replay, expand
\[
 Mt^j=q^{8-j}\Big(1+4\sum_{n\ge1}\sigma_1(n)q^n
             -28\sum_{n\ge1}\sigma_1(n)q^{7n}\Big)
 \prod_{n\ge1}(1-q^n)^{24+4j}(1-q^{7n})^{24-4j}.
\]
Terms through degree six suffice to reproduce the table. The attached `verify.py` checks the final linear recurrence on all eight basis terms with exact integer and rational arithmetic; it has no third-party dependencies. The table checks \(A_{13}+574A_7+252A_8+105A_9+40A_{10}+14A_{11}+4A_{12}=c_{-5}\). At the other cusp, \(B_2=-49^{-6}c_{-6}\) and \(B_3=-49^{-5}c_{-5}-44B_2\), because \(Mt^6=q^2(1-44q+O(q^2))\). This gives the exact rank-38 relation
\[
 \boxed{24\sum_b\theta(b)=R_{42}+44 R_{28}
       -574A_7-252A_8-40A_{10}-14A_{11}-4A_{12}.}
\]

## What the real shell entries count

For independent neutral unit shores, all \(s_T=\sum_{i\in T}x_i\) lie in \(\{0,\pm1\}\), so a norm-\(m\) field contributes \(3m+\tfrac{585}{1351}m-\tfrac{24}{193}m^2\). Accordingly
\[
 A_7=\frac{4572}{193}N_{014},\quad A_8=\frac{31200}{1351}N_{016},\quad
 A_{10}=\frac{25560}{1351}N_{020}.
\]
Here the \(N\) counts are oriented, and the last face ensures independence for \(020\), and for \(022\) below. Let \(N_{333},N_{335}\) count the charge-\(+3\) fields, not both charges. A \(333\) field is all \(0,-1\) by the exact \(\ell_1\)-to-square budget, and a \(335\) field is unit with one positive (a negative double would shift to charge 4 and cost 42, below 44). Define \(J_{333}\) to count all-negative triangles in this \(333\) shell, and \(J_{335}\) to count both all-negative and positive-zero-zero triangles in the \(335\) shell. In these two centered shells \(\sum_i x_i^4\) is respectively \(22/3\) and \(32/3\). Every \(s_T^4-s_T^2\) is 12 on the flagged triangles and is zero elsewhere. Since the neutral norm-24 shell \(024\) is absent,
\[
 A_{11}=\frac{20724 N_{022}+24288N_{333}}{1351}+24J_{333},\qquad
 A_{12}=\frac{13488 N_{335}}{1351}+24J_{335}.
\]

There is also an exact first simplification of the dual triangle weights. Every triangle normal \(e_T=7P_E\mathbf 1_T\) belongs to \(Y_{28}\): the functional \(\mathbf 1_T\) has integral pairing on \(K'\). For \(y\in Y_m\), \(s_T(y)=y\cdot e_T/7\) is an integer. At \(m=28\), the value \(|s_T|=3\) would translate by \(-\operatorname{sgn}(s_T)e_T\) to the empty \(Y_{14}\), and \(|s_T|=4\) occurs only at \(y=\pm e_T\). These are precisely 462 flags: the two signs are in different cosets, and \(e_T-\tfrac13\mathbf1\) has positive set exactly \(T\). At \(m=42\), \(|s_T|=4\) is again forbidden by translation to \(Y_{14}\); \(|s_T|=3\) flags translate bijectively to \(|s_T|=1\) flags on \(Y_{28}\), because \(s_T(e_T)=4\).

Write \(U\) and \(V\) for the \((y,T)\) flags with \(|s_T(y)|=2\) in \(Y_{28}\) and \(Y_{42}\), respectively. The number of \(|s_T|=1\) flags in \(Y_{28}\) is \(84|Y_{28}|-4U-16\cdot462\). Using \(\sum_Ts_T(y)^2=3m\) at both lengths gives the exact relation
\[
 \sum_{y\in Y_{42},T}s_T(y)^4+44\sum_{y\in Y_{28},T}s_T(y)^4
 =126|Y_{42}|+9744|Y_{28}|+12V+240U+4{,}346{,}496 .
\]
The needed \(R_{42}\) and \(R_{28}\) still also include the vertex fourth powers and the radial terms. The native-zero dual sets \(Y_m\) include both the neutral vectors and the two centered charge-three cosets. No input here computes their whole weighted populations or forces the right side of the boxed equation to be positive. In particular the exact modular relation does not, by itself, eliminate all graphs with \(\theta(b)=0\).
