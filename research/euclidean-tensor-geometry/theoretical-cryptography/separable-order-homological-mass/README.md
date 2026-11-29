# Congruence classes and finite masses for representations of separable orders

A finite free algebra over a complete DVR may have a separable fraction-field algebra but a nonsemisimple residue algebra. This dossier studies all unital homomorphisms between the finite congruence quotients of the source and a finite free associative target algebra. In particular the target can be a matrix algebra, or an algebra with a nonseparable generic fibre.

Let \(D\) be the denominator exponent of an integral multiple of a separability tensor. At all \(L>2D\), the count is an exact sum over integral similarity classes. For a class, its finite residue-centralizer factor is multiplied by \(q^{(L-1)t+s_2-s_1}\), where \(t\) is the rational orbit dimension and \(s_i\) are the integral Hochschild lengths. The uniform mass cutoff is sharp. At \(L>2D,\ L\ge3D\), every finite similarity class has an exact finite label: the centralizer orbit on \(HH^2\) within an integral type. Reduction multiplies this label by \(\pi\), so the stabilized total number of classes does not mean most of them lift.

The proof uses the classical Maranda–Higman finite rigidity and a separability contraction for the multiplication defect, then gives an exact integral chart and the full finite stabilizer comparison. It does not assert polynomial running time in variable rank, nor deal with inseparable generic algebras, arbitrary systems, or a deployed setting. See PROOF.md and UPSTREAM.md.

## Replay

Use Python 3.9 or later and the standard library:

    sha256sum -c SHA256SUMS
    python3 verify_modular_classes.py
    python3 verify_tensor_repair.py

The first replay uses direct congruence equations and representatives in small cyclic, symmetric-group, and nonmaximal Eichler models. The second computes literal normalized integral-cochain matrices and checks the approximate cobounding identity and improving iterates on three different multiplication tables. Exact stdout is in RESULTS.md.
