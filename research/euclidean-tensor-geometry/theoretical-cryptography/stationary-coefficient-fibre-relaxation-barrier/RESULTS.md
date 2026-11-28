# Exact replays

```text
36 distinct sparse stencils; 105 exact signed and half-integral certificates, includes unsatisfiable target PASS
85 complete-grid fibre counts; 2293 admissible physical placements in exact covers PASS
```

The first script expands both certificates by exact rational convolution and compares every coefficient with the target; it also checks stencil distinctness and the residue mask. The second enumerates all placement supports on the **full physical rectangle**, then counts exact covers independently of the Boolean-row code, comparing with brute-force Boolean assignments. The list includes an unsatisfiable eight-clause target with both relaxed certificates.
