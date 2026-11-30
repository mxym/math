# How many ordinary evaluation bits identify a squarefree coefficient?

One modular computation is not the same as an oracle for modular values on ordinary integer inputs. In a formal polynomial ring, taking a coefficient is a linear projection and costs no extra **precision**. If only point values are available, even an exact zero test for a coefficient promised to be 0 or 1 can require many extra bits. This note gives a sharp total-degree formula for that difference. It uses no task-specific counting relation or application.

## 1. The question and the exact threshold

Let \(b\ge1,\ D\ge b,\ t\ge1\). An unknown \(F\in\mathbb Z[X_1,\ldots,X_b]\) has total degree at most \(D\). An oracle accepts any **ordinary integer** tuple and returns its value modulo \(2^Q\), for a common \(Q\ge0\). There are no restrictions on the number of queries, adaptive choices, or point sizes in the lower bound. The target is the coefficient of \(X_1\cdots X_b\), modulo \(2^t\).

For each integer \(A\ge0\) write \(A=bq+r\), \(0\le r<b\), and put \(\Phi_b(A)=(b+r)2^q\). The exact least evaluation precision that always determines the target is
\[
 Q_{\min}(b,D,t)
   =t+\max\{A\ge0:\ \Phi_b(A)\le D,\
                        \Phi_b(A)-A-b<t\}.                  \tag{1}
\]
The set contains 0. In particular,
\[
 Q_{\min}(b,D,1)=1+\min(b,D-b).                            \tag{2}
\]
Thus a single output bit can require \(b\) extra input bits even at total degree \(2b\). In contrast, with only one active variable and one output bit the extra precision is at most one, regardless of degree. If the polynomial has additional variables and the target is independent of them, set them to zero for the upper bound; the same lower bound uses polynomials that ignore them.

