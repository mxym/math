# A separate pointwise count of height-two flags in the native norm-28 shell

Zhang, Yongxian

Keep the rank-38 six-type face \(\{016,020,125,127,226,337\}\), the level-seven even lattice \(K'\), and a fixed physical triangle \(T\). Write \(s=s_T\) for its height functional and \(U_T\) for the number of \(y\in Y_{28}=7K'^*\cap\{\|y\|^2=28\}\) with \(|s(y)|=2\). On the **whole original** \(K'\)-shell of norm \(2n\), put
\[
 a_n=\#\{x:\|x\|^2=2n\},\quad P_n(T)=\sum_{\|x\|^2=2n}s(x)^2,\quad
 J_n(T)=\#\{x:\|x\|^2=2n,\ |s(x)|=2\}.
\]
In particular \(J_{14}\) uses both the original neutral raw028 and the two centered charge-three raw339 parts, not just the native-zero vectors. The pointwise identity is
\[
\begin{aligned}
1029 U_T={}&8{,}708{,}504-3481 a_7+353 a_8+86 a_{10}+35a_{11}
                    +11 a_{12}+4 a_{13}-13 a_{14}\\
 &+113P_7(T)-12P_8(T)-7P_{10}(T)-4P_{11}(T)-3P_{12}(T)
           -P_{13}(T)-2P_{14}(T)+21J_{14}(T).
\end{aligned}
\]
For two triangles \(T,S\), subtract their rows and combine with the [earlier pointwise \(V+20U\) congruence](../2026-12-21-triangle-pointwise-fricke-flag-balance/README.md) to obtain
\[
\Delta J_{14}\equiv
 8\Delta P_7+28\Delta P_8+35\Delta P_{10}+42\Delta P_{11}
       +21\Delta P_{12}+17\Delta P_{14}\pmod {49}.
\]
This does not assume absence of negative triangles of 337, and does not by itself exclude that branch.

## Derivation from the two existing scalar bases

Use the pointwise harmonics \(H_2=s^2-m/77\), \(H_4=s^4-ms^2/14+m^2/2254\), with \(m=\|x\|^2\). Use \(A_n^{(d)}\) for their original theta coefficients and \(R_{2,28},R_{4,28}\) for their weighted native dual sums. The coefficient of \(M t^{-6}\) in weight 26 is
\[
 c^{(4)}_{-6}=A^{(4)}_{14}+48A^{(4)}_7=49R_{4,28}.
\]
For the first equality, use the next row of the existing eta product inverse; the coefficients on original indices \(7,8,9,10,11,12,13,14\) are exactly \((48,0,0,0,0,0,0,1)\). For the second, the cusp's \(q^2\) coefficient is \(-49^{-6}c^{(4)}_{-6}=-7^{-10}R_{4,28}\). At degree two the earlier row is
\[
 c^{(2)}_{-6}
 =52 A^{(2)}_7+48A^{(2)}_8+28A^{(2)}_{10}+16A^{(2)}_{11}
   +12A^{(2)}_{12}+4A^{(2)}_{13}+A^{(2)}_{14}
 =-343 R_{2,28}.
\]

On either norm-28 shell the only absolute height four vectors are \(\pm e_T\), by equality in Cauchy, and there are no larger heights. On \(Y_{28}\) absolute height three is impossible by translation by \(\pm e_T\) to the empty \(Y_{14}\). On the original norm-28 shell translation similarly gives an exact bijection between absolute height three and original norm-14 absolute height one; the latter count is \(P_7(T)\). All original norm-14 heights are \(0,\pm1\) by their independent signed shores. The excess \(s^4-s^2\) is 12,72,240 at absolute heights two, three, four. It follows that
\[
\begin{aligned}
 R_{4,28}&=-R_{2,28}+12U_T+480-\frac4{253}|Y_{28}|,\\
 A^{(4)}_7&=\frac2{23}a_7,\qquad
 A^{(4)}_{14}=-P_{14}(T)+12J_{14}(T)+72P_7(T)+480+\frac8{23}a_{14}.
\end{aligned}
\]
Substitute these in the two cusp rows, as well as \(A_n^{(2)}=P_n(T)-2na_n/77\). The remaining scalar term equals the original population line of the asserted identity after using the published unweighted \(49|Y_{28}|,a_{13},a_{14}\) formulas. This derivation does not require the separate half-integral-weight representation for the triangle section. The congruence follows by eliminating \(\Delta P_{13}\) using the preceding pointwise \(V+20U\) modulus.

Summation over the 231 actual triangles gives \(\sum_T P_n(T)=6na_n\), and cancels the other ordinary counts:
\[
 49\sum_T U_T=\sum_T J_{14}(T)-661248+420N_{014}.
\]
This averaged relation has been checked independently as exactly *already implied* by the final138 atlas's T3 rows, with zero residual. It is not an additional global LP constraint. The displayed pointwise form identifies the true local counts relevant if a specific triangle can be imposed.

## Exact replay

Run `python3 verify.py` to replay the two cusp rows, the rational population substitution, and the congruence coefficients using the standard library.
