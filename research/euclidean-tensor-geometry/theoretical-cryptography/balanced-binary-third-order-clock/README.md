# A third-order threshold for balanced binary sparse sums

For a fixed exactly balanced binary word, observe its prefix of sums against independent sparse Bernoulli rows. The central coupon window has a third-order correction \(\tfrac14 m^2/n\) to the log-fibre size. Above this corrected boundary, all ambiguity in the window is exactly the permutation of surviving unseen colours. Below it by a fixed scaled gap, the fibre grows on the \(m^2/n\) logarithmic scale. No finer law is asserted at equality.

The one-row local estimate alone leaves an apparent \(m^2/(2n)\) correction. A stopped column-score martingale removes half of it. Independently, the log determinant of the conditional output covariance saves \(m^2/(4n)\) in a lattice-output converse. The two bounds match without a minimum-singular-value assumption.

- [Proof and theorem](PROOF.md)
- [Prior work and fixed dependencies](UPSTREAM.md)
- [Finite exact checks and raw outputs](RESULTS.md)

This concerns an abstract random observation fibre under an exact type and a stated sparsity regime. It is not an all-input injectivity theorem, an algorithm, or a claim for other alphabets.