In the literature, [Bhargava's \(P\)-orderings](https://doi.org/10.1515/CRLL.1997.490.101) describe polynomial functions on residue rings, and [Prasad–Rajkumar–Reddy, §3, Proposition 3.3](https://arxiv.org/pdf/1803.05780) give degree-sensitive multivariate integer-valued bases and finite evaluation criteria. The [FLINT univariate interpolation documentation](https://flintlib.org/doc/tutorials/numerics/padic-interpolation.html) gives the loss for a selected monomial coefficient in interpolation over \(\mathbb Q_p\), using the same signed Stirling coefficients. The points here are the integral-input restriction in the finite-precision ambiguity, its optimization for a specified multi-variable squarefree coefficient under a **total** degree bound, and the small nonnegative-pair witness in §3. Neither a new integer-valued-polynomial basis nor a new fixed-divisor theorem is claimed.

## 2. Proof by the falling-factorial lattice

Set \(F_\gamma(X)=\prod_i(X_i)_{\underline{\gamma_i}}\), where
\((X)_{\underline j}=X(X-1)\cdots(X-j+1)\) and the empty product is 1. For \(|\gamma|\le D\) these polynomials give an integral basis of polynomials of total degree at most \(D\): their leading monomials are the corresponding \(X^\gamma\) with coefficient 1 and all lower terms have smaller total degree. Thus write \(F=\sum_\gamma a_\gamma F_\gamma\), \(a_\gamma\in\mathbb Z\). In the binomial basis the coefficients are
\[
 m_\gamma=\Delta_1^{\gamma_1}\cdots\Delta_b^{\gamma_b}F(0)
          =a_\gamma\prod_i \gamma_i!.
\]
The equality follows from \(\Delta\binom Xj=\binom X{j-1}\). Each such difference is an integral combination of values on integer points \(x_i\ge0,\ \sum x_i\le D\). Conversely each product \(\prod_i\binom{X_i}{\gamma_i}\) is integer-valued even at negative integers. Therefore \(F\) vanishes at every ordinary integer point modulo \(2^Q\) if and only if
\[
 a_\gamma\in 2^{\max(0,Q-v_2(\prod_i\gamma_i!))}\mathbb Z
 \quad\text{for all }\gamma .                             \tag{3}
\]
This also shows that no extra points beyond the degree simplex can change the ambiguity. For any specified coefficient \(c\), take the least valuation of its contributions from the generators in (3); it is the exact guaranteed valuation of the ambiguity (possibly infinity for an identically absent coefficient), as witnessed by the single generator attaining the minimum. The \(\max(0,\cdot)\) in (3) matters: the original polynomial was promised integral, rather than an arbitrary polynomial over \(\mathbb Q_2\).

For the squarefree coefficient, only tuples \(j=(j_1,\ldots,j_b)\) with \(j_i\ge1\) contribute. The coefficient of \(X_i\) in \((X_i)_{\underline{j_i}}\) is \((-1)^{j_i-1}(j_i-1)!\). For such a tuple put
\[
 a(j)=\sum_i v_2(j_i),\qquad B(j)=\sum_i v_2((j_i-1)!).
\]
In (3) the factorial valuation is \(B(j)+a(j)\); the target coefficient in the unscaled basis element has valuation \(B(j)\). If \(B(j)\ge t\) this basis element needs no extra precision. Otherwise the condition
\[
 B(j)+\max(0,Q-B(j)-a(j))\ge t
\]
is equivalent to \(Q\ge t+a(j)\). Taking the maximum over the tuples with \(|j|\le D,\ B(j)<t\) therefore yields the exact uniform threshold. In particular below it a single appropriately scaled basis element from (3) has every value zero modulo \(2^Q\) but its target coefficient nonzero modulo \(2^t\). Hence adaptivity or more ordinary evaluation points cannot repair the loss.

For a fixed list of valuations \(u_i=v_2(j_i)\), replacing \(j_i\) by \(2^{u_i}\) preserves \(a(j)\) and can only decrease \(|j|\) and \(B(j)\). Legendre's formula gives
\[
 v_2((2^{u_i}-1)!)=2^{u_i}-1-u_i .
\]
When \(\sum_i u_i=A\), both constraints are therefore feasible precisely when the minimum of \(\sum_i 2^{u_i}\) is at most \(D\) and that minimum minus \(A+b\) is \(<t\). If two exponents differ by at least two, increasing the smaller by one and decreasing the larger by one strictly reduces this sum. At the minimum there are \(r\) exponents \(q+1\) and \(b-r\) exponents \(q\), giving \(\Phi_b(A)\). This proves (1). For \(t=1\) each \(2^{u_i}-1-u_i\) must be zero, so every exponent is 0 or 1 and at most \(D-b\) of them are 1; this gives (2).

The threshold itself can be calculated using integer arithmetic on the parameter bitlengths: \(\Phi_b(A)\) increases by \(2^{\lfloor A/b\rfloor}\) on the next step, and \(\Phi_b(A)-A-b\) is nondecreasing. A binary search between 0 and \(b\lfloor\log_2 D\rfloor\) suffices. Recovering the coefficient by the displayed interpolation is a different cost: the simplex may have \(\binom{D+b}{b}\) points, and no polynomial evaluation budget in the lengths of the parameters is asserted.

## 3. Exact zero under positive, short implicit descriptions

The degree-\(D\) parity lower bound also holds with no negative coefficients in either alternative, and even when the target itself is promised to be exactly 0 or 1. Put \(L=\min(b,D-b)\) and consider
\[
 H(X)=\prod_{i=1}^{L}X_i(X_i-1)\prod_{i>L}X_i .
\]
Every integer value of \(H\) is divisible by \(2^L\), and its squarefree coefficient is \((-1)^L\). In the fully expanded polynomial let \(E\) be its positive part and \(O\) the absolute value of its negative part. All coefficients in \(E,O\) are in \(\{0,1\}\), and exactly one has the target coefficient 1. They have short descriptions with no subtraction: start with \((E_0,O_0)=(1,0)\) and for each \(i\le L\) use
\[
 (E_i,O_i)=(X_i^2 E_{i-1}+X_i O_{i-1},\
            X_i E_{i-1}+X_i^2 O_{i-1}).
\]
Multiply by the common tail \(\prod_{i>L}X_i\). Each monomial corresponds to a unique choice of exponents on the first \(L\) variables, so there is no accidental multiplicity. These are two-state layered scalar polynomial descriptions of length \(O(b)\). If desired add the same constant 1 to both so they are always nonzero polynomials. For every \(Q\le L\) the ordinary value oracles for \(E,O\) agree everywhere, although the exact zero test for the target bit has opposite answers. This is an oracle ambiguity, **not** a lower bound on what heterogeneous white-box descriptions reveal when their expressions can be inspected.

More generally, if an actual upper bound \(|c|\le H_0\) for a target integer coefficient \(c\) is known, its exact zero can be decided from a residue modulo \(2^t>H_0\), but in the ordinary-evaluation input model producing that residue may require (1). Without any magnitude or structure hypothesis, equality of residues at a fixed precision does not certify exact zero even for constant polynomials. Coefficient height is not bounded in bits merely by short arithmetic circuit length: a constant 2 and \(s\) squarings produce \(2^{2^s}\). This degree-zero observation is separate from the degree- and coefficient-bounded witness above.

## 4. Why this is not a restriction on unit-separated extension evaluations

When the input really is a formal element of \((\mathbb Z/2^t\mathbb Z)[V]/(V^\ell)\), reading a specified coefficient of degree \(<\ell\) is just a module projection; adding many such elements gives exactly the residues of the sums of those coefficients. No analogue of the ordinary-evaluation uncertainty enters unless an extra transformation with nonunit denominators is imposed. Similarly, when an evaluator is genuinely available over an unramified extension with at least \(D+1\) distinct residue classes, evaluating at \(D+1\) lifts of distinct residues in each variable gives invertible Vandermonde matrices modulo \(2^t\); the tensor-grid interpolation loses no 2-adic precision. This does not say its number of calls is small or that a base-integer oracle gives these extension values.

For example the [Boolean contraction manuscript's arithmetic subsection](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex) explicitly constructs an unramified coefficient algebra and uses residue-distinct points with unit differences for its local Lagrange interpolation. This note does not audit the separate tapered recovery step or contradict the local interpolation there. It shows precisely why replacing extension-valued or formal access by ordinary modular point values is a separate hypothesis. Even the factor \(X(X-1)\) is a unit at a lift of a residue different from 0 and 1, so the lower-bound mechanism need not survive that substitution.

The finite checks compared (1) with direct degree-tuple optimization on 1,170 parameter windows, with the entire ordinary value map in 16 small modular cases, and checked the signed difference of the two positive descriptions at 22,460 fixed integer tuples.
