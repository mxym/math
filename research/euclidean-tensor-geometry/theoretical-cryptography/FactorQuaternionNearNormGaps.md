# A near-norm quaternion evaluator under a uniform derivative-axis gap

This is an approximate-normalization result for real four-dimensional output, not just a stability statement for noisy observations of an exactly normed tensor. It has an additional global separation promise. It gives a sufficient restricted evaluator, not a way to verify that promise in general or compile arbitrary BQP circuits into it.

## Statement

For \(n\ge1\), let \(F:(\mathbb R^2)^n\to\mathbb H\) be real multilinear. At real product angles \(v_i=(\cos\theta_i,\sin\theta_i)\), use the notation \(F(\theta)\), and suppose
\[
                    \big||F(\theta)|^2-1\big|\le\epsilon
                         \quad\hbox{uniformly in }\theta.
\tag{1}
\]
Define \(Q=F/|F|\), the pure imaginary logarithmic derivatives \(V_i=Q^{-1}\partial_i Q\), and their unit directions \(u_i=V_i/|V_i|\). For the small \(\epsilon\) below, all of these are well defined. In fact \(|V_i|=1+O(\epsilon)\), as shown below.

Let \(0<\gamma\le1\) and \(\tau\ge0\). Suppose each pair \(i\ne j\) is of one of the following two kinds, with its type fixed on the **entire independent parameter torus**:
\[
     |u_i(\theta)\times u_j(\theta)|\le\tau \quad\hbox{everywhere},
   \qquad\text{or}\qquad
     |u_i(\theta)\times u_j(\theta)|\ge\gamma \quad\hbox{everywhere}.
\tag{2}
\]
There exist absolute constants \(c,C>0\) with the following property. If \(\epsilon\le c\gamma^3\) and \(\tau\le c\gamma^2\), then the empty, singleton and pair basis entries determine an order \(\pi\), leading unit \(Q(0)\), and axes \(u_i(0)\), whose word obeys
\[
 \sup_\theta\left|F(\theta)-
            Q(0)\prod_{i\in\pi}(\cos\theta_i+\sin\theta_i\,u_i(0))\right|
 \le C n^2(\tau+\sqrt\epsilon+\epsilon/\gamma).
\tag{3}
\]
If all pairs are of the separated kind, the right side can instead be \(C n^2\epsilon/\gamma\). The deterministic extractor needs \(1+n+\binom n2\) entries. Approximation and evaluation to any sufficient inverse-polynomial output error use polynomial bit time when the requested entries, target unit pairs and separation parameters are themselves uniformly available to polynomial bit precision. The right side must of course be smaller than the readout gap in an application.

## 1. Local pair constraints

Any fixed-order angular derivative of \(F\) is \(F\) evaluated at unit pairs rotated by suitable multiples of \(\pi/2\), from real multilinearity. Thus its norm is uniformly bounded by \(\sqrt{1+\epsilon}\), independent of \(n\). Write \(A=F\), \(B_i=\partial_iF\), \(D_{ij}=\partial_i\partial_j F\). At any fixed point of the parameter torus, changing \(\theta_i\) by \(\pm\pi/4\) and subtracting the squared norm bounds gives \(|\langle A,B_i\rangle|\le\epsilon\). Likewise \(|\langle B_i,D_{ij}\rangle|\), \(|\langle B_j,D_{ij}\rangle|\le\epsilon\) by putting the other site at its orthogonal unit input. At a two-site slice, use the four products \((A+sB_i+tB_j+stD_{ij})/2\), \(s,t\in\{\pm1\}\), and take the signed sum of their squared norms with weights \(st\). This gives
\[
       \big|\langle A,D_{ij}\rangle+\langle B_i,B_j\rangle\big|
                   \le 2\epsilon.
\tag{4}
\]
In particular the first and mixed second derivatives of \(|F|^2\) are \(O(\epsilon)\); its pure second derivative is \(2(|B_i|^2-|A|^2)=O(\epsilon)\).

Write \(r=|F|\) and \(h_i=\operatorname{Im}(Q^{-1}B_i)\). The real part of \(Q^{-1}B_i\) is \(O(\epsilon)\), and \(|h_i|=1+O(\epsilon)\), so \(u_i=h_i/|h_i|\), \(V_i=h_i/r\), and \(Q^{-1}B_i=u_i+O(\epsilon)\). All derivatives of \(Q,V_i\) up to any fixed finite order used here are bounded by absolute constants: differentiate the bounded-order trigonometric functions and \(r^{-1}\) using \(r\ge\sqrt{1-\epsilon}\).

