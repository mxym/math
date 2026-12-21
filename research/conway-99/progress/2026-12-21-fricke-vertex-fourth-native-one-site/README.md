# A native one-site census from the vertex quartic

Zhang, Yongxian

Work on the rank-38 six-type face \(\{016,020,125,127,226,337\}\). As in the [preceding Fricke work](../2026-12-21-negative-triangle-fricke-flag-census/README.md) let \(K'\) be the even level-seven lattice, \(Y_m=\{y\in7K'^*:\|y\|^2=m\}\), \(y_j=|Y_{14j}|\) for \(j=2,3\), \(B=N_{022}+2N_{333}\), \(C=2N_{335}\). Here \(N_{333}\) is the entire ordinary charge-\(+3\) population. Write \(S=C_{028}\), \(R=C_{042}\) for the entire **neutral native-zero** populations (both signs, including nonunits), and \(T=C_{123}-99\) for the number of genuine unit123s of station residue.

For any charge-\(a\) field \(v\), the native condition below means \(v+(a/9)\mathbf1\in7K'^*_{(7)}\) locally at the prime 7. Adding \(d_i\) changes its center by \(d_i+(1/9)\mathbf1=7P_Ee_i\), which preserves this local condition. If the centered object belongs to \(K'\), the condition is equivalent to membership in \(7K'^*\), since \(K'\) is unimodular away from 7. This distinction avoids treating one site translation with denominator nine as a global vector of \(7K'^*\).

Use the following three **marked coordinate** counts, each in its indicated positive charge and native residue:
\[
 M_{137}=\#(g,i):g\text{ of type }137,\ g_i=+1,\quad
 P_{236}=\#(v,i):v\text{ of type }236,\ v_i=-1,\quad
 P_{460}=\#(w,i):w\text{ of type }460,\ w_i=+1 .
\]
These denote raw shells, not true unit subpopulations. Write \(H=C_{222}\) (all are \(-1\) on a Hoffman independent 22-set), and let \(W_u,W_d\) be the two native charge-four norm-46 counts: exactly one \(+1\), or exactly one \(-2\), respectively. The norm-plus-signed-sum defect is two, so all unspecified nonzero coordinates in these two classes are \(-1\).

**Exact identity.**
\[
\begin{aligned}
 &24M_{137}+40P_{236}+8P_{460}+54736H+4592W_u+4480W_d
        +17280T+\frac{1408}{3}S+\frac43R\\
 &\quad=\frac{10264768}{21}+\frac{186104}{21}N_{014}
       +\frac{498928}{147}N_{016}+\frac{50336}{147}N_{020}
       +\frac{4920}{49}B-\frac{4880}{147}C-\frac{1232}{3}N_{333}.
\end{aligned}
\]
It does not involve the unknown number of negative triangles of the 337s, and does not by itself exclude the face.

## Physical fourth-power residues

The harmonic quartic is \(Q_V(x)=\sum_ix_i^4-2\|x\|^4/69\), since \(P_{E,ii}=4/9\) and \(\dim E=44\). Write \(R^V_m=\sum_{y\in Y_m}Q_V(y)\) and \(A^V_n=[q^n]\Theta_{K',Q_V}\). The [weight-26 identity](../2026-12-21-negative-triangle-fricke-level7/README.md) applies unchanged:
\[
 R^V_{42}+44R^V_{28}
       =A^V_{13}+574A^V_7+252A^V_8+40A^V_{10}+14A^V_{11}+4A^V_{12}.
\]

For a centered charge-three field \(x=b+\mathbf1/3\), its vertex fourth powers satisfy
\[
 \sum_ix_i^4=\frac53\|b\|^2-\frac{40}{27}\cdot33+\frac{99}{81}
       +\sum_i\big(b_i^4-b_i^2+\tfrac43(b_i^3-b_i)\big).
\]
The four nontrivial per-site defects at \(+2,-2,+3,-3\) are \(20,4,104,40\). At raw cost39 the baseline is \(52/3\); at raw cost53 it is \(122/3\). For a neutral field the defects at absolute labels two and three are \(12,72\). There are no absolute labels above three in either native shell used: subtracting/adding the appropriate site mark would give a lower norm than its new charge allows.

For the neutral part of \(Y_{28}\), the [exact native unit028 classification](../2026-12-21-last-six-native28-unit/README.md) gives \(12T-4E\) one-double and \(2E\) two-double fields, where \(E\) is the positive-edge stock of native true123. Hence its defect relative to fourth power 28 is \(144T\). For the centered part, \(+2\) raw339s correspond to \(222\) with a marked negative single \(i\) by subtracting \(d_i\), giving \(22H\); \(-2\) raw339s correspond to the unit class of \(446\) with its unique positive marked by adding \(d_i\), giving \(W_u\). These labels are all: the cost-39 defect is six, and adding at a negative double gives a \(446\) with its one positive already located, so there can be no second double; any negative triple would shift below cost 44. Thus
\[
 R^V_{28}=-\frac{124}{23}y_2+\frac{32}{3}S+144T+880H+8W_u .
\]

For the neutral part of \(Y_{42}\), shifting at a negative double gives \(137\) with a marked \(+1\) and is bijective with that class. Reversal gives the opposite sign. The total absolute-three **coordinate flags**, not merely the number of fields containing such a coordinate, are \(16632+152T\): the 8,316 literal station differences each have two such coordinates, while the remaining \(152T\) fields each have one. Its defect is therefore \(24M_{137}+72(16632+152T)\).

In the centered part of \(Y_{42}\), the raw charge-\(+3\) field has cost 53. The four site shifts and their inverses are
\[
\begin{array}{c|c|c|c}
 b_i & \text{operation from }b & \text{target marked field} & \text{count}\\\hline
 +2 & b-d_i & 236,\ i=-1 & P_{236}\\
 -2 & b+d_i & 460,\ i=+1 & P_{460}\\
 +3 & b-d_i & 222,\ i=0 & 77H\\
 -3 & b+d_i & 446,\ i=0 & 53W_u+56W_d .
\end{array}
\]
For example, in the \(-3\) case the new cost is \(53+23+2(-21+6)=46\) and the marked site is zero. The counts in the last two rows use the exact support sizes of their target profiles. Each target flag gives a raw353 with the required marked coordinate by the inverse translation, so the rows are exact without any uniqueness assumption on other exceptional sites. The opposite centered coset contributes equally. Altogether
\[
\begin{aligned}
 R^V_{42}
 ={}&-\frac{722}{69}y_3+\frac43 R
 +24M_{137}+72(16632+152T)\\
 &+40P_{236}+8P_{460}+16016H+4240W_u+4480W_d .
\end{aligned}
\]

## Replay of the final substitution

The ordinary neutral unit fields of costs 14,16,20,22 have fourth powers equal to their costs. The centered charge-three fields of raw costs 33,35,37 have fourth powers \(22/3,32/3,14\), respectively. Thus the successive coefficients of the original cusp are those numbers minus \(2(2n)^2/69\) times their populations. At \(n=11\) use \(22B-(88/3)N_{333}\) for the fourth power before the radial correction; at \(n=12,13\) use \((32/3)C\) and \(14a_{13}\). Substitution into the displayed Fricke relation, followed by the earlier unweighted elimination of \(a_{13},y_3,y_2\), gives the theorem. The arithmetic is reproduced with exact fractions:

```python
from fractions import Fraction as F
# affine coordinates: 1,N014,N016,N020,B,C,N333
y2_49=[-46424,35,25,8,3,1,0]
y3_plus=[206192,406,125,7,1,0,0]
a13=[113176,7,-2,7,2,1,0]
v=[0,574*(14-F(2*14**2,69)),252*(16-F(2*16**2,69)),
   40*(20-F(2*20**2,69)),14*(22-F(2*22**2,69)),
    4*(F(32,3)-F(2*24**2,69)),-F(14*88,3)]
out=[v[i]+(14-F(2*26**2,69))*a13[i]+F(722,69)*y3_plus[i]
     +(44*F(124,23)-39*F(722,69))*y2_49[i]/49
     -(72*16632 if i==0 else 0) for i in range(7)]
assert out==[F(10264768,21),F(186104,21),F(498928,147),
             F(50336,147),F(4920,49),-F(4880,147),-F(1232,3)]
assert [16016+44*880,4240+44*8,72*152+44*144]==[54736,4592,17280]
```
