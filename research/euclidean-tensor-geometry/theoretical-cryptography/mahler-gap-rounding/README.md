# Mahler gap rounding

For a fixed rational polynomial with no unit-circle roots, retain any number of disjoint full power-basis blocks. The exact growth order of the worst coefficient rounding error is \(\exp(G\max_j\log\mathcal M(p_j)/\deg p_j)\), where \(G\) is the largest consecutive start gap and \(p_j\) run over primitive irreducible factors. The comparison constants are uniform in the number and layout of blocks. The theorem includes nonmonic and repeated factors, with no growing polynomial loss.

The mechanism is an exact product of adjacent gap ideals, a hyperbolic inverse bound independent of the number of blocks, and an integral nilpotent shear that leaves each ideal lattice invariant while absorbing the polynomial twisting at its dominant embedding. The leading-coefficient contribution to Mahler measure comes from the finite-place gap ideal. Squarefree two-block windows also admit unit-circle conjugates; a neutral double root has genuinely different, linear behavior. A whole-block Bernoulli corollary follows.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.md](RESULTS.md). This is a fixed-polynomial covering-radius theorem, not a bound for arbitrary sparse coefficient masks or an algorithm for arbitrary-variable exact closest lattice points.
