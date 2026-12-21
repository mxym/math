# Triangle-by-triangle Fricke flag conservation

Zhang, Yongxian

Work on the rank-38 six-type face \(\{016,020,125,127,226,337\}\) of a hypothetical SRG(99,14,1,2), with the level-7 even lattice \(K'\), and \(Y_m=\{y\in7K'^*:\|y\|^2=m\}\). The earlier weight-26 Fricke calculation only used harmonic homogeneity, the orders at the two cusps, and the missing \(q^9\) term, so it applies to each individual harmonic quartic constructed below. In particular it does not require summing over the 231 physical triangles.

For a fixed physical triangle \(T\), put \(s=s_T(x)=\sum_{i\in T}x_i\), \(m=\|x\|^2\), and
\[
 H_2^T(x)=s^2-\frac{m}{77},\qquad
 H_4^T(x)=s^4-\frac{m s^2}{14}+\frac{m^2}{2254}.
\]
These are harmonic on \(E_{-4}\): its dimension is 44, and the linear functional \(s\) has gradient of squared norm \(4/7\). Let \(L_n(T)=[q^n]\Theta_{K',H_2^T}\). Write \(U_T,V_T\) for the counts of vectors with \(|s_T|=2\) in the two native dual shells \(Y_{28},Y_{42}\). Write \(j_n(T)\) for the number of \(K'\)-vectors of norm \(2n\) with \(|s_T|=2\), for \(n=11,12,13\). A tilde denotes subtraction of the average over all 231 triangles. Then
\[
\boxed{
\begin{aligned}
1029(\widetilde V_T+20\widetilde U_T
      -\widetilde j_{13}(T)-14\widetilde j_{11}(T)-4\widetilde j_{12}(T))
={}&-96829L_7(T)-38643L_8(T)-4522L_{10}(T)\\
&-1219L_{11}(T)-69L_{12}(T)+26L_{13}(T)+31L_{14}(T).
\end{aligned}}
\]
The \(j_{13}(T)\) term is precisely twice the number of charge-\(+3\) true337s for which **this** triangle is all negative; the same two signs are included in \(K'\) at \(j_{11},j_{12}\). The formula includes the physical original \(K'\)-norm-28 coefficient \(L_{14}\), not the native-zero shell only. In the global all-\(\theta=0\) branch \(j_{13}(T)\) vanishes for every \(T\); no sign estimate for the other terms is asserted.

## Degree-two scalar calculation

For the weight-24 form \(G=\Theta_{K',H_2^T}\) put \(P=(\eta(z)\eta(7z))^{24}\), \(t=(\eta(z)/\eta(7z))^4\). There are no forced elliptic zeros in weight 24, and \(P\) has no zero in the upper half plane and order 8 at both cusps. The original theta starts at \(q^7\); its Fricke transform starts at least at \(q^2\) since \(Y_{14}\) is empty. Thus \(G=\sum_{j=-6}^1c_jP t^j\), where \((P t^j)|W_7=49^jP t^{-j}\). For harmonic degree two, the Fricke sign is negative. On \(z=iy\), Poisson summation of the homogeneous harmonic \(H_2^T\) contributes \(i^{-2}=-1\), whereas the weight-24 slash factor contributes \(i^{-24}=1\). If \(R_{2,m}=\sum_{y\in Y_m}H_2^T(y)\), the transform's coefficient at \(q^n\) is \(-7^{-9}R_{2,14n}\): the scale prior to inserting \(y\) is \(7^{-8}\), and \(H_2^T(y/\sqrt7)=H_2^T(y)/7\).

From \(P t^6=q^2-48q^3+O(q^4)\), \(P t^5=q^3+O(q^4)\),
\[
 c_{-5}=-7(R_{2,42}+48R_{2,28}),\qquad
 c_{-6}=-343R_{2,28}.
\]
With inputs \(L_7,L_8,L_9,L_{10},L_{11},L_{12},L_{13},L_{14}\), their rows of the triangular inverse are
\[
 c_{-5}=(4018,1512,525,160,42,8,1,0),\qquad
 c_{-6}=(52,48,24,28,16,12,4,1).
\]
Here \(L_9=0\), by absence of 018 and the coset norm bound. The expansion uses only
\[
 P t^j=q^{8-j}\prod_{n\ge1}(1-q^n)^{24+4j}(1-q^{7n})^{24-4j}.
\]

## Combining degrees two and four

The sum of \(H_2^T\) over all physical triangles vanishes identically, since \(\sum_Ts_T(x)^2=3\|x\|^2\). For \(n=7,8,10,11,12,13\), the physical triangle sums on the original shell have squared value \(0,1,4\), and the value 4 is possible only on the flags \(j_{11},j_{12},j_{13}\). This uses the earlier short-shell sign classifications and no026; no additional sign-pattern assumption is made. Consequently the centered coefficient in degree four is
\[
 \widetilde{[q^n]\Theta_{K',H_4^T}}
 = (1-n/7)L_n(T)+12\widetilde j_n(T),
\]
with \(j_n=0\) in the three lower shells. The prior weight-26 calculation gives the coefficients \(574,252,40,14,4,1\) on \(n=7,8,10,11,12,13\), with \(H_4\)-weighted dual side \(R_{4,42}+44R_{4,28}\).

For this fixed \(T\), there are exactly two \(|s|=4\) flags in \(Y_{28}\), namely \(y=\pm7P_E1_T\); there are no \(|s|=3\) flags there, nor \(|s|=4\) in \(Y_{42}\). As in the earlier two-shell calculation, the \(|s|=3\) flags of \(Y_{42}\) correspond exactly to the \(|s|=1\) flags of \(Y_{28}\) by translating by \(\pm7P_E1_T\). Thus if \(S_{2,m}=\sum_{y\in Y_m}s_T(y)^2\), the number of those \(|s|=3\) flags is \(S_{2,28}-4U_T-32\). Before centering, the triangle fourth powers satisfy
\[
 S_{4,42}=S_{2,42}+12V_T+72(S_{2,28}-4U_T-32),\quad
 S_{4,28}=S_{2,28}+12U_T+480.
\]
The radial terms of \(H_4^T\) are independent of \(T\); subtracting the triangle averages gives
\[
 \widetilde R_{4,42}+44\widetilde R_{4,28}
  =-2R_{2,42}+28R_{2,28}+12(\widetilde V_T+20\widetilde U_T).
\]
Substitute \(-2R_{2,42}+28R_{2,28}=2c_{-5}/7-124c_{-6}/343\) and the original coefficients. This proves the displayed identity. As a separate immediate consequence, for any two original triangles \(T,S\) the weighted integer second-moment difference on the right side is divisible by \(1029\); the radial corrections cancel in \(L_n(T)-L_n(S)\). The exact relation holds for each physical triangle, not just the average, but is not by itself a proof that any \(j_{13}(T)\) is nonzero.

## Pure-integer replay

Run `python3 verify.py` with the [included script](verify.py). A separate exact product-recurrence implementation reproduced both triangular inverse rows and the final coefficient vector.
