# Exact replay

Both standard Python 3 scripts returned exit code zero:

```text
signed branching cases: 500 ; U marks: 580 ; nonzero monomial sums: 319
LCA omitted parents: 439 ; finite grade actions: 2
same-mark quotient/residue panels: 750 ; reachable residue patterns: 18
scalar lattice closures: 33856 ; strict inclusion chains: 1964
finite trace-monoid tests: 195 ; exact quadratic Minkowski tests: 104188
rational-coordinate integer trees: 360 ; distinct same-top derivative actions: 2
```

The first compares a signed branching evaluation directly with an explicit count by marked nodes, including path phases and omitting the unique LCA as a mark. It also tests same-arity rank selection and finite residue correction. The other checks finite ambient trace boxes, input-lattice saturation and true side-gradients after a rational conjugation. They test exact examples, not the universal theorem.
