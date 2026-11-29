# Coupled Mahler monomial observability

For normalized rational labels in a fixed number of variables and an arbitrary signed binary integer exponent matrix, compute exactly which multiplicative coordinates are rational monomials. On a nonpure radix every algebraic monomial is already rational. Push-forward divisors give a Sylvester inverse, then a finite invariant-kernel test enforces the original equations. The solver does not factor polynomials. A nonunit spectral condition, used only for the complete-ideal theorem, forces the observation locus to be a torus coset. The proof uses prime-to-characteristic lattice indices and allows some contracting eigenvalues and inseparable maps. A pure characteristic radix instead gives the exact finite Kummer quotient.

The bit bounds use fixed variable count and dense written labels. Outputs use compact powers; in the singular case they may also use compact substitutions. This is about abstract formal functions, not evaluations or non-monomial higher-order systems.

Read [PROOF](PROOF.md), [UPSTREAM](UPSTREAM.md), and [RESULTS](RESULTS.txt). The two independent finite controls need only Python 3:

```sh
python3 check_sylvester_observability.py
python3 check_coupled_kummer.py
```