For a pair put \(w=Q^{-1}D_{ij}\). By (4) and the other inner-product bounds,
\[
 \operatorname{Re}w=-\langle u_i,u_j\rangle+O(\epsilon),\quad
 |\langle\operatorname{Im}w,u_i\rangle|,
 |\langle\operatorname{Im}w,u_j\rangle|=O(\epsilon),\quad
 |w|^2=1+O(\epsilon).
\tag{5}
\]
If the pair is separated with \(s=|u_i\times u_j|\ge\gamma\), its imaginary part's component in the plane of the two axes has size \(O(\epsilon/s)\) by resolving along one unit axis and the normalized perpendicular component of the other. The remaining signed component \(\lambda\) is along their unit cross product. From (5), \(\lambda^2=s^2+O(\epsilon+\epsilon^2/s^2)\), so the distance from \(w\) to the nearer of \(u_i u_j,u_j u_i\) is \(O(\epsilon/s)\) under \(\epsilon\le c\gamma^3\). The two candidates have distance \(2s\ge2\gamma\). For small enough \(c\) the nearer one is unambiguously defined, continuously over the connected torus, so the same orientation applies everywhere. Write \(i\to j\) if it is \(u_i u_j\), and \(j\to i\) otherwise.

For a near-parallel pair (5) instead gives \(|\operatorname{Im}w|=O(\tau+\sqrt\epsilon)\), and \(w\) is within \(O(\tau+\sqrt\epsilon)\) of both products, with no need to orient this pair. In either type, replacing \(D_{ij}\) by \(\partial_i\partial_j Q\) and \(u_i\) by \(V_i\) costs \(O(\epsilon)\), by the first and two second derivative bounds on \(r\) and the formula \(Q=F/r\).

Differentiating \(V_i=Q^{-1}\partial_iQ\) gives the exact identities
\[
 \partial_iV_j=Q^{-1}\partial_i\partial_j Q-V_i V_j,\qquad
 \partial_jV_i-\partial_iV_j=[V_i,V_j].
\tag{6}
\]
Thus on a separated edge \(i\to j\), the field \(E_{ij}:=\partial_iV_j\) is uniformly \(O(\epsilon/\gamma)\). For a near-parallel pair both cross-derivatives are \(O(\tau+\sqrt\epsilon)\). Also \(\partial_i V_i=O(\epsilon)\). In fact \(V_i=\operatorname{Im}(\bar F B_i)/|F|^2\), and its numerator is independent of \(\theta_i\) since \(\partial_i B_i=-F\) and \(\bar B_i B_i-\bar F F\) is real.

## 2. The orientations are consistent

We use an elementary derivative bound repeatedly: a periodic smooth vector field of sup norm at most \(\eta\) and with a uniformly bounded second derivative in a specified variable has first derivative \(O(\sqrt\eta)\) in that variable. Taylor's formula over an increment of size \(\sqrt\eta\) proves it (and the zero case is immediate). Every field below has the required uniform second derivative bound by the fixed-order bounds after (4).

First, three separated edges cannot form a cycle \(i\to j\to k\to i\). Put \(d=\epsilon/\gamma\). Differentiate \(\partial_j V_i=[V_i,V_j]+E_{ij}\) in \(k\), use \(\partial_kV_i=E_{ki}\), \(\partial_kV_j=[V_j,V_k]+E_{jk}\), and interchange mixed derivatives. The derivative bound gives
\[
                [V_i,[V_j,V_k]]=O(\sqrt d)
\tag{7}
\]
uniformly, and likewise its cyclic permutations. On imaginary quaternions, \([a,b]=2a\times b\). Since \(|V_j\times V_k|\) is at least a constant times \(\gamma\), (7) says \(V_i\) has perpendicular component of length \(O(\sqrt d/\gamma)\) to the line of \(V_j\times V_k\). In particular all three mutual inner products are \(O(\sqrt d/\gamma)\). By \(\epsilon\le c\gamma^3\) and sufficiently small \(c\), and \(|V_i|=1+O(\epsilon)\), their scalar triple product has magnitude bounded away from zero everywhere. But then
\[
 \partial_j\langle V_i,V_k\rangle
       = 2\langle V_i\times V_j,V_k\rangle+O(d)
\]
has strictly nonzero magnitude bounded away from zero, because \(\partial_jV_k=E_{jk}\). Its sign cannot change as \(\theta_j\) varies over a circle, contradicting periodicity of \(\langle V_i,V_k\rangle\). This rules out the cycle.

