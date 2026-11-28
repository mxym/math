# Exact finite replays

```text
16 nonsplit étale diagrams; maximum exact nonunit valuation 9 ; Hensel maps, trace counts, integer histogram and label indicators PASS
49 split-geometry small checks, 242 exact subalgebra ranks, 67 output count groups, 592 infeasible local labels pruned; each long-case fibre = 2^213
```

The first checker uses perturbed monic lifts and exact Hensel arrows
to two scalar factors and a genuine quadratic factor for each of
four small primes. It reconstructs the count function by a perfect
trace-adjoint solve and checks the integer characteristic histogram
and indicator idempotents, including multiple labels with equal
residue of their integer counts. The largest nonunit division
actually tested has valuation nine.

The second checker computes small chain examples in a splitting
field for an independent comparison to full enumeration. It verifies
the join subalgebra dimensions over the base field and visibly tests
the necessity of discarding nonextendible states before the output
support bound. A long nonsplit-coordinate fixture is replayed without
enumeration; each of four output counts is the same exact integer
2^213. They are all zero in the original characteristic-two field.
