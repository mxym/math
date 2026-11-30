# A rank obstruction after the scalar relative-trace interface

The Peikert–Pepin subfield interface retains total module rank. This note gives a precise obstruction to removing that rank **after the scalar trace**, in a model which requires preservation for every declared affine label and keeps the same finite coefficient ring. The public coefficient recoding may be randomized and nonlinear, the label chart need not be linear, and even allowing a different arbitrary response kernel for every input and output coefficient pair does not evade the obstruction.

We give an exact statement for finite CRT products of chain rings, including the coefficient quotients of number-field maximal orders, and a quantitative average statement over any finite field. The results are no-go statements about a specified forward interface, not a method for processing Ring-LWE observations.

## 1. Model, distinction from ordinary decision, and results

Let \(R\) be a finite nonzero commutative ring. Fix source module rank \(d\) and proposed target rank \(t\ge1\). In a supplied coefficient context \(a\in R^d\) and declared label \(s\in R^d\), the source scalar response has a law \(\mu_{a\cdot s}\) indexed by the scalar \(a\cdot s\in R\). It need not be continuous or Gaussian. In fact for each fixed coefficient context the source law may depend on that context as well; only its dependence on the label must factor through the source scalar. The corresponding target law in coefficient context \(b\in R^t\) and label \(L(s)\) is \(\nu_{b\cdot L(s)}\), where \(L:R^d\to R^t\) is a fixed, surjective map, not assumed linear. Let
\[
 \delta=\min_{y\ne y'}\mathrm{TV}(\nu_y,\nu_{y'})>0
\]
be the separation of the declared target response laws. Such separation holds for distinct finite translation labels of a centered wrapped Gaussian or any mixture of finite wrapped Gaussian covariances, because its Fourier coefficients are strictly positive and the torus characters separate distinct translations.

The input coefficient \(a\) is uniform. A recoding chooses \(b\) by any law depending on \(a\), with marginal \(b\) uniform over \(R^t\). This law does not see the response or the label. To give the interface as much freedom as possible, it may choose an arbitrary response kernel \(K_{a,b}\) for each pair \((a,b)\) in the coefficient coupling. The kernel itself does not know the declared \(s\); it is tested for conditional forward preservation by comparing
\[
 K_{a,b}\mu_{a\cdot s}\quad\text{and}\quad \nu_{b\cdot L(s)}.
\tag{1}
\]
This model asks to preserve each labeled conditional law, which is stronger than testing only the marginal law after averaging over a hidden label. It also isolates one scalar response after trace. It does not assume that every reduction must have this form.

* **Exact obstruction.** If \(R\) is a finite product of finite chain rings and \(d>t\), (1) cannot hold exactly for all stated coefficient pairs and labels. In fact it cannot hold uniformly within error strictly less than \(\delta/2\). If a coefficient-only recoding can reject and demands uniform \(b\) conditionally on acceptance, the same conditional guarantee forces
  \[
  \Pr(\mathrm{accept})\le \frac{|R|^t-1}{|R|^d\,\rho_t(R)},\qquad
       \rho_t(R)=\prod_{\mathfrak m\ {\rm maximal}}
                      \bigl(1-|R/\mathfrak m|^{-t}\bigr).
  \tag{2}
  \]
  In particular this upper bound is \(|R|^{-(d-t)}\) when \(R\) is a field. This is a necessary bound only, not a procedure for selecting coefficients or processing samples.
* **Average quantitative obstruction.** If \(R=\mathbb F_Q\), say \(L\) is also balanced, meaning that uniform \(s\) gives uniform \(L(s)\), as expected of a deterministic chart retaining the uniform target label. Then without rejection the mean conditional TV in (1), averaged over the coefficient coupling and independent uniform \(s\), satisfies
  \[
     \mathbb E_{a,b,s}\mathrm{TV}\bigl(K_{a,b}\mu_{a\cdot s},
                          \nu_{b\cdot L(s)}\bigr)
       \ \ge\ \frac{\delta}{4}
          (1-Q^{-1})(1-Q^{-t})(1-Q^{-(d-t)/2})
          \quad(d>t).
  \tag{3}
  \]
  This is a constant fraction of \(\delta\), for all \(Q\ge2\) and positive integer ranks with \(d>t\). No lower bound on \(\delta\) uniform in heat scale or dimension is asserted.

## 2. Exact conditional preservation forces enough coefficient directions

Call a row \(b\in R^t\) unimodular if its dot-product map from \(R^t\) is onto \(R\). This holds exactly when \(b\) is not identically zero in any of the residue fields; a uniform \(b\) is unimodular with probability \(\rho_t(R)\) by CRT.

