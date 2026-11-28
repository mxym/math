# A degree–arity threshold for nonnegative Fourier certificates

This is an analytic consequence of the signed selector model and the Fourier splitting criterion in [FactorCubicFourierPositivity.md](FactorCubicFourierPositivity.md). It concerns positivity of the ordinary signed Boolean gap, not the exact computational complexity of its magnitude.

For an integer \(d\ge3\), let \(q_d>1\) be the unique solution of
\[
 (q_d-1)(1+q_d)^{d-1}=1.
\tag{1}
\]
If all variables occur at most \(d\) times, and each monomial has degree at least \(k\) with **\(q_d^k>2\)**, then the exact signed gap is strictly positive. In particular **occurrence at most three and minimum arity at least four** suffices, even if every variable of every monomial occurs exactly three times. No linearity hypothesis is needed. The degree-three minimum arity remains outside this general range when \(d=3\).

More generally, using the notation for the incidence polynomial, let \(h_e,b_e,c_e\) count variables of occurrences at least three, exactly two, and exactly one in term \(e\). For every term with \(h_e>0\) it is sufficient that \(2^{h_e+b_e/2}|z_e|\le q^{h_e}\) for some fixed \(1<q<q_d\); terms with \(h_e=0\) require only \(2^{b_e/2}|z_e|<1\). This gives a real multivariate region. The asserted bound is a sharp threshold for this **entrywise nonnegative Fourier splitting method** on a regular incidence pattern, in the sense explained below.

## Proof of the bound

The variable factors for occurrence two are converted to positive diagonal Fourier weights using the \(\sqrt2\) rescaling, so the monomial activity at its high incidences is \(a_e=2^{b_e/2}z_e\). Split it as \(\prod_{v\in H_e}\zeta_{ve}\) with any desired product sign and \(2|\zeta_{ve}|\le q\). At a high vertex the unnormalized transformed coefficient is
\[
 \frac12\left[1+\prod_{e\ni v}(1+2(-1)^{t_e}\zeta_{ve})\right],
\]
and a negative product has magnitude at most \((q-1)(1+q)^{d-1}<1\). Thus every such coefficient is strictly positive. The transformed selector equality is twice the even-parity indicator, while the transformed unary factors for \(h_e=0\) are strictly positive. The all-zero Fourier assignment proves strict positivity of the contraction, as in the companion note.

Use \(z_e=-2^{1-|e|}\) at the physical gap. If \(q_d^k>2\), choose \(q<q_d\) with \(q^k>2\). Note \(q_d\le q_3<5/4<\sqrt2\), since the left side of (1) increases with \(d\) at fixed \(q\) and exceeds one for \(q=5/4,d=3\). Therefore
\[
 2^{h_e+b_e/2}|z_e|=2^{1-c_e-b_e/2}
  < q^{|e|}\cdot q^{-c_e-b_e}=q^{h_e}.
\]
Here \(q^{|e|}\ge q^k>2\), \(2^{-c_e}\le q^{-c_e}\), and \(2^{-b_e/2}\le q^{-b_e}\). For \(h_e=0\) the direct bound is \(2^{b_e/2}|z_e|\le 2^{1-|e|/2}<1\). Indeed the stated inequality on \(k\) implies \(k\ge3\). For \(d=3\) one can choose \(q=6/5\), since \((6/5-1)(1+6/5)^2=121/125<1\) and \((6/5)^4>2\). This verifies the arity-four claim with rational comparisons only.

## Optimality for this local criterion on regular inputs

The bound \(q_d\) controls not merely uniform incidence splits. In any array \(q_1,\dots,q_d\ge0\) satisfying the entrywise nonnegativity test, one has
\[
 \prod_{j=1}^d q_j\le q_d^d.
\tag{2}
\]
If the maximum \(t\) is at most \(q_d\) this is immediate. Otherwise, the test gives \((t-1)\prod_{j\ne j_{\max}}(1+q_j)\le1\), so \(t\le2\). With positive \(q_j\) (a zero makes (2) trivial), concavity of \(u\mapsto\log(e^u-1)\) for \(u>0\) bounds the product of the other \(q_j\)'s by
\[
 \big[(t-1)^{-1/(d-1)}-1\big]^{d-1}.
\]
Indeed take \(u_j=\log(1+q_j)\) and use their sum bound, then exponentiate. The product with \(t\) is
\((1+w^{-(d-1)})(1-w)^{d-1}\) at \(w=(t-1)^{1/(d-1)}\), decreasing for \(0<w\le1\). At \(t=q_d\) it equals \(q_d^d\) by (1). This proves (2).

Take now a \(k\)-uniform hypergraph in which all used vertices have occurrence \(d\). If there are \(m\) terms and \(n\) used variables, then \(nd=mk\). At the physical gap each term's split needs \(\prod_{v\in e}q_{ve}=2^k\,2^{1-k}=2\). Multiplying over all vertices and using (2) gives \(2^m\le q_d^{nd}=q_d^{km}\), necessary for every local Fourier entry to be nonnegative in this representation, even with heterogeneous choices. Conversely if \(q_d^k\ge2\), equal magnitudes \(2^{1/k}\) and an arbitrary sign split per term meet the weak local criterion (which yields at least nonnegativity). On the strict side the all-zero contribution is positive. Hence this is an exact limitation of the certificate on a regular incidence pattern; it is not an example of a negative signed gap below the threshold.

There is no equality \(q_d^k=2\) for positive integer \(k\) and \(d\ge3\). For \(d=3\), \(q_d^d<2\) by \(q_3<5/4\), and for \(d\ge4\), \(d\log q_d\le d\,2^{1-d}\le1/2<\log2\). So equality would force \(k>d\). The polynomial \(X^k-2\) is irreducible by Eisenstein at 2, while \(q_d\) satisfies the degree-\(d\) rational polynomial from (1), so equality would force \(k\le d\), a contradiction. Exact rational bounds give the first cutoffs:
 
| \(d\) | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| First \(k\) | 4 | 7 | 13 | 25 | 47 | 92 | 181 | 359 | 714 | 1424 | 2844 |

The threshold grows on the scale \(2^{d-1}\) times \(\log 2\). In fact if \(\delta_d=q_d-1\), then \(\delta_d(2+\delta_d)^{d-1}=1\), so \(0<\delta_d\le 2^{1-d}\) and
\[
 \delta_d=2^{1-d}\big(1+O(d\,2^{-d})\big).
\]
This follows by factoring \(2+\delta_d=2(1+\delta_d/2)\) and bounding the logarithm. Thus \(\log 2/\log q_d=(\log 2)\,2^{d-1}(1+O(d2^{-d}))\). This is a bound for the local proof technique, not a claim that smaller-arity gaps turn negative.

Run [verify_factor_cubic_arity_threshold.py](verify_factor_cubic_arity_threshold.py) in ordinary Python to check the exact rational brackets and several regular and nonregular finite gap fixtures.
