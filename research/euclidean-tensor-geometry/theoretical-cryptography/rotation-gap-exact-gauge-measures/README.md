# Rotation-gap exact Hausdorff and packing measures

Blow up the forward orbit of an irrational rotation by positive summable jumps \(w_j\), and let \(K\) be the closed range of the resulting distribution function. Let \(\nu\) be the image of angular Lebesgue measure. Assume that the gauge \(h\) satisfies
\(j h(w_j)\to\eta\) and \(j h(\sum_{k\geq j}w_k)\to\eta\), with \(0<\eta<\infty\).

- The exact Hausdorff measure is \(\mathcal H^h|_K=(\eta/D_\circ(\rho))\nu\) for every irrational slope. Here \(D_\circ=\limsup_n nL_n\) and \(L_n\) is the full largest circular gap among the first \(n\) cuts, including zero. When partial quotients are unbounded, \(D_\circ=\infty\) and the Hausdorff measure vanishes.
- The exact centered packing measure for bounded partial quotients is \(\mathcal P^h|_K=\eta\mathcal L(\rho)\nu\), with \(\mathcal L(\rho)=\limsup_j(j\|j\rho\|)^{-1}\) the classical Lagrange number. For unbounded partial quotients, any subset of positive \(\nu\)-outer mass has infinite packing measure. No claim is made for every \(\nu\)-null subset.
- The two angular constants determine the respective upper and lower centered densities. The packings are transferred in both directions between real intervals and disjoint depth cylinders, even for general dense cut sequences.

For contraction \(a\) and the inverse logarithmic gauge, \(\eta=1/\log(1/a)\). The sharp maximum of the Hausdorff factor occurs precisely at slopes whose continued fractions are eventually all ones. The arithmetic dispersion and Lagrange spectra themselves are classical. See PROOF.md, UPSTREAM.md, and the three exact finite checks in RESULTS.md.
