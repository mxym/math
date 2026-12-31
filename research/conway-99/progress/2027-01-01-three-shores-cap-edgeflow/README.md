# At least one blind triangle cap in a two-edge double-hit matching

**Author: Zhang, Yongxian.** In an SRG(99,14,1,2), take three distinct seven-shores with the same lift (3I−A)1_S and with one pair giving a signed unit norm-14 direction of eigenvalue +3, in the setting of the [three-shore matching theorem](../2027-01-01-three-seven-shores-matching/README.md). Suppose the seven exterior double hits D span two disjoint edges. The unique triangle caps of those edges are different, and **at least one of them sees none of the three shores**. Thus the only remaining possibilities are one blind cap and one singleton cap, or two distinct blind caps. This holds across all ranks and all field palettes; it is not an exclusion of the double matching.

## Two crossing tickets

The 21 shore sites have three centers, twelve near leaves and six far leaves. Each D sees two of the six noncentral sites per shore. Write the matching as x₁x₂ and y₁y₂. Neither edge can have a shore cap. Indeed, if a leaf were adjacent to both ends, the hit pair at that leaf for each end must be internally nonadjacent: otherwise that leaf-end edge would have both the partner leaf and the other matching end as triangle caps. The only internally nonadjacent labels in a shore are the disjoint pairs 14 and 23. No D is a cap, since the induced graph is a matching.

In each shore the four D ends give eight hits on six leaves, hence at least two repeated incidences counted as unordered pairs of D ends sharing a leaf. No repeat comes from either matching edge, so at least six of the eight available common-neighbor incidences of the four nonadjacent pairs (xᵢ,yⱼ) occur in the three shores. In particular
```
Σ_{v outside the 21 shores} |N(v)∩{x₁,x₂}| · |N(v)∩{y₁,y₂}| ≤ 2.
```
A common cap would use four such tickets. This proves distinctness, without computation or a short-field argument.

## Exact integer test for two singleton caps

Of the remaining 78 vertices, seven are D, eleven are blinds B (no shore neighbors), and sixty are singletons L (one neighbor per shore). The certificates use the same regenerated 28-site parent diagrams and necessary D-tag rules as the [two-saturated theorem](../2027-01-01-three-shores-two-saturated/README.md); no conclusion about saturation or short fields is used. Each matching endpoint has six shore neighbors, one matched neighbor, three blinds and four singletons. A near-near hit consists of two nonadjacent leaves in N(x); neither can be partnered by a blind or the matched neighbor. Six such leaves from three near-near shores cannot be partnered by four singletons, so an endpoint has at most two near-near hits. The 415800 relative inputs give 2600 canonical parents, 2591 of which are two-edge matchings.

A tag is the subset of D adjacent to an individual outside vertex. For a blind the tag size k equals its degree inside B; for a singleton its number of blind neighbors is 1+c+k, where c is the number of its three selected roots that are centers. At most one center can be selected since each pair of centers already has its common-neighbor allowance. These identities follow from the actual field Y=−1−(3I−A)1_S, which is +1 on D, −1 on B and the 18 leaves and 0 elsewhere, and AY=−4Y−4. The exact residual common-neighbor matrix on the 28 old sites fixes all ten outstanding D-pair tickets and the blind D-incidences sum to 18. As in the upstream proof, the resulting debit is Σ_B (k−1)(k−2)/2 + Σ_L k(k−1)/2 = 3. The enumeration allocates every possible large tag (repeating a tag of size at least three would put three common neighbors on two vertices), then every two-tag with its true multiplicity and all remaining one- and zero-tags. It retains all real tag tables.

The desired two singleton caps would require a singleton tag containing each matched edge. Of all 2591 parents, 811 tagged tables meet this necessary condition. The neighbor-matching and forced blind-edge checks from upstream reduce them to 11. For clarity, if a D site has h near-near hit pairs and degree d in D, let b be its 2+d blind neighbors and let c₀ be the count among those b already partnered in N(x) with the opposite matched D endpoint (0 when d=0). The six shore neighbors have 2h unpaired leaves needing singleton partners. There are 6−2d singleton neighbors total. After spending a singleton wherever necessary on the other unpaired blinds and on the matched D neighbor, at least h−2+2d−c₀ edges are required among those b blinds. Equivalently, count the (6−2h)/2 fixed shore-neighbor edges, the c₀ fixed blind-to-D edges, and note that no more than 6−2d edges of the seven-edge neighborhood matching can meet a singleton. For d=1 this requires h−c₀ blind edges; for d=0 it requires h−2. This also gives the forced-edge test when only two eligible blind sites remain. Blind vertices cannot be joined when they already share two D neighbors. The verifier fills all remaining edges of B until every blind has its required degree; partial codegree violations are discarded. This leaves 45137 fully specified, labelled 39-site possibilities, not claimed distinct or realizable.

Let K be such an induced 39-site adjacency matrix, H the as-yet unknown adjacency on the 60 outside sites, and V the 60-by-39 incidence matrix from those sites to K. Set dⱼ = |N_L(j)|. Block multiplication of A²=2J+12I−A gives the exact integer identities
```
M = VᵀV = 2J + 12I − K − K²,      dⱼ = Mⱼⱼ,
T = Vᵀ H V = 2·1 dᵀ − (I + K) M.
```
Every entry of T counts oriented edges in the as-yet unnamed graph, so it must be nonnegative. Only 2789 of the 45137 pass.

For either required singleton cap, enumerate its full binary projection v onto the 39 old vertices: one root per shore (at most one center), its prescribed D tag, and exactly 1+c+k blind neighbors. Positivity of M−vvᵀ and local common-neighbor bounds are used only as necessary entrywise tests. More precisely M−vvᵀ must be **entrywise nonnegative**, since it is the sum of the other binary row outer products. The projected cap-neighbor count is w = 2·1−v−Kv on the old sites. It is VᵀH e for the cap's coordinate vector e on the 60 vertices, hence each wᵢ is 0, 1 or 2. Removing that vertex from the unnamed graph removes exactly
```
v wᵀ + w vᵀ
```
from the oriented-edge budget: the graph has no loop at the vertex itself. Therefore T−vwᵀ−wvᵀ must be entrywise nonnegative. The checker implements this with the masks T=0,1 and w≥1,2. Indeed, for vᵢ=1 we have wᵢ≤1. If just one endpoint of an entry is in v the required payment is the other endpoint's w≤2; if both are in v the payment is wᵢ+wⱼ≤2. Diagonal entries are included. Not one of the 2789 graphs admits an individual projected row for **each** of the two caps, even before requiring the rows to coexist. This proves the assertion without LP, numerical spectra, or a time-limit decision.

## Reproduce

With Python 3, NumPy and a C++17 g++, run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -IB verify.py`. The driver builds in a fresh temporary directory, regenerates the labeled shore and tag domains, and asserts the exact 2591→811→11 and 45137→2789→0 counts. No input from a previous run or outside service is required.

