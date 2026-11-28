# Sharp corrections and spectral-box extrema for three exponential traces

Write \(\tau(M)=\operatorname{tr}(M)/d\) for \(d\times d\) matrices. The direct three-factor expression \(\operatorname{Re}\tau(e^A e^B e^C)\) does not in general dominate \(\tau(e^{A+B+C})\). We give two separate sharp results: a correction for equal-amplitude centered Hermitian involutions, and the exact minimum of the product expression over arbitrary independent spectral bounds. The latter does not assume involutions or centering; it is a statement about the product expression, not a sharp bound for the difference of the two expressions in the general case.

## 1. Exact Golden–Thompson defect for centered equal-amplitude involutions

Let \(X,Y,Z\) be Hermitian involutions, that is, \(X^2=Y^2=Z^2=I\), and suppose \(\tau(X+Y+Z)=0\). Put \(S=X+Y+Z\), \(t\ge0\), \(c=\cosh t\), and \(s=\sinh t\). Set
\[
 A_t=\frac12(c-1)^2(c+2),\qquad T_t=1-A_t=\frac12(3c-c^3).
\]
Then
\[
 \boxed{\quad
 \tau(e^{tS})-\operatorname{Re}\tau(e^{tX}e^{tY}e^{tZ})\le A_t.
 \quad} \tag{1}
\]
For \(t>0\), equality holds exactly at \(S=0\). In every dimension in which the trace hypothesis is possible (the positive even dimensions), these extremizers exist. If \(c<\sqrt3\), the exact multiplicative correction is
\[
 \boxed{\quad
 \tau(e^{tS})\le
 \frac{2}{3c-c^3}\operatorname{Re}\tau(e^{tX}e^{tY}e^{tZ}).
 \quad} \tag{2}
\]
For \(t>0\) equality is again exactly \(S=0\). If \(c\ge\sqrt3\), no positive multiplicative factor works, even in dimension two. For \(t=0\), both expressions are one, the additive defect is zero, and all triples have equality.

### 1.1. From the noncommutative product to a scalar cubic

By cyclicity of the trace and reversal under conjugation,
\[
 \tau(S^2)=3+2\tau(XY+YZ+ZX),\qquad
 \tau(S^3)=7\tau(S)+6\operatorname{Re}\tau(XYZ).
\]
In the second identity, words with all letters equal contribute \(\tau(S)\), and words with exactly two equal contribute \(6\tau(S)\). The six words with three distinct letters give three copies each of \(\tau(XYZ)\) and its conjugate. Expanding \(e^{tX}=cI+sX\) and the other two factors gives
\[
 \operatorname{Re}\tau(e^{tX}e^{tY}e^{tZ})=\tau(L_t(S)),\quad
 L_t(x)=c^3+c^2s x+\frac{cs^2}{2}(x^2-3)+\frac{s^3}{6}(x^3-7x). \tag{3}
\]
This polynomial is the cubic interpolant to \(e^{t x}\) at \(x=-3,-1,1,3\). To see this without coefficient matching, apply (3) to scalar involutions \(X,Y,Z\in\{-1,1\}\), whose sums take precisely these four values and whose exponentials commute.

### 1.2. A single supporting line on the entire spectral interval

Write \(f_t(x)=e^{tx}-L_t(x)\). Its value and derivative at zero are
\[
 f_t(0)=A_t,\qquad b_t:=f_t'(0)=t-s+s^3/6.
\]
For \(t>0\) we claim
\[
 f_t(x)\le A_t+b_t x\quad(-3\le x\le3),
 \qquad\text{with equality only at }x=0. \tag{4}
\]
For \(|x|\le1\), \(e^{tx}\le c+s x\) by the exponential secant line. Thus \(f_t''(x)=t^2e^{tx}-s^2(c+s x)<0\), since \(s>t\) and \(c+s x\ge e^{-t}>0\). This proves the strict supporting-line property in this interval. For \(1\le|x|\le3\), the Lagrange remainder for cubic interpolation has the sign of \((x^2-1)(x^2-9)\), since the fourth derivative of \(e^{tx}\) is positive; at an interpolation node the remainder is zero. Hence \(f_t(x)\le0\) there.

