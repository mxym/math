# A 22-orbit incidence reduction for the exceptional norm-28 configuration

Zhang, Yongxian

Use the [binary-nine reduction](../2026-12-21-neutral-shore-norm28-binary-nine-reduction.md) of a possible double output of the signed-shore transform. The six high sites H induce C6 or two triangles. For each of the three six-sets Xᵢ, represent a point by its two H-neighbors, keeping distinct occurrences when two points give the same pair. This gives a loopless 2-regular multigraph Fᵢ on H. The three factors together give the required H-pair multiplicity: one at distances one and two and two at distance three of C6, or two on cross-triangle pairs and zero within the two triangles.

The eight Yᵢ sites each see a triple of the six Xᵢ points. These triples are distinct, since two instances of the same triple would have three common neighbors. For two Xᵢ points represented by occurrences e,f of Fᵢ, precisely 2−|e∩f| of the eight triples must contain both. Their old common neighbors outside Yᵢ can only be in H: the ordinary outside sites see one Xᵢ point each, and no other old half contributes a common neighbor. This proves the pair quota even when e and f are parallel occurrences. A factor consisting of two triangles cannot satisfy it: its nine cross-triangle pairs of occurrences require eighteen witnesses, but any triple contributes at most two and there are only eight triples. On fixed labeled templates, directly enumerating eight distinct triples out of twenty gives 2 solutions for a six-cycle factor, 2 for a four-cycle with a double edge, and 1 for three double edges.

The exact enumeration of the combined factors starts with all degree-two multigraphs whose edge multiplicities respect the H-pair capacity. Discard two-triangle factors. For each pair of factors the edgewise complement in the H-pair capacity is the only possible third; sort the three factors and count each labeled triple once. Finally quotient by the **actual** H-graph automorphisms. One must not instead use the larger symmetry group preserving only the pair capacity of a six-cycle, which forgets its graph edges.

| Induced H graph | Candidate individual factors | Unordered factor triples on labeled H | Orbits under physical H symmetries |
| --- | ---: | ---: | ---: |
| Six-cycle | 70 | 93 | 17 |
| Two triangles | 21 | 25 | 5 |

Run `node verify.js` for the stand-alone exact enumeration, which checks both the local triple quotas and the combined counts. These are 22 incidence orbits, not complete graphs; the cross-Y matchings and extensions to the remaining vertices are not certified possible or impossible by this filter.