The near-parallel relation is an equivalence relation if equal indices are included. Indeed the distance to an unoriented unit line satisfies the triangle inequality, is between the sine of the mutual line angle and \(\sqrt2\) times it, and so two near-parallel pairs through one index imply sine at most \(2\sqrt2\,\tau<\gamma\) for the third. By (2) that third pair is also near-parallel.

To compare two members \(i,k\) of one class, choose the fixed sign \(\sigma\) with \(|V_i-\sigma V_k|=O(\tau+\epsilon)\) uniformly. It is fixed across the torus because \(u_i\cdot u_k\) is continuous and bounded away from zero. In any variable \(j\), the derivative of this difference is \(O(\sqrt{\tau+\epsilon})\). If \(j\) belongs to another class, opposite orientations of the pair with \(i\) and the pair with \(k\) would imply that one of \(\partial_j V_i,\partial_j V_k\) is \(O(d)\) while the other is a commutator of magnitude at least a fixed multiple of \(\gamma\), up to \(O(d)\), by (6). This contradicts the derivative bound when \(\tau\le c\gamma^2\) and \(\epsilon\le c\gamma^3\). Thus all edges between two classes agree. The separated orientations on the classes form a tournament without directed triangles, hence are acyclic: a shortest longer directed cycle would have a chord giving a shorter one. Order the classes accordingly and the members within each class arbitrarily.

## 3. Evaluate the resulting word

The directions and pair types and orientations used above are visible at the zero-angle point: \(A=F_\varnothing\), \(B_i=F_{\{i\}}\), \(D_{ij}=F_{\{i,j\}}\). Classify a pair by the threshold \(\gamma/2\) for its sine, and orient a separated pair by the nearer product in (5). Under the promises these comparisons have margins at least a positive constant times \(\gamma\), so it suffices to read the entries to a small enough multiple of \(\gamma\) (and finer precision for evaluating the final axes to the desired output accuracy). All ops are fixed-dimensional quaternion arithmetic, scalar square roots bounded away from zero in normalizations, and sorting. No condition on derivatives at unqueried parameters needs to be checked by the evaluator, because it is supplied as (2).

Let \(\Delta=\tau+\sqrt\epsilon+\epsilon/\gamma\); in the all-separated case use \(\Delta=\epsilon/\gamma\). Along the chosen order, the derivative \(\partial_j V_i\) is \(O(\Delta)\) for every earlier \(j\), by the local estimates, and \(\partial_i V_i=O(\epsilon)\). Set the angles one at a time in that order, leaving later angles zero. On the \(i\)-th coordinate segment, \(V_i\) differs from \(u_i(0)\) by \(O(i\Delta)\): vary the earlier coordinates and the current angle from the zero point, through angles of length at most \(\pi\) each, and integrate the derivative bounds and use \(|V_i(0)|=1+O(\epsilon)\). Along that segment \(\partial_iQ=QV_i\). Comparing to the constant-generator solution that right-multiplies by \(e^{\theta_i u_i(0)}\) gives an error at most the integral of the generator difference; this follows by differentiating \(Q(\theta_i)e^{-\theta_i u_i(0)}\) and using unit norm. Errors from preceding segments are not amplified by unit quaternion multiplication. Summation gives \(O(n^2\Delta)\). Replacing \(Q\) by \(F\) adds \(O(\epsilon)\), proving (3). The word factors themselves are computed directly as \(a_i+b_i u_i(0)\), with no need to compute inverse trigonometric functions.

This is a true uniform norm-stability bound conditional on the axis dichotomy. It can apply with arbitrarily many variables, for example exact quaternion products with two consecutive blocks of distinct fixed axes, and sufficiently small perturbations thereof. In general the angular commutator can pass from large to zero, so the dichotomy is a substantive restriction. The theorem does not establish it for arbitrary compact circuit outputs.

[Exact four-dimensional tensor factorization](FactorQuaternionNormedTensor.md) treats exact normalization without an axis gap, by a different algebraic argument. Here (6) is the elementary quaternion form of the Maurer–Cartan identity; its direct derivation is given to keep the derivative-order argument independent of any geometric existence theorem.

Run `python3 verify_factor_quaternion_near_norm_gaps.py` without `-O` for exact local-slice and differentiated-identity tests and reconstruction on perturbed block examples. These finite calculations do not replace the uniform analytical proof.
