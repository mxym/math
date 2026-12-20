# Conway 99: a fixed one-wing chart has at most one completion

Research progress, 2026-12-20. Zhang, Yongxian.

**Claim.** Fix the labeled 60-vertex exterior graph of a triangle and its incidence labels in the first wing (equivalently, the labeled one-wing chart, including the first wing's mate matching). There is at most one true SRG(99,14,1,2) completion of this chart, up to globally interchanging the two missing wings. No additional rows of the missing wings have to be given. This is a uniqueness result for a fixed chart, not an existence statement or an enumeration of possible charts.

## Proof

Use the notation and identities in the [one-wing framework](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/one-wing.md) and the [six-row note](2026-12-20-six-wing-rows-and-rank36.md). In any true completion the signed matrix is T=B₁−B₂; D=B₁+B₂ and K=TᵗT are fixed by the chart. Thus the row supports Sᵢ={y:Dᵢᵧ=1} and the column supports are known. Each column of T is centered and has at most four nonzero entries. Each |Sᵢ| is 18 or 20. For two distinct row labels i,j, there are at most two columns where their entries are both nonzero and have the same sign, and at most four where they are both nonzero and have opposite signs. These are common-neighbor bounds, detailed in the preceding notes.

For each row i, make a graph on Sᵢ. Join distinct y,z if the absolute value of Kᵧ𝓏 equals the size of the intersection of their column supports. On such an edge the inner product is saturated: every shared nonzero product has the same sign. In particular the edge directly gives the product TᵢᵧTᵢ𝓏=sgn(Kᵧ𝓏).

Fix y∈Sᵢ. Among its other nonzero row labels there are at most one agreeing with Tᵢᵧ and at most two disagreeing, by the column sum and support bound. If z∈Sᵢ is not joined to y, some other label j common to the two columns must have a different sign relation to row i at z than at y; otherwise all products would agree. A j agreeing at y can cause at most four such exceptions, by the opposite-sign bound. Each j disagreeing at y can cause at most two by the same-sign bound. Thus y has at most eight non-neighbors other than itself in Sᵢ. The minimum degree is at least |Sᵢ|−9≥|Sᵢ|/2, so the graph is connected.

The fixed edge signs of this connected graph recover the full row up to negation by propagation from one vertex. Doing this for every row recovers their unoriented lines. Both true completions are centered, and T has rank 11 with its only row dependency proportional to the all-ones vector. Hence independently changing row signs can preserve centering only if every sign is changed together. So T is unique up to one global negation. Then B₁, B₂=(D±T)/2, and the two mate matchings and last inter-wing matching, are determined by the same common-neighbor matrix identities. Global negation is precisely the allowed exchange.

## Scope and use

For a proposed chart, build the saturation graphs from the known support and K. If any required graph is disconnected or any edge signs inconsistent, the chart is not genuine. Otherwise propagate signs and solve for the common centering relation. The result is at most one candidate modulo the exchange: still check the exact Gram, binary incidence matrices, reconstructed permutations and all SRG equations. This procedure does not search over charts or imply a graph exists. The earlier four-seed bound remains a valid weaker bound, now superseded for true completions of a fixed chart.
