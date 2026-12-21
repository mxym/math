# The last unweighted coefficient and two vertex covariance identities

Zhang, Yongxian

This continues the scalar and triangle-specific Fricke identities for the rank-38 face \(\{016,020,125,127,226,337\}\). Use the same even level-seven lattice \(K'\), and let \(a_n=\#\{x\in K':\|x\|^2=2n\}\). In the indicated range
\[
 (a_7,a_8,a_9,a_{10},a_{11},a_{12},a_{13})
 =(N_{014},N_{016},0,N_{020},B,C,2N_{337})
\]
where \(B=N_{022}+2N_{333}\), \(C=2N_{335}\). For the next shell,
\[
 a_{14}=N_{028}^{\mathrm{raw,all}}+2N_{339}^{\mathrm{raw,all}} .
\]
The first count is oriented neutral; the second counts every charge-\(+3\), cost-39 field, with no restrictions on doubled entries. These are the whole original shells, not only native-zero directions. Write \(y_2=|Y_{28}|\), \(y_3=|Y_{42}|\) for the native dual shell totals.

## The last coefficient of weight 22

For the ordinary theta at weight 22 the coefficient of \(M_0t^{-7}\) is \(117649\), as fixed by the constant term at the Fricke cusp. The last row of the triangular series inverse, including \(a_0=1\), is
\[
 c_{-7}=14561+288a_7-35a_8+27a_{10}+7a_{11}+4a_{12}-5a_{13}+a_{14}.
\]
Together with the earlier \(a_{13}=113176+7a_7-2a_8+7a_{10}+2B+C\), this gives
\[
 \boxed{a_{14}=668968-253N_{014}+25N_{016}+8N_{020}+3B+C.}
\]
It is a necessary population identity and does not by itself exclude the face.

## All ordered vertex pairs

Define the integral symmetric matrices
\[
 M_n=\sum_{\substack{x\in K'\\\|x\|^2=2n}} (3x)(3x)^\top,\qquad
 M^*_m=\sum_{y\in Y_m}(3y)(3y)^\top,\qquad W=27I-9A+J .
\]
The factor three ensures integrality even in either nonneutral centered coset. Ordered indices \(i,j\) are the actual graph vertices. Then
\[
\boxed{
\begin{aligned}
52M_7+48M_8+28M_{10}+16M_{11}+12M_{12}+4M_{13}+M_{14}
        +343M^*_{28}
 &= (69488+4N_{014}+20N_{016}+10N_{020}+4B+2C)W,\\
4018M_7+1512M_8+160M_{10}+42M_{11}+8M_{12}+M_{13}
        +7M^*_{42}+336M^*_{28}
 &= (239232+546N_{014}+180N_{016}+12N_{020}+2B+28y_2)W .
\end{aligned}}
\]

To prove this, take any real vector \(u\) on vertices. With \(P_E=W/63\), the quadratic
\[
 H_u(x)=(u\cdot x)^2-\|P_Eu\|^2\|x\|^2/44
\]
is harmonic on \(E_{-4}\). The previous weight-24 computation applies without a particular choice of \(u\). Its \(c_{-6}=-343R_{2,28}\) and \(c_{-5}=-7(R_{2,42}+48R_{2,28})\) give the vanishing of the trace-free parts of the displayed left-hand matrices, by polarization. All the matrices have image in \(E_{-4}\), so each is a multiple of \(P_E\), hence of \(W\). As \(\mathrm{tr}\,W=2772\), the multiple on the first line is
\[
 \frac{14\cdot52a_7+16\cdot48a_8+20\cdot28a_{10}
  +22\cdot16B+24\cdot12C+26\cdot4a_{13}+28a_{14}+343\cdot28y_2}{308}.
\]
Substituting the formulas for \(49y_2,a_{13},a_{14}\) gives the claimed first multiple. In the second line the dual terms, before dividing the numerator by 308, can be written
\(294(y_3+39y_2)-2058y_2\); using the two earlier dual-shell cardinality identities and \(a_{13}\) yields the second multiple.

In particular these give exact vertex-pair congruences modulo 343 and modulo 7 respectively when the native matrices are removed. Whether an existing finite statistic atlas already implies the same rows is a separate question; no new exclusion follows simply from rewriting them.

## Finite exact replay

The [included verifier](verify.py) uses the ordinary-weight-\(22\) product generator from the [two-angle census](../2026-12-21-negative-triangle-fricke-flag-census/README.md). Run `python3 verify.py`. Its already defined `invert`, applied to this last row, gives

```python
assert [invert(k)[14] for k in (0,7,8,10,11,12,13,14)] == [
    14561,288,-35,27,7,4,-5,1]
```

The affine trace eliminations reduce to the following integer checks, written in coordinates \((1,N_{014},N_{016},N_{020},B,C)\):

```python
y2_49=[-46424,35,25,8,3,1]
y3_plus=[206192,406,125,7,1,0]
a13=[113176,7,-2,7,2,1]
a14=[668968,-253,25,8,3,1]
e1=[0,14*52,16*48,20*28,22*16,24*12]
e2=[0,14*4018,16*1512,20*160,22*42,24*8]
assert [e1[i]+104*a13[i]+28*a14[i]+196*y2_49[i]
        for i in range(6)]==[308*v for v in (69488,4,20,10,4,2)]
assert [e2[i]+26*a13[i]+294*y3_plus[i]-218*y2_49[i]
        for i in range(6)]==[308*v for v in (239232,546,180,12,2,0)]
```
