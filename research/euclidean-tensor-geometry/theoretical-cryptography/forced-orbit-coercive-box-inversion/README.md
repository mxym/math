# Forced orbit roots and integer coefficient boxes

An exact symmetry can turn one polynomial evaluation into several.
Their orbit polynomial divides every difference of compatible
representations. Its least coefficient height among nonzero
integer multiples gives an arithmetic threshold for uniqueness.

An explicit real division bound gives a separate algorithmic
condition. Solve the observation equalities once over the integers,
find a rational point in the coefficient box, and recenter the
integer convolution around it. When the box width is controlled by
the division bound, every multiplier coordinate has a short list.
A degree-width dynamic program then decides and counts the integer
observation fibre in polynomial bit time in the stated regime.
Nonlocal symmetry verification is guaranteed for the unique fibre,
not for an arbitrary witness among several.

[Proof](PROOF.md) includes two exact height formulas and a genuine
three-point rational symmetry. [Upstream](UPSTREAM.md) distinguishes
the classical bounded-division and automata results from the
inhomogeneous box argument. The two scripts in [Results](RESULTS.txt)
check fixed arithmetic instances; they are not a general solver.
