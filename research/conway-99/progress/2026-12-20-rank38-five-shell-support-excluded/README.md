# A rank-38 99-graph cannot have selected unit support contained in five named types

Zhang, Yongxian · 2026-12-20

Let the Seidel rank over F7 be 38. Among the twelve selected unit types used
in the native marked-lattice chart, at least one must lie outside
**{(0,18),(0,24),(1,27),(2,26),(2,28)}**. This rules out one entire
downward-closed family of supports. It does not exclude all of rank 38,
does not require a Fano field, and does not settle existence of a 99-graph.

**Later strengthening.** The [shared-seed near-field theorem](../2026-12-20-near18-shared-seed-dot9-exclusion/README.md) excludes the final two diagrams without a rank or support assumption. The five-type proof below did not require that strengthening.

## Two opposing incidence bounds

Use the previous [dot-nine population argument](https://github.com/mxym/math/commit/4f1696302844ef244914bd0cd91e85664616346c)
with signed, oriented field counts. All hypotheses used to bound the number
of exceptional non-near fields and dot-seven reconstructions still hold:
N16=N20=0, U230=0, N26=0 (its nonunit correction is 8U121, also zero).
No step uses U226=U228=0. Write n=N18, D=110880−9n and let I9 count
**ordered** near-field pairs (f,g) of dot nine at a common positive root
and common set of its four negative neighbors. A near norm-18 field means
that every two points on either of its 9-point sides share one or two
neighbors on the opposite side. Counting doubled seeds and then subtracting
at most 77 incidences per oriented norm-22 difference gives
I9 ≥ 99n−1108800−77N22.

Here is the revised short-shell identity on the five-type face. U228 denotes
the folded unit coordinate, W variables are raw except for the twelve unit
coordinates after standard subtractions, W000=1, and N018=344W018,
N022=344W022. The nine general short-shell rows imply

    9W018−7W022−13125/43
    = (49/2)W014 + (35/4)U228 + (7/2)W335
      + (7/4)(W123−99−7W014) + (3/86)(12320−344W018).

The bracketed mark slack and two-fields-per-seed bound are the native
mark and incidence inequalities; every term on the right is nonnegative.
Thus 9n−7N22 ≥105000, and **I9≥46200**. The check in shortface5.py uses
only the recorded nine integer equations, solving them over fractions;
shortface-input.json is the same canonical 24-coordinate table as the
linked preceding note. The U226 coordinate is deliberately unrestricted.

Conversely, in all 4,400 raw gluing leaves of two *near* markings at a
dot-nine seed, we prove that **except for two physical isomorphism types**
none can occur in an SRG(99,14,1,2). Both exceptions pair type 2, root
orbit 8, with type 4, root orbit 13. The 9 positive roots of these two
designs split 2+1+2+2+2 and 1+4+4, respectively; the exceptional orbits
have sizes 2 and 4. Every occurrence has one endpoint of each type.
With n₂,n₄ their numbers of oriented fields, its number of unordered
rooted pairs is therefore at most min(2n₂,4n₄), since any seed has at
most two fields. Consequently

    I9 ≤ 2 min(2n₂,4n₄) ≤ (8/3)(n₂+n₄) ≤ (8/3)·12320 < 32854.

This contradicts 46200. **The two remaining physical types are allowed
through this proof**; it does not assert they extend to a graph, or that
there are no near pairs in a graph with unrestricted shell counts.

## Coverage of the finite geometry

A near field is a 4-regular bipartite design B on 9+9 points; the
same-shore concurrence matrix BBᵀ=3I+J+C with C 4-regular on 9.
Generate all C normalized by the first neighborhood, then all 4-subsets
realizing its pair counts, quotienting by its exact automorphisms.
This gives nine oriented designs. Each positive root gives four ordered
negative parents and 5 freely permutable remaining columns. The first
marking has 22 positive-root orbits; the second runs through every parent
order. See generation/catalog.py, shoulders.py and weights.py.

The [unconditional common-panel theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/panel-heights.md)
gives, at dot nine, the common root, four common negative parents, two
common positive pair-centers, one further common positive singleton,
and one further common negative outside the parent set. The singleton
must have the same parent in each marking. Enumerate all such choices,
including every possible extra negative. The difference has norm18 and
independent shores, so possible private-private edges are precisely between
equal signs in the two originating markings. Exhaust all such row subsets
with the exact remaining balance; impose upper common-neighbor quotas and
the unconditional height-three theorem. No hypotheses on missing shells
are imposed in this enumeration. There are 4,400 leaves before any
spectral rejection. Canonical individualization/refinement uses adjacency
and the ordered sign classes of two chosen markings; simultaneous sign
reversal, swapping them, and the other choices of two generators of the
A2 marking system {±f,±g,±(f−g)} identify 1,534 classes. These symmetries
preserve all three marked eigenvectors; they do not presume the third near.

21 classes have a supplied integer vector v with vᵀ(27I−9A+J)v<0.
Of the remaining 1,513, fast exact checks reject **1,511**, using
only constraints universal to the putative SRG. The two exceptions
have bare IDs 732 and 775 and old census IDs 219635, 219678.
All their raw occurrences have first-root orbit 8 or 13; exact old chart
indices (geometry,root chart,opposite geometry,ordered chart) are
(2,4,4,9),(4,2,2,28),(4,2,2,93) for 732;
(2,4,4,10),(4,2,2,56),(4,2,2,82) for 775.

For known adjacency A on m marked points, an exterior contact word w must
satisfy balance on all three fields; support heights obey the known
[height-three theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/height-three.md).
No word may contain an old pair whose λ/μ quota is exhausted or exceed
the new-to-old common-neighbor cap. The remaining
99−m words must have Σwwᵀ=12I+2J−A−A². Integer duals evaluate
nonnegatively on every candidate word and unused upper-bound slack but
strictly negatively on the required totals. A distinct pair of exterior
vertices cannot share three old neighbors; this gives capacity one for
specified triples or compatible cliques of mutually exclusive words.
A proof branch chooses an old pair with positive quota and tries all
legal words covering it, adding the chosen vertex. Select branches also
use a sharper universal height-three compatibility rule or the exact
one-row Schur test for the two PSD projections H=27I−9A+J and
44I+11A−2J (dH+I must be strictly positive definite for d=10000,
checked by fraction-free Bareiss and integer dot products). Numeric
proposals and searches are not required by any terminal checker.

## Reproduce

Extract [replay.tar.gz](replay.tar.gz) (SHA-256 `9f2ba515d3140d19a008341be4d98cf7accf889f5e26a49c1f679f24416987cd`) in a writable directory.

    python3 shortface5.py
    python3 check_all.py
    # Regenerate all canonical classes and matched old input IDs:
    bash generation/remake.sh
    (cd generation && python3 weights.py)
    python3 check_all.py

Standard Python suffices for the two proof checks. Regenerating classes
additionally uses a C++20 compiler. There are 12 deterministic-position
certificate parts (at most 128 entries each). The per-certificate manifest
binds each input to its exact certificate hash. The generated graph/owner
tables are included to avoid repeating the combinatorial generation on
every proof check. The 22 real roots (0 through 21) generate all leaves;
run 22 in the driver is a lookup of the 1,513 transport inputs, not an
additional generating root. No target graph is given or presumed.
