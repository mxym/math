# Same-grid precision for the PRSD Gamma-prior comparison

This is a finite-precision supplement to the [fixed one-batch Gamma-prior comparison](https://github.com/mxym/math/blob/d341846855349bf37f40060614cd8bda5483bfda/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-prsd-gamma-prior-sphericalization.md). It does not change that theorem or its continuous parameter bound. It shows that the source and target may use the **same** dyadic grid, with an exact uniform null even in the finite model. Only the forward randomized comparison and the original average decision interface are involved.

## 1. Uniform stability of the added noise

Keep \(m\) for the number of places, \(n\) for field degree, \(\ell\) rows, and \(B>0\) and \(t_j\ge2\sqrt{k_jx}+2x\) from the fixed note. Thus \(x\ge1\). Temporarily suppress the subscript \(j\). Let \(w(z)=1+(k-\|z\|^2/B)/t\). The positive normalized density before the extra real-place convolution is \(p(z)=g_B(z)w(z)_+/(1+\beta)\). In direction \(v\), clipping introduces no boundary measure: \(w_+\) is locally Lipschitz, with weak derivative \(\boldsymbol1_{w>0}\partial_v w\). Since \(\partial_v g_B=-g_B\langle z,v\rangle/B\), for \(Z\sim N(0,BI_k)\) we have
\[
 \|\partial_v p\|_1
 \le \frac1{B(1+\beta)}
    \left[\mathbb E(w(Z)_+|\langle Z,v\rangle|)
          +\frac{2}{t}\mathbb E|\langle Z,v\rangle|\right]
 \le \frac{3\|v\|}{\sqrt B}.
\]
For the last inequality use Cauchy–Schwarz, \(\mathbb E w(Z)_+^2\le1+2k/t^2\) by the chi-square mean and variance, \(t\ge2\sqrt k+2\), and the normal absolute first moment. Convolution by the extra real-place probability measure preserves the bound. The product \(Q\) over \(m\) blocks then satisfies
\[
       \|\partial_v Q\|_1
          \le \frac{3}{\sqrt B}\sum_{j=1}^m\|v_j\|
          \le \frac{3\sqrt m}{\sqrt B}\|v\|.
          \tag{1}
\]
Here and below the norm of the derivative is an \(L^1\) norm of the density. Integrating along a line, or first smoothing in the Sobolev space \(W^{1,1}\) and taking limits, gives
\(\operatorname{TV}(Q,Q+v)\le3\sqrt m\,\|v\|/(2\sqrt B)\).

## 2. A single rounded interface

Let \(T\) be the invertible real matrix from orthonormal canonical coordinates to the supplied torus coordinates for one row. On the whole batch use its direct sum; its operator norm and inverse operator norm do not change. Let \({\cal R}_b\) be coordinatewise nearest rounding modulo one to the grid \(G_b=(2^{-b}\mathbb Z/\mathbb Z)^{n\ell}\), with a tie rule invariant under translating by grid elements. Use the finite randomized map
\[
                  {\cal R}_b(Y) \longmapsto
                      {\cal R}_b(Y)+{\cal R}_b(TQ) 
                      \quad\text{in }G_b ,
\]
where \(Y\) here is in torus coordinates and the independent correction is grouped as in the fixed note. For every deterministic value of \(Y\), its rounding changes a representative by a shift of Euclidean norm at most \(2^{-b-1}\sqrt{n\ell}\,\|T^{-1}\|_{\rm op}\) in canonical coordinates. Condition on \(Y\) and use (1), followed by data processing, to compare to the result of adding \(TQ\) to **unrounded** \(Y\) and then rounding. The use of the same grid is allowed because \({\cal R}_b(g+W)=g+{\cal R}_b(W)\) for \(g\in G_b\). The total variation bound on this discrepancy is
\[
             \frac{3\sqrt{m n\ell}\,\|T^{-1}\|_{\rm op}}
                       {4\sqrt B}\,2^{-b}.                 \tag{2}
\]
It is uniform over input values and therefore over conditioning on any design or prior. On a uniform finite null, adding any independent \(G_b\)-valued noise preserves exactly the whole uniform null, with no numerical loss.

For a randomized finite-bit sampler for \({\cal R}_b(TQ)\), cap rejection and couple approximate normal draws and acceptance decisions as in the fixed proof. To justify the final rounding independent of the input, write \(L\) for a nonzero row of the real coordinate map. The one-dimensional \(L\)-marginal of the unwrapped \(Q\) has a density whose weak derivative has \(L^1\) norm at most that of \(\partial_v Q\) for any \(L(v)=1\). This is just Fubini in orthogonal coordinates separating the coordinate \(L\); take \(v=L^T/\|L\|^2\). Periodization does not increase the derivative norm. The wrapped marginal is a probability density with supremum at most \(1+3\sqrt m/(\sqrt B\|L\|)\), since a periodic absolutely continuous function of mean 1 has supremum at most 1 plus its total variation. Thus coupling the computations to coordinate accuracy \(\delta\) changes the rounded result with probability at most the seed/acceptance failure probability plus \(O(n\ell\,2^b\delta(1+3\sqrt m/(\sqrt B\min_i\|T_i\|)))\). Choosing the needed bits is polynomial in \(n,\ell,b\), the available logarithmic parameter/basis bounds and \(\log(1/\eta)\) for any requested sampler error \(\eta\). On sampler failure use any fixed grid shift. This remains independent of the input, and exact finite uniformity is still preserved.

For the standard rounded PRSD alternative, (2) plus \(m e^{-x}/x+\eta\) bounds the distance to the exact rounded spherical law, jointly with the unchanged public data. With inverse-polynomial oracle advantage, that error is negligible when the prescribed cutoff \(x\), grid precision and sampler error give negligible terms individually. There is no claim for coarse fixed grids that fail (2).

## 3. Composition boundary

[PRSD §2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) stipulates sufficiently precise real inputs. Definitions 2.14–2.15 and 6.1 give a product conditional on one common parameter and one common prior draw per batch; the advantages are averaged over these. Theorem 6.2 / the proof of Lemma 6.6 use that averaged advantage at the initial standard query (their \(p_i(0,0)-p_\infty\)), and otherwise require an oracle, not conditional spherical accuracy at every query. The finite-grid mapping is one such oracle wrapper under the stated comparison. It does not require a query-by-query hybrid relative to independent spherical outputs at all the other parameter values. The published classical oracle construction inside the theorem and its quantum outer step keep their original hypotheses.
