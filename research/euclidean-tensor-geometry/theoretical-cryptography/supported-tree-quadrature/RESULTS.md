# Exact finite replays

```text
q,p 2 2 runs 2048 states 13 verified cells 163 pivots 265 peak legal packet 6 exact coupling and relative bound PASS
q,p 4 4 runs 2048 states 13 verified cells 149 pivots 212 peak legal packet 15 exact coupling and relative bound PASS
bits 10 true outputs 1024 peak cells 4 final cells 4 final witnesses 20 pivots 112 moments, honest witnesses, certified W4 bound PASS
bits 40 true outputs 1099511627776 peak cells 4 final cells 4 final witnesses 20 pivots 712 moments, honest witnesses, certified W4 bound PASS
```

The stateful bilinear example enumerates every original run and raw
outside map. It compares each cell's exact mass, true conditional mean
and quotient moments with the witness packet; it checks every witness
belongs to that specific cell. The three-coordinate intermediate
spaces have an invisible component. At the root it compares the
computed product-packet cost against true-by-packet cost, and checks
the exact second-order trace identity in the q=2 run. Outside powers
are also evaluated by an independently checked scalar polynomial
on the reachable affine slice in this fixture. The verifier
uses finite enumeration for this fixture, not for the general theorem.

The scalar example instead uses the independent signed-step moments
and the one-dimensional Lagrange null vector for exact positive
compression. The 10-step check compares every prefix cell to its
enumerated support. The 40-step case never enumerates raw runs;
its 20 final words are checked from their exact digits, and the
fourth-order cost is checked by both binomial moments and sums of
pair costs. The two narrow macro-clusters make this a small-cell
large-cardinality fixture, not a generic runtime benchmark.