To see that the same tangent line is strictly positive throughout the latter region, \(b_0=0\), \(b_t'=A_t\), and \(A_t'=3s^3/2\), where primes here differentiate in \(t\). For \(c>1\),
\[
 s^6-\big[(c-1)^2(c+2)\big]^2
 =(c-1)^3(3c+5)>0.
\]
It follows that \(A_t'-3A_t>0\), so \(A_t-3b_t>0\) by integration from zero. Since \(b_t>0\), the tangent value \(A_t+b_t x\) is at least \(A_t-3b_t>0\) on \([-3,3]\). This completes (4).

Now \(-3I\le S\le3I\), and \(\tau(S)=0\). Taking the normalized spectral trace in (4) proves (1), including strictness unless \(S=0\). More quantitatively, the same proof gives
\[
 A_t-\big(\tau(e^{tS})-\operatorname{Re}\tau(e^{tX}e^{tY}e^{tZ})\big)
 \ \ge\ \gamma_t\tau(S^2),\quad
 \gamma_t=\min\left\{\frac12(s^2-t^2)e^{-t},\frac{A_t-3b_t}{9}\right\}>0 \tag{5}
\]
for \(t>0\). The first coefficient follows by bounding \(f_t''\) on \([-1,1]\) and integrating twice from zero; the second follows from the positive tangent lower bound and \(x^2\le9\) outside that interval.

### 1.3. The multiplicative threshold and equality

For \(|x|\le3\),
\[
 L_t(x)-L_t(0)-L_t'(0)x
   =\frac{s^2 x^2}{6}(3c+s x)\ge0,
\]
strictly when \(t>0\) and \(x\ne0\). Thus \(T=\operatorname{Re}\tau(e^{tX}e^{tY}e^{tZ})\ge L_t(0)=T_t\). If \(T_t>0\), (1) gives \(\tau(e^{tS})/T\le1+A_t/T\le1/T_t\). If \(S=0\) the numerator is one and \(T=T_t\), saturating this. If \(T_t\le0\) the same triple disproves any positive multiplicative factor.

For completeness, \(S=0\) makes \(XY+YX=-I\) because \((X+Y)^2=Z^2=I\). Then \(V=(2Y+X)/\sqrt3\) is a Hermitian involution that anticommutes with \(X\), so \(V\) is a unitary correspondence between the \(+1\) and \(-1\) eigenspaces of \(X\). In a paired orthonormal basis every such triple is a direct sum of the same real two-dimensional blocks:
\[
 X=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 V=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 Y=-X/2+\sqrt3 V/2,\qquad Z=-X/2-\sqrt3 V/2.
\]
The trace hypothesis already forces \(d\) even, since the trace of each involution is congruent to \(d\) modulo two. The explicit blocks give equality in every even dimension.

## 2. Exact product minimum for arbitrary independent spectral boxes

Let \(A_i\) be arbitrary complex Hermitian \(d\times d\) matrices with \(-t_i I\le A_i\le t_i I\), where \(t_i\ge0\). Put
\[
 u_i=\tanh t_i,\quad
 q=\max\{0,\,2\max_i u_i-\textstyle\sum_i u_i\},\quad
 B=\prod_i\cosh t_i,\quad
 T_2=B\!\left(1-\frac12\sum_i u_i^2+\frac12 q^2\right),\quad
 T_1=e^{-\sum_i t_i}.
\]
There is no restriction on ranks or traces. The exact minimum, attained by real symmetric choices, is
\[
 \boxed{\quad
 \min_{A_1,A_2,A_3}\operatorname{Re}\tau(e^{A_1}e^{A_2}e^{A_3})
  =T_1+\frac{2\lfloor d/2\rfloor}{d}\min\{0,T_2-T_1\}.
 \quad} \tag{6}
\]
The maximum is \(e^{\sum_i t_i}\), by the operator norm bound, and all intermediate real values are attained: the domain is connected and the objective is continuous. For independent intervals \(\alpha_i I\le A_i\le\beta_i I\), apply (6) with \(t_i=(\beta_i-\alpha_i)/2\) and multiply by \(e^{\sum_i(\alpha_i+\beta_i)/2}\). Equivalently, if the positive definite factors themselves have spectra in \([m_i,M_i]\), then \(u_i=(M_i-m_i)/(M_i+m_i)\) after dividing the factors by \(\sqrt{m_i M_i}\).

In particular, the product trace has nonnegative real part for all such triples **in every dimension** if and only if
\[
 \boxed{\quad \sum_i\tanh^2(t_i)\le2.\quad} \tag{7}
\]
This is the criterion in any fixed even dimension as well. In odd dimensions the prefactor in (6) gives the exact difference from that criterion. With strict inequality in (7) the real part is strictly positive. At equality in (7), zero is attained in every even dimension, but not in odd dimensions.

### 2.1. Endpoint reduction and two-dimensional blocks

Let \(P_i=e^{A_i}\). The choices of \(P_i\) are precisely the positive matrix intervals \([e^{-t_i}I,e^{t_i}I]\), independently, since every matrix in the interval has a Hermitian logarithm with the stated bound. A global minimum exists by compactness. Its value is unchanged if one minimizes in \(P_1\) and then in \(P_2\) successively using endpoints of their spectral intervals: each separate minimization is of \(\operatorname{tr}(H P)\) for a Hermitian \(H\), and choosing the lower endpoint on \(H\)'s nonnegative eigenspace and the upper endpoint on its negative eigenspace minimizes it. Thus we can take
\[
 P_1=c_1(I+u_1 X),\qquad P_2=c_2(I+u_2 Y),
 \qquad c_i=\cosh t_i,
\]
where \(X,Y\) are Hermitian involutions. This remains valid for a zero width by using an arbitrary involution in the unused term.

We use the finite-dimensional two-projection reduction, classically due to [Halmos](https://doi.org/10.1090/S0002-9947-1969-0251519-5). An elementary proof with involutions is as follows: \(XY\) is unitary and \(X(XY)X=(XY)^*\). For each conjugate pair of nonreal eigenvalues of \(XY\), pair an orthonormal basis of one eigenspace with its image under \(X\). The paired lines give orthogonal common two-dimensional blocks for \(X,Y\), since \(Y=X(XY)\). On the two real eigenspaces \(XY=\pm I\), \(Y=\pm X\) and both are simultaneously diagonalizable. In a nonreal paired block \(X,Y\) are both traceless and \(XY+YX=2k I\) for a real \(k\in[-1,1]\). Conversely every \(k\in[-1,1]\) is achieved by the real pair \(X=\mathrm{diag}(1,-1)\), \(Y=kX+\sqrt{1-k^2}\,V\), using the involution \(V\) from Section 1.3. At \(k=\pm1\) this real pair is commuting, but it can still be used as a two-dimensional witness.

Since \(\operatorname{Re}\operatorname{tr}(P_1 P_2 P_3)=\operatorname{tr}(H P_3)\), where \(H=(P_1P_2+P_2P_1)/2\), a minimizing \(P_3\) can be chosen separately on the eigenspaces of each of those blocks. On any one-dimensional block the result is bounded below by \(T_1\) and that cost is attained by using all lower endpoints. On a two-dimensional block the eigenvalues of \(H\) are
\[
 c_1c_2(a+v),\quad c_1c_2(a-v),\qquad
 a=1+u_1u_2 k>0,\quad
 v=\sqrt{u_1^2+u_2^2+2u_1u_2 k}.
\]
Here \(v\) is the magnitude of the traceless part, since \((u_1X+u_2Y)^2=v^2 I\).

If \(a-v\ge0\), use \(P_3=e^{-t_3}I\) in this block. Its normalized trace cost is at least
\[
 e^{-t_3}c_1c_2(1-u_1u_2)=e^{-t_3}\cosh(t_1-t_2)\ge T_1.
\]
If \(a-v<0\), the signs of the two eigenvalues are opposite. The minimizing \(P_3\) uses \(e^{-t_3}\) on the first and \(e^{t_3}\) on the second, giving normalized cost
\[
 B(a-u_3 v)=B\!\left(1-\frac12(u_1^2+u_2^2+u_3^2)
                             +\frac12(v-u_3)^2\right). \tag{8}
\]
This expression is also attained for every real pair parameter \(k\) by that same endpoint choice on the two eigenlines, whether or not the signs are opposite. If \(v=0\), one may choose any two orthogonal lines; the expression is still correct.

### 2.2. Closed form, dimension correction, and sign

As \(k\) varies, \(v\) runs over \([|u_1-u_2|,u_1+u_2]\), possibly a singleton. The minimum of (8) over this interval is attained at the projection of \(u_3\) onto it. The distance from \(u_3\) to the interval is \(q\), because the three nonnegative \(u_i\) satisfy every triangle inequality precisely when \(q=0\), and otherwise exactly one exceeds the sum of the others. Thus a two-dimensional block has cost at least \(\min(T_1,T_2)\), and both \(T_1\) and \(T_2\) are attainable two-dimensional costs. The witness giving \(T_2\) uses the indicated real pair \(X,Y\) at the minimizing parameter and the real eigenprojectors of \(H\). If \(T_2<T_1\), tile with \(\lfloor d/2\rfloor\) such blocks and one \(T_1\) scalar if necessary; if \(T_2\ge T_1\) take scalar lower endpoints everywhere. The two-projection reduction proves no further improvement is possible. This gives (6).

If \(q>0\), the largest \(u_i\) is greater than the sum of the other two, and
\(\sum u_i^2\le2\max_i u_i^2<2\), since \(t_i\) are finite. The same strict inequality holds on the triangle-degenerate boundary when the largest equals the sum of the others. If \(\sum u_i^2\ge2\), consequently \(q=0\) and the sign of \(T_2\) is exactly the sign of \(2-\sum u_i^2\). Since \(T_1>0\), (6) now gives each assertion in (7).

## 3. Comparison with earlier results

The failure of the direct three-factor analogue and Pauli counterexamples go back to [C. J. Thompson](https://doi.org/10.1512/iumj.1971.21.21037); see also [Forrester–Thompson, Section 3](https://arxiv.org/abs/1408.2008), Eq. (3.23), and [Bebiano–Lemos–Soares](https://doi.org/10.1007/978-3-031-02104-6_1). The two-dimensional counterexample family is not itself the novelty claimed here. It is the universal upper extremum under the stated trace and spectral assumptions in (1)–(2), and the dimension-dependent independent spectral-box minimum in (6), that are proved. The density-matrix [numerical ranges of Bargmann invariants](https://arxiv.org/abs/2506.13266) concern a different normalization and constraints; in the projection limit of the equally bounded two-dimensional blocks, their familiar pure-state value \(-1/8\) agrees with (6) after rescaling by the upper endpoints and using unnormalized trace. The multivariate Golden–Thompson theorem of [Sutter–Berta–Tomamichel](https://arxiv.org/abs/1604.03023), like Lieb's original triple extension, instead uses an integral of different expressions. Neither is contradicted, nor is the sharp correction for general bounded Hermitian differences claimed here.
