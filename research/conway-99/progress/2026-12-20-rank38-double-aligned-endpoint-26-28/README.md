# A second nonsaturated triangle shell impossible in rank 38

Zhang, Yongxian.

Take the model at [30_21](../2026-12-20-rank38-double-aligned-endpoint-30-21/README.md), replacing its last matching R_i P_{pi_i} by

    pi = (3,4,1,6,0,9,2,11,7,10,5,8).

This is the distinct decorated endpoint 26_28. Its entire 39-point shell has no extension with global rank-38 square Gram G=3I−A+4J over F7. Neither a full-graph symmetry nor a complete enumeration of rank-38 graphs is assumed.

## 1. Ordinary relations, with no lattice assumption

The argument in the companion note applies verbatim. The old principal block has rank 34, determinant 5 on its regular part. Thus its projected radical inside a nonsquare 4-space is totally isotropic of dimension at most 1; the true dimension of the 39 old labels is at most 35. After subtracting the three universal root relations a nontrivial global relation must be supported on the 36 near sites. Its harmonic vector h belongs to the two-dimensional space H = ker(3I−W) with the three near-shore sums zero. A true relation has zero sum on every chosen far contact. The checker recomputes all ranks and all eight projective directions. Three rays (2,4,6) have negative integer round budget and two (0,7) violate integer contact prices (strict required total above sum of positive word prices). The existing D=CC^t pair targets are sufficient to verify these five assertions; no floating LP is used.

It remains to test h in directions 1,3,5. An independent k in H cannot also yield a global relation, as then every element of H would do so, contrary to any one of the five rejected directions. Its **actual** Gram label v is therefore nonzero. It is orthogonal to the entire old labeled set, including itself. This is an ordinary isotropic label, not a claimed integral eigenvector or native codeword.

## 2. Finite four-dimensional model

Split off a regular 34-dimensional old principal block indexed by I. Its complement V has nonsquare discriminant and dimension four. It is isometric to the form q(a,b,c,d)=2ab+c²+d² (the final plane is anisotropic); choose coordinates where v=(0,1,0,0). Such coordinates exist by a hyperbolic split pairing the specified nonzero v with a vector of pairing one, and finite-field classification of the remaining anisotropic plane.

For a six-site far word w represented by its incidence vector b_w on the 39 old vertices, set U_w=(4·1−b_w)|_I, and p_w=U_w G_II⁻¹. A putative far label has residual x_w in V satisfying

* q(x_w)=−p_w U_w^t (each full Gram diagonal is 0);
* its first coordinate = (x_w,v) = −sum_{i in w} k_i;
* (x_w,x_z) = 4−e_wz−p_w U_z^t, where e=1 for adjacency or 0 otherwise.

Observe that the filtered words already have sum h=0; replacing k by a nonzero multiple plus any multiple of h only changes the hyperbolic frame, not feasibility. We use k = the first listed ray. To reduce equivalent four-space assignments only, not graphs, use the 784 mark-fixing isometries indexed by U in O_2(F7) (16 choices) and t in F7²:
   
    (a,b,l) ↦ (a, b−t·U l−a(t·t)/2, U l+a t).

They preserve the form and v. The program enumerates **every one** of the 2401 possible X up to this action, then for each X all 2401 possible Z up to its stabilizer. There are 16,975 orbit representatives on ordered pairs; the procedure would be exhaustive even for a subgroup. The frame positive control checks marks, first coordinates and pairings under all maps. The finite search then retains all coordinates with the right first coordinate, norm and pairings to X and Z. No division by a possible isotropic norm occurs.

## 3. What the star search covers

The ten far neighbors of a chosen old near site s are required (the generator chooses one site with two transverse neighbors u,v not adjacent in the old graph). The old edges su and sv each require a distinct far triangle cap X and Z; s's mate already has its triangle with the root. Of the ten selected far neighbors, the caps cannot meet each other or any other member of this star. The other eight induce exactly four disjoint edges, since the full neighborhood of any vertex is seven disjoint edges. Their other sites on the s-shore occupy the eight remaining nonmate partners exactly once. For all old sites the ten words together must realize D[s,*], with the root rows included. Enumeration branches on the next unfilled partner, selects its word and its matching mate, and enforces nonedges to all previous unmatched components. The recorded first caps are all physical possibilities (no old symmetry quotient).

Single- and double-word test banks also use the basic physical common-neighbor bound, any shared already-saturated old pair, and the two positive semidefinite *real* matrices 27I−9A+J and 44I+11A−2J. The single-word Schur bounds use exact rational arithmetic. The two-word implementation rounds the rational numerator pieces down, the diagonal bounds up, and accommodates the seven possible rounding errors in the off-diagonal sum; it rejects only when even the enlarged interval cannot be PSD. The scaled terms and products are within exact integer bounds of JS Number. These checks only remove impossibilities; bank membership is not a proof of a completion.

| ray | center s (0-based, old ordering) | words through s | cap candidates | ordered physical cap pairs | full stars |
|---:|---:|---:|---:|---:|---:|
|1|4|1355|117 × 179|20,943|0|
|3|6|1465|129 × 182|23,478|0|
|5|4|1465|129 × 182|23,478|0|

No DFS node/time cutoff is used. Since all eight directions fail and at least one was mandatory, the entire specified terminal shell is excluded.

## Reproduction

Preparatory verification and short deterministic receipt check (Python standard library):

    python3 check.py certificate.json
    python3 receipt.py .

Full replay (Python 3.9+, NumPy; Node 18+). From this directory:

    set -o pipefail
    for ir in 1 3 5; do
      echo RAY "$ir"
      python3 generate.py certificate.json "$ir" | node --expose-gc star.js
    done > live.txt
    python3 receipt.py . live.txt

The latter compares all 375 per-first-cap rows (including all raw multiplicities and gate counters), not wall times. Gate 0: no legal cap pair/coordinate chart or illegal old quotas; gate 1: no full row/partner supply after cap assignment; gate 2: exact depth-four matched-pair search failed; gates 3 and 4: a complete star found / search cutoff (both zero throughout). Cap gates 1 and 2 may include different equivalent-coordinate representatives; the maximum attained class is recorded, so no family is double-counted.
Optional positive control for the four-dimensional search (engine regression, not a subgraph claimed to extend). The ten synthetic words, anchor pairings and mod-7 coordinates have been populated so the eight tails admit the known matching (2,5),(3,7),(4,8),(6,9). Real-form constraints are not included in this isolated test. Run `node --expose-gc star.js 0 1 1 < positive.json`; it returns `LOOSE49` and the gate vector `0/0/0/1/0`. This specifically exercises the two fixed-cap frame, common-neighbor filter, residual norm and pairing search and all four levels of the matched-pair recursion.
