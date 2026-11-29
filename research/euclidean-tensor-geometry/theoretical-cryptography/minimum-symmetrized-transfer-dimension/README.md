# Minimum dimension of a symmetrized transfer

The input is an exact rational matrix function with distinct real
simple poles and symmetric residues that sum to the identity.
Observe the symmetrized resolvent of an unknown real matrix,
compressed to a known isometric observation space.

The smallest state dimension is a balanced skew-residue rank
minimum. Hidden eigenvalues and Jordan blocks cannot improve it.
For two observed coordinates the exact threshold is a signed
area balance, with at most one extra state beyond the sum of the
individual rank minima. With arbitrary observation width the
rank-one threshold is NP-complete on polynomially bounded data,
and counting the minimal orientations modulo observer-fixed
similarity and transpose is parsimoniously #P-complete. The
same decision obstruction survives with strictly positive
uniform-stationary Markov chains and contractive lag data.

This note concerns exact symmetric lag observations with real
simple observed poles, not ordinary ordered transfer realization,
complex observed poles, or reconstruction of a hidden trajectory.
Run the two Python scripts with SymPy for finite arithmetic checks.