Fix an allowed coefficient pair \((a,b)\) with \(b\) unimodular. If \(a\cdot s=a\cdot s'\), the source law in (1) is identical, and so is its image under \(K_{a,b}\). The two target laws must then coincide under exact preservation, or by the triangle inequality if both conditional errors are strictly below \(\delta/2\). Therefore
\[
 b\cdot L(s)=\pi_{a,b}(a\cdot s)
\]
for a function \(\pi_{a,b}\) defined initially on the image of \(a\cdot s\). The left side ranges over all of \(R\) because \(L\) is onto and \(b\) is unimodular. Hence \(a\) is unimodular too, and \(\pi_{a,b}\) is a bijection of the finite set \(R\). If \(L(s)=L(s')\), injectivity now forces \(a\cdot(s-s')=0\).

Let \(J\) be the \(R\)-submodule of \(R^d\) generated by all such same-fiber differences. A largest fiber of \(L\) has size at least \(|R|^{d-t}\); subtracting any one member of that fiber shows \(|J|\ge |R|^{d-t}\). All source rows admitting any unimodular \(b\) must be in \(J^\perp\) for the \(R\)-valued dot product, and none can be zero.

For completeness, \(|J|\cdot |J^\perp|=|R|^d\) for the rings in the statement. On a finite chain ring choose an additive character not trivial on the smallest nonzero ideal, using separation by characters of the finite additive group. Its kernel cannot contain any nonzero ideal, since each such ideal contains that smallest ideal. The product of these characters over the CRT factors also has this generating property. It realizes a perfect additive dual pairing \((a,s)\mapsto\chi(a\cdot s)\) on \(R^d\). The additive annihilator under this character is precisely the \(R\)-valued dot-product annihilator of \(J\): if \(a\cdot s\ne0\) for some \(s\in J\), the ideal it generates is not in the character kernel, and \(J\) is closed under scalar multiples. The usual additive character count gives the identity. This standard duality is included explicitly; compare [Wood, *Duality for modules over finite rings and applications to coding theory*](https://muse.jhu.edu/pub/1/article/849/summary).

Thus at most \(|R|^t-1\) source rows can give accepted unimodular target rows. The total probability of that event is at most \((|R|^t-1)/|R|^d\), regardless of the randomization or rejection. The marginal uniformity of accepted \(b\) gives (2). For full acceptance and \(d>t\) the bound is strictly below \(\rho_t(R)\): each factor \(1-|R/\mathfrak m|^{-t}\) is at least \(|R/\mathfrak m|^{-1}\), and the product of the residue field sizes is at most \(|R|\). Thus \(\rho_t(R)\ge |R|^{-1}\), whereas \((|R|^t-1)/|R|^d<|R|^{-1}\). This proves the exact and uniform-error obstructions.

## 3. Averages over a field: prediction is nearly reciprocal

Now \(R=\mathbb F_Q\). For a fixed pair \((a,b)\), let \(X=a\cdot s\), \(Y=b\cdot L(s)\) for \(s\) uniformly distributed. Write
\[
 e(a,b)=1-\mathbb E_X\max_y\Pr(Y=y\mid X)
\]
for the minimum mismatch probability of a deterministic mathematical function of \(X\) predicting \(Y\). This is a statistic of the finite label experiment, not a prediction of an unobserved label from noisy data. For a fixed \(X\), compare the common image law \(K_{a,b}\mu_X\) with two independent target laws indexed by \(Y,Y'\) drawn from the same conditional \(Y\) distribution. The triangle inequality gives
\[
 \mathbb E_s\mathrm{TV}\bigl(K_{a,b}\mu_X,\nu_Y\bigr)
        \ \ge\ \frac{\delta}{2}\Pr(Y\ne Y'\text{ in this conditional coupling})
        \ \ge\ \frac{\delta}{2} e(a,b).
\tag{4}
\]
The last inequality uses \(\sum p_y^2\le\max_y p_y\), and averages over \(X\).

For \(a\ne0,b\ne0\), both \(X\) and \(Y\) are uniform on the field, using the balance of \(L\). Let \(f(X)\) be a most-likely deterministic prediction of \(Y\). Its distribution is within \(e(a,b)\) of uniform, by the given coupling with \(Y\). For a function \(f\) on a uniform \(Q\)-element set this TV is exactly \(1-|\operatorname{im}f|/Q\), by counting missing output values. Consequently some bijection of the field differs from \(f\) on at most \(e(a,b)Q\) input values: retain one preimage for each existing value and match the remaining inputs to the missing values. As a purely finite combinatorial assertion, there is therefore a bijection \(\pi\) with \(\Pr[\pi(X)=Y]\ge1-2e(a,b)\).

Define \(p_a\) to be the maximal probability of guessing \(a\cdot s\) from the *declared* label chart \(L(s)\), without any noisy response data. Since \(Y\) is a function of \(L(s)\), the existence of \(\pi\) implies \(p_a\ge1-2e(a,b)\). Thus for \(a,b\ne0\),
\[
 e(a,b)\ge(1-p_a)/2 .
\tag{5}
\]
If \(a=0,b\ne0\), the exact value is \(e(a,b)=1-1/Q\), since \(X\) is constant and \(Y\) uniform. The other cases are not needed.

Let \(c_a\) be the average, over a uniform chart value \(L(s)\), of the conditional collision probability of \(a\cdot s\). For two independent \(s,s'\) in the same chart fiber, \(\Pr[s=s']=Q^{t-d}\) by balance. For \(s\ne s'\) the probability over uniform \(a\) that \(a\cdot s=a\cdot s'\) is exactly \(1/Q\), since a nonzero difference induces a surjective linear functional. It follows that
\[
 \mathbb E_a(c_a-Q^{-1})=(1-Q^{-1})Q^{t-d},
 \qquad
 \mathbb E_a\mathbf1_{a\ne0}(c_a-Q^{-1})
       =(1-Q^{-1})(Q^{t-d}-Q^{-d}).
\tag{6}
\]
The second formula subtracts \(c_0-1/Q=1-1/Q\) on the single zero row. For a distribution \(p\) on \(Q\) values, Cauchy–Schwarz gives
\[
 \max p_y-Q^{-1}
   \le \sqrt{(1-Q^{-1})(\sum_y p_y^2-Q^{-1})};
\]
apply it to the difference from uniform, against a coordinate indicator minus \(1/Q\). Averaging the square root over chart values yields
\(p_a-Q^{-1}\le\sqrt{(1-Q^{-1})(c_a-Q^{-1})}\).

Finally write \(\rho=1-Q^{-t}\), \(\rho_0=\Pr(a=0,b\ne0)\), and \(\rho_1=\rho-\rho_0\). Weight the last bound by \(\mathbf1_{a\ne0,b\ne0}\), and apply Cauchy–Schwarz and (6), without assuming independence of \(a,b\):
\[
 \mathbb E\mathbf1_{a\ne0,b\ne0}(p_a-Q^{-1})
   \le (1-Q^{-1})\sqrt{\rho_1(Q^{t-d}-Q^{-d})}.
\]
Combining this with (5) and the \(a=0\) case lower bounds \(\mathbb E e(a,b)\) by
\[
 \frac{1-Q^{-1}}2\bigl(2\rho_0+\rho_1
               -\sqrt{\rho_1(Q^{t-d}-Q^{-d})}\bigr)
 \ \ge\ \frac{1-Q^{-1}}2\,\rho\,\bigl(1-Q^{-(d-t)/2}\bigr),
\]
because \(Q^{t-d}-Q^{-d}=\rho Q^{t-d}\) and \(\rho_1\le\rho\). Plugging into (4) proves (3). In particular there is no exception at \(Q=2,t=1,d=2\) from treating the zero source coefficient as an ordinary row.

The collision identity in (6) uses the standard universal-hash calculation (see [Carter–Wegman](https://www.sciencedirect.com/science/article/pii/0022000079900448)); what is needed here in addition is near-reversibility under two uniform marginals and the weighted treatment of zero and nonzero coefficient pairs. We make no novelty claim for the standard collision calculation.

## 4. Which part of the public reduction this addresses

[Peikert–Pepin, Theorem 6.1](https://eprint.iacr.org/2019/878.pdf) maps an upper rank-one instance over a degree-\(d\) extension to lower module rank \(d\), pairing uniform coefficients with the relative trace-dual label chart and taking a scalar trace of the response. The lower absolute degree times rank is the original absolute degree, so decreasing \(d\) on the same lower ring would decrease this total rank. The cited result gives exactly a conditional family whose scalar dependences have the form in §1. In this situation \(R\) in the note is the finite quotient of the lower maximal order by the declared ideal modulus. It is a product of the local chain-ring quotients. The finite codifferent is free of rank one over it (local ideal invertibility and CRT), so identify its **scalar labels** with \(R\) for the dot-product calculation; this identification makes no assumption about the Euclidean geometry of representative labels. The complete scalar response law at a given label remains on its stipulated torus. The field bound (3) applies when this quotient is a field, not automatically when it is a product of fields. The exact bound applies to both.

The [trace-image module hardness comparison](https://github.com/mxym/math/blob/841c6f0449028ddcd43c0b771d21c7af57cbbfce/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-trace-image-module-hardness-interface.md) changes the forward error law of that oracle while retaining rank. The obstruction here explains why simply changing affine labels after the scalar trace at the **same quotient** does not remove the rank, even with coefficient-dependent kernels. It is distinct from both that prior comparison and the earlier [same-width chart criterion](https://github.com/mxym/math/blob/841c6f0449028ddcd43c0b771d21c7af57cbbfce/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-cyclotomic-spherical-chart-compatibility.md), which concerns same-rank bijections and requires one response operation for all coefficient pairs.

There are published changes in total rank which change the modulus and the error promise, e.g. [Albrecht–Deo's rank/modulus comparison](https://eprint.iacr.org/2017/612.pdf). They do not preserve the exact same-quotient interface of this theorem. The theorem does **not** rule out using the full upper-field response before trace, a recoding that jointly sees many response rows, changing the modulus, or preserving only a hidden-label average decision experiment. It gives no hardness for those cases, no practical distinguishing test, and no standard-LWE solution. The evidence is a theoretical incompatibility of conditional laws, not a measurement on any cryptographic system.

The accompanying finite verifier checks the counts for small CRT rings and the balanced-field collision and reciprocity inequalities on small artificial tables. It does not implement a reduction or process observations.
