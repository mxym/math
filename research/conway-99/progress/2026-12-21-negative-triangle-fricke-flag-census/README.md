# A low-shell two-angle identity for the total negative-triangle count

Zhang, Yongxian

This continues [the level-seven harmonic Fricke relation](../2026-12-21-negative-triangle-fricke-level7/README.md), in a rank-38 \(SRG(99,14,1,2)\) on the six-type face \(\{016,020,125,127,226,337\}\). Orient the neutral counts \(N_{0n}\); count \(N_{333},N_{335},N_{337}\) only at charge \(+3\). Put
\[
 B=N_{022}+2N_{333},\qquad C=2N_{335}.
\]
Let \(J_{333}\) count negative triangle flags in charge-\(+3\) \(333\), and \(J_{335}\) count all-negative and positive-zero-zero triangle flags in charge-\(+3\) \(335\). Use \(Y_m=\{y\in7K'^*:\|y\|^2=m\}\) as before, and let \(U,V\) count the physical \((y,T)\) flags for which \(|s_T(y)|=2\) in \(Y_{28}\) and \(Y_{42}\), respectively. No quotient by reversing \(y\) or \(T\) is applied in these two counts. Write \(\Theta=\sum_b\theta(b)\) for the total over charge-\(+3\) true \(337\).

## Unweighted theta eliminates both dual cardinalities

Set \(\Delta_7=(\eta(z)\eta(7z))^6\), \(E=(7E_2(7z)-E_2(z))/6\), and
\[
 h_4=\frac{50E^2-E_4(z)-49E_4(7z)}{160},\qquad
 M_0=\Delta_7^3 h_4,\qquad t=(\eta(z)/\eta(7z))^4.
\]
The numerator of \(h_4\) is invariant under the weight-4 Fricke operator, vanishes at infinity, and gives \(h_4=q-q^2+O(q^3)\). Thus it has order one at both cusps. At each of the two order-three elliptic points, weight 4 forces a zero of order at least one in the upper-half-plane coordinate. These four zeros exhaust the valence \(4\cdot8/12\), so \(h_4\) has no other zeros. The quotient \(E^2/h_4\) has only a simple pole at each cusp and is Fricke invariant; its expansion \(q^{-1}+9+O(q)\) and \(t=q^{-1}-4+O(q)\) imply
\[
 E^2/h_4=t+13+49/t .
\]
Indeed subtract the right side to remove the pole at infinity, and then Fricke invariance removes the pole at zero. The remaining constant is zero.

Write \(G=\Theta_{K',1}\), an ordinary form of weight 22, trivial character, and write \(a_n=[q^n]G\). In weight \(22\equiv 4\pmod6\) the mandatory elliptic zeros are exactly what is needed to divide by \(M_0\). Therefore
\[
 G=\sum_{j=-7}^{7}c_j M_0t^j,\qquad (M_0t^j)|_{22}W_7=-49^j M_0t^{-j}.
\]
This uses \(M_0=q^7+O(q^8)\) with the same order at the other cusp and Fricke sign \(-1\); there are no interior poles after division. Poisson summation at Seidel rank 38 gives
\[
 [q^n](G|W_7)=-7^{-8}|Y_{14n}|.
\]
In particular its constant term is \(-7^{-8}\), and its first coefficient is zero (there is no \(Y_{14}\)). Since \(M_0t^7=1-47q+1033q^2-14014q^3+O(q^4)\) and \(M_0t^6=q-43q^2+859q^3+O(q^4)\), these determine \(c_{-7}=117649\) and \(c_{-6}=112847\). From \(M_0t^5=q^2-39q^3+O(q^4)\) and \(M_0t^4=q^3+O(q^4)\) one obtains
\[
 |Y_{28}|=c_{-5}/49-988,\qquad |Y_{42}|+39|Y_{28}|=c_{-4}-12173.
\]

At infinity \(a_0=1\), \(a_1,\ldots,a_6,a_9=0\), and \(a_7,a_8,a_{10},a_{11},a_{12},a_{13}\) are \(N_{014},N_{016},N_{020},B,C,2N_{337}\), respectively. The three relevant rows of the triangular inverse are
\[
\begin{array}{c|rrrrrrr}
 &a_0&a_7&a_8&a_{10}&a_{11}&a_{12}&a_{13}\\\hline
 c_{-4}&218365&406&125&7&1&0&0\\
 c_{-5}&1988&35&25&8&3&1&0\\
 c_{-6}&-329&-7&2&-7&-2&-1&1
\end{array}
\]
and hence
\[
\begin{aligned}
49|Y_{28}|&=-46424+35N_{014}+25N_{016}+8N_{020}+3B+C,\\
|Y_{42}|+39|Y_{28}|&=206192+406N_{014}+125N_{016}+7N_{020}+B,\\
2N_{337}&=113176+7N_{014}-2N_{016}+7N_{020}+2B+C .
\end{aligned}
\]

## Weighted elimination

Now use the same weight-26 Fricke calculation with the harmonic polynomial
\[
 Q_T(x)=\sum_{T\in\mathscr T}s_T(x)^4-\frac{18}{161}\|x\|^4
\]
alone in place of \(\Phi\). Denote the resulting coefficients at infinity by \(A^T_n\), and write \(R_m^T=\sum_{y\in Y_m}Q_T(y)\). The relation already proved for a weight-26 scalar form with these cusp orders and missing \(q^9\) is
\[
 A^T_{13}=R_{42}^T+44R_{28}^T
       -574A_7^T-252A_8^T-40A_{10}^T-14A_{11}^T-4A_{12}^T .
\]
The original short-shell values are
\[
\begin{aligned}
 161 A^T_7 &=3234N_{014},&161 A^T_8&=3120N_{016},&
 161 A^T_{10}&=2460N_{020},\\
 161 A^T_{11}&=1914B+3864J_{333},&
 161 A^T_{12}&=1224C+3864J_{335},&
 161 A^T_{13}&=780N_{337}+3864\Theta .
\end{aligned}
\]
For the neutral entries the shores are independent, and the triangle sums are only \(0,\pm1\). For the charge-three centered entries the excess of \(s^4\) over \(s^2\) is 12 on each of the stated physical flags and otherwise zero. The short-shell triangle translation in the preceding note gives
\[
 R_{42}^T+44R_{28}^T
 =\frac{947856|Y_{28}|-11466|Y_{42}|}{161}
       +240U+12V+4{,}346{,}496.
\]
This is exactly the previous triangle-power identity after subtracting the radial terms in \(Q_T\). Eliminating both cardinalities and \(N_{337}\) gives the integer flag relation
\[
 \boxed{V+20U
 =1{,}568{,}448+2856N_{014}+780N_{016}-24N_{020}-24B-12C
   +28J_{333}+8J_{335}+2\Theta.}
\]
The relation does not assume that \(\Theta\) is positive. Its interest for the all-negative-triangles-absent branch is that only particular two-angle flags, not any uncomputed weighted shell or whole native-zero population, remain to estimate.

## Short exact replay of the unweighted rows

The [attached standard-library script](verify.py) checks all three triangular inverse rows / both-cusp leading coefficients and the final substitution. It uses the finite initial products from the displayed formula: \(P=qt\), \(L=P+13q+49q^2/P\), and
\[
 M_0t^j=q^{7-j}E^2 L^{-1}\prod_{n\ge1}
           (1-q^n)^{18+4j}(1-q^{7n})^{18-4j}.
\]
