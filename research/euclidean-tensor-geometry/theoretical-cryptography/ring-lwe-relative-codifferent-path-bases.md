# Path bases give a smaller spherical loss in cyclotomic field lifting

[Gentry–Halevi–Peikert–Smart, Field Switching, Lemma 2.6 and §3.1 Lemma 3.1](https://web.eecs.umich.edu/~cpeikert/pubs/ring-switching.pdf) use an explicit relative codifferent basis for a full-rank comparison from a smaller cyclotomic field. Their basis is scaled orthogonal when no new odd prime is added to the conductor. Its codifferent-direction largest singular value pays a factor \(\sqrt p\) for a new odd prime \(p\), relative to the natural prime-power scale. We replace this factor by \(\sqrt{2+2\cos(\pi/p)}<2\). The map is still a genuine relative basis, so it uses exactly the relative degree many input coordinates and has no missing residue labels at any modulus. Independent, explicitly known Gaussian padding gives spherical output.

For a dyadic base and a single new odd prime, with arbitrary allowed prime-power lifts, the displayed maximum singular value is exact: every optimal relative basis is a collection of paths in a particular orthogonal root-space decomposition. The result pertains to continuous forward laws and the stated small-field-label decision reduction, not to recovery of labels, a general Ring-LWE solver, or a claim about deployment.

## 1. The full-rank result and its range

For a cyclotomic index \(m\) define its effective index \(M=m/2\) if \(m\equiv2\bmod4\) and \(M=m\) otherwise. This only removes the redundant factor 2, so the cyclotomic field and its ring of integers do not change. Given nested indices \(m_0\mid m\), the effective indices obey \(M_0\mid M\). Put \(F=\mathbb Q(\zeta_{M_0}), K=\mathbb Q(\zeta_M)\), \(n_0=[F:\mathbb Q]\), \(n=[K:\mathbb Q]\), and \(d=n/n_0\). Write \(D_F,D_K\) for the codifferent lattices in the canonical real Euclidean spaces. The convention is that the squared canonical norm is the sum over **all** embeddings of the absolute-value squares; a complex place therefore contributes twice the squared complex modulus.

Let \(P\) be the set of odd primes dividing \(M\) and not \(M_0\), and let \(\epsilon_2=2\) if \(2\mid M\) and \(2\nmid M_0\), and 1 otherwise. For \(p\in P\) put \(\lambda_p=2+2\cos(\pi/p)\). There is an explicitly computable \(F\)-linear isomorphism
\[
    W:F^d\longrightarrow K,\qquad
     W(D_F^d)=D_K,
\]
whose operator norm for the canonical Euclidean spaces is exactly
\[
         \mu=\|W\|_{\rm op}
           =\left(\frac{\epsilon_2 M_0}{M}
                              \prod_{p\in P}\lambda_p\right)^{1/2}.
          \tag{1}
\]
In fact its whole input Gram matrix is a tensor product described below. Thus \(\mu\sqrt d=\prod_{p\in P}\sqrt{(1-1/p)\lambda_p}\le2^{|P|}\). In the codifferent direction of GHPS Lemma 2.6, the standard construction uses \(\prod_{p\in P}p\) instead of \(\prod_{p\in P}\lambda_p\) in this squared norm. The factors agree at \(p=3\), or if \(P\) is empty; for \(p\ge5\) they improve by \(\sqrt{\lambda_p/p}\) in width. This is a one-sided optimization for the codifferent map, not a claim about the condition number of both primal and dual maps together.

The exact minimum over all such \(W\) is proved here if \(F\) is a dyadic cyclotomic field (including \(\mathbb Q\)) and \(M\) contains only powers of 2 and powers of a single odd prime \(p\). If several new odd primes occur, (1) is a construction; it is not asserted to minimize over relative bases mixing the tensor factors.

## 2. Local bases and the tensor identity

When \(M\) is factored into distinct-prime powers, the tensor of their rings of integers maps onto \(R_K=\mathbb Z[\zeta_M]\): the local roots belong to \(R_K\), and their powers multiply to \(\zeta_M\) by Bezout/CRT on the relatively prime conductors. Both sides are free over \(\mathbb Z\) with the same rank \(\varphi(M)\), so the map is an isomorphism. The trace pairing on pure tensors is the product of the local trace pairings (the embeddings are all tuples). Thus the analogous tensor assertion holds for codifferents by taking trace-dual bases. The same reasoning identifies the full canonical Euclidean map with the tensor product of the local maps after a coordinate permutation. Equivalently one can work on their complexifications, with the full embedding matrices, and then restrict to the conjugate-symmetric real forms. The singular values agree, because these matrices intertwine the respective conjugations: any complex vector decomposes into two real-form vectors with orthogonal real/imaginary norm squares.

For each \(p^a\Vert M\), write \(b=v_p(M_0)\) and use the following local map; its domain coefficient space has the local canonical metric.

* **Already present, \(1\le b\le a\).** Use relative basis \(p^{-(a-b)}\zeta_{p^a}^j\), \(0\le j<p^{a-b}\), for the map from copies of the codifferent of the \(p^b\) field. The power decomposition of \(R_{p^a}\) over \(R_{p^b}\) has precisely these powers without scaling. The cyclotomic derivative formula gives the absolute codifferent ideal \(p^{-a}(1-\zeta_p)R_{p^a}\) up to a root-of-unity unit; relative to the base codifferent the extra factor is \(p^{-(a-b)}\). Fixing one base embedding, its \(p^{a-b}\) lifts differ by all \(p^{a-b}\)-th root phases on \(\zeta_{p^a}\), so the columns are orthogonal of squared norm \(p^{-(a-b)}\). This includes the identity when \(a=b\).

* **New prime 2.** The effective index has \(a\ge2\). The codifferent is \(2^{-(a-1)}R_{2^a}\) and its scaled power basis is orthogonal of squared norm \(2^{-(a-1)}\), by the same trace orthogonality. The base is the rational field. Here \(2^{-(a-1)}=2\cdot2^{-a}\), producing \(\epsilon_2\).

* **New odd prime \(p\).** First, for index \(p\) alone let
  \[
     A_{p-1}=\{(v_0,\ldots,v_{p-1})\in\mathbb Z^p:\ \textstyle\sum_i v_i=0\},
     \qquad \Phi(v)=\frac1p\sum_{i=0}^{p-1} v_i\zeta_p^i.
  \]
  The trace identity \(\operatorname{Tr}(\zeta_p^{i-j})=p\boldsymbol1_{i=j}-1\) gives \(\|\Phi(v)\|^2=\|v\|^2/p\). For \(0\le j\le p-2\), the path roots \(e_j-e_{j+1}\) form an integral basis of \(A_{p-1}\); their images are \((1-\zeta_p)\zeta_p^j/p\), a basis of the codifferent by the same derivative formula. This proves the asserted lattice similarity. The path Gram is the tridiagonal matrix \(L_p\) of size \(p-1\) with diagonal 2 and adjacent entries \(-1\). Its sine eigenvectors give eigenvalues
  \[
                    2-2\cos(\pi h/p),\qquad 1\le h\le p-1 .
  \]
  The largest is \(\lambda_p\). Composing this map with the first construction from index \(p\) to index \(p^a\) yields \(p^{a-1}\) orthogonal copies of the root-space map, with full Gram \(p^{-a}\,I_{p^{a-1}}\otimes L_p\).

Tensoring these maps and multiplying their scalar factors proves (1). Their lattice isomorphisms show simultaneously that \(W(D_F^d)=D_K\), not merely that the image has finite index or that the linear map has full rank. It follows that all finite grid label groups modulo any integer \(q\), including ramified or composite moduli, map bijectively. The compact continuous tori likewise map isomorphically under the same real \(W\).

## 3. Sharp dyadic-base obstruction and equality

Suppose now \(F\) is dyadic and \(K\) has exactly the stated two-prime form with a new odd prime \(p\). The constructions just proved identify the relative module, after removing the common scale \((\epsilon_2 M_0/M)^{1/2}\), with \(H\) copies of the augmentation module
\[
    \{(b_0,\ldots,b_{p-1})\in R_F^p:\ \textstyle\sum_i b_i=0\},
         \qquad H=d/(p-1).
\]
To interpret this identification, the rational embedding of each path root is the \(p^{-1/2}\)-scale isometry above; the other orthogonal factors multiply this by a scalar and introduce the \(H\) blocks. Extend that identification \(F\)-linearly. At each embedding \(\sigma:F\to\mathbb C\), the complexification of an arbitrary relative basis then has a rectangular matrix \(B_\sigma=(\sigma(b_{ji}))\), where each column sums to zero in every block of \(p\) rows. The map's squared norm divided by \(\epsilon_2 M_0/M\) is \(\max_\sigma \|B_\sigma\|_{\rm op}^2\). The coefficient condition is exact for any \(W\) in §1: since \(D_F\) is a nonzero invertible fractional \(R_F\)-ideal, cancel \(D_F\) from the equality of modules. In the augmentation coordinates the columns must therefore form an \(R_F\)-basis of the full block module.

Consider a basis for which this normalized squared norm is at most \(\lambda_p<4\). For every column,
\[
          \frac1{n_0}\sum_\sigma\sum_j|\sigma(b_{ji})|^2 <4.
          \tag{2}
\]
If \(F=\mathbb Q\) this is the ordinary integral coefficient energy. Otherwise in the dyadic power basis the normalized trace form is exactly the ordinary sum of squares of integral coefficients, by the orthogonality of distinct powers. Thus every nonzero entry costs an integer at least 1 in (2), with cost 1 precisely a signed power-basis monomial. Each nonzero block must contain at least two nonzero entries because its sum is zero. A single block of three entries would force all three to have energy 1, but the sum of three signed standard coordinate vectors cannot vanish (reduce the sum of coordinates modulo 2). So each column is supported in one block and is \(u(e_i-e_j)\) there, where \(u\) is a signed power monomial: the two entries are opposites and their total energy is \(2\|u\|_{\rm avg}^2<4\). At every embedding \(|\sigma(u)|=1\).

By rank, each block must have exactly \(p-1\) columns and the endpoint graph must be a spanning tree. Indeed any cycle gives a linear relation among its oriented edges after dividing columns by their units, while fewer than \(p-1\) edges do not span the augmentation space. After removing the unit phases on columns, \(B_\sigma B_\sigma^*\) on that block is the usual tree Laplacian. For any tree of maximum degree \(\Delta\), its largest eigenvalue is at least \(\Delta+1\): assign \(\Delta\) at a maximizing vertex, \(-1\) at its neighbors, and 0 elsewhere in the Laplacian Rayleigh quotient. The incident edges alone give \(\Delta(\Delta+1)^2/(\Delta^2+\Delta)=\Delta+1\). Any nonpath tree has \(\Delta\ge3\), so would violate (2)'s spectral bound \(\lambda_p<4\). Every block is therefore a path (arbitrary vertex ordering, orientation and monomial column phases are allowed); conversely all such choices attain \(\lambda_p\), and the path roots do form a full integral basis. In particular (1) is optimal without a promise of a tensor-relative basis in this dyadic/single-odd-prime case.

Among fixed linear relative-basis maps with independent additive padding, this also gives the smallest possible spherical target width: covariance can only increase in the positive-semidefinite order. On the unwrapped spaces the input is Gaussian and any independent padding that produces a Gaussian has the forced Gaussian characteristic function, requiring the covariance difference to be positive semidefinite. This sharpness does not quantify all nonlinear maps or padding known only modulo the torus.

## 4. The forward and decision consequence

The source framework is exactly GHPS Lemma 3.1: use the codifferent *public coefficient* convention, a fixed common label in \(R_F\) (or one drawn from a stipulated law over \(R_F\)), uniform design in \(D_F/qD_F\), and continuous errors on the canonical space. For a batch of \(d\) independent rows conditional on that common label, the \(F\)-linearity of \(W\) gives the larger-field affine law under the *same subfield label*. On the null, the same map preserves uniform designs and independent Haar responses because the finite and compact group maps are both isomorphisms. The comparison applies to independent groups of \(d\) rows if more output rows are requested. No coefficient is conditioned to be a unit, and no factorization of \(q\) is needed.

With source spherical width \(\alpha\) (covariance \(\alpha^2 I/(2\pi)\)), the unwrapped induced covariance is \(\alpha^2 WW^*/(2\pi)\). Independent centered Gaussian padding of covariance
\[
         \frac{\alpha^2}{2\pi}(\mu^2 I-WW^*)\succeq0
          \tag{3}
\]
makes the output **exactly** spherical of width \(\alpha\mu\) in the continuous model. Uniform Haar is still unchanged. Any prescribed larger width is also possible. This gives a classical, full-dimensional comparison to the same forward spherical model class without requiring a scaled-orthogonal relative basis. If used with a decision oracle, it transfers the distinguishing advantage in the direction of GHPS Lemma 3.1 and costs \(d\) input rows per output, just as in that lemma. It supplies no such oracle. In particular the target label is drawn from the original subfield law, not uniform on the larger ring. This direct comparison is not uniform in arbitrary \textit{prescribed} larger-field labels. For the standard full-uniform **average** decision interface, however, the usual label randomization is available: take a single independent uniform additive shift in \(R_K/qR_K\), common to the whole output batch, and translate the affine origin by the product of each public coefficient and this shift. The output label is then uniform over the whole residue ring, regardless of the input subfield label. Conditional on the public coefficients and shift, Haar is invariant. These are standard translations (see the discussion of uniformizing the label before [PRSD Lemma 6.8](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf)). The convention that places the codifferent in the label and uses public coefficients in \(R_K/qR_K\) is equivalent for these fields: choose any explicit principal codifferent generator, relabel the two finite factors by it and its reciprocal, and leave the response and noise unchanged. The products in the signal agree. If one writes the responses on \(K_{\mathbb R}/D_K\) with signal divided by \(q\), scale both spaces back from the displayed \(qD_K\) convention by \(1/q\); the width ratio \(\mu\) is unchanged. This optional step does not remove the small-field source assumption, change the \(d\)-to-1 sample count, or yield the hardness of a prescribed larger-field label. Any quantum outer reduction invoked to substantiate source hardness remains quantum.

Construction and sampling use the given ring representations and no lattice basis search. The explicit cyclotomic factors can be found by trial division in time polynomial in \(n\) if not already supplied: \(M\le2\varphi(M)^2\), since \(\varphi(p^a)^2/p^a=p^{a-2}(p-1)^2\ge1\) except at \(p^a=2\). This is factoring the known conductor in time polynomial in the **explicit dimension**, not a claim about factoring general moduli in their bit length. Gaussian padding may equivalently be done in the input coefficient space using covariance proportional to \(\mu^2(W^*W)^{-1}-I\), then pushed forward. The Gram factors above are scalar identities and explicit sine-diagonalizable tridiagonals, with positive minimum eigenvalues bounded below by an inverse polynomial in \(M\) (use \(2-2\cos(\pi/p)=4\sin^2(\pi/(2p))\ge4/p^2\)). Thus its spectral factors have polynomial bit cost to approximate at any prescribed precision, including zero padding at exact top modes by clipping numerical variance at zero. The exact claims above concern the continuous model; ordinary Gaussian-tail coupling suffices for the usual sufficiently precise finite representation because the target has full spherical covariance. No claim is made for a discrete Gaussian substituted directly for the continuous one.

## 5. Prior and comparisons

The powerful tensor basis, the field-lifting identity, and the dual/primal inverse-transpose relation all occur in [GHPS §2.1.5 and §3.1](https://web.eecs.umich.edu/~cpeikert/pubs/ring-switching.pdf) and the underlying [LPR Toolkit](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf). Neither the general field-lifting step nor the path Laplacian spectrum is new. The point is the one-sided path adaptation giving the smaller spherical-padding threshold and the sharp all-bases characterization in §3. The earlier [prime codifferent scalar frame note](ring-lwe-prime-codifferent-scalar-frame.md) instead optimizes an exactly isotropic integer map **without** external continuous padding, allowing more input scalar circles, and studies its finite-label obstruction. A square full-grid basis with *known* covariance padding is a different requirement; no frame lift or exceptional modulus assumption is needed here.
