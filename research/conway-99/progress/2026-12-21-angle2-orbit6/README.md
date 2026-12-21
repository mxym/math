# Saturated four-crossing orbit 6 does not extend

Zhang, Yongxian

**Statement.** Suppose that two centered cost-21 directions at the same physical edge have absolute inner product two in a hypothetical SRG(99,14,1,2). In the conventions of the [four-crossing orbit sieve](../2026-12-21-angle2-five-crossing-orbits/), their two far hexagons cannot have crossing edges (0,0),(0,2),(3,3),(3,5), nor any symmetry image. This is one more of the fourteen four-crossing orbits; replacing five previously excluded by six does not prove the graph nonexistent or preclude all same-edge angle-two pairs. After this and the five prior exclusions, orbit 3 was the only outstanding non-matching pattern (now [excluded](../2026-12-21-angle2-orbit3/README.md)); orbits 7 through 13 have four vertex-disjoint crossing edges. No finite-field rank, graph automorphism, or other marking absence is assumed.

### Exhaustive enumeration of the 39 old stations

The [four-crossing proof](../2026-12-21-dark-four-crossings/README.md) gives disjoint signed alternating 6-cycles A,B. Orient the two fields so that the four crossings preserve parity. The old set consists of both cycles, the root triangle p,q,t (where pq is the physical edge), and the two wings X,Y of twelve each adjacent to p or q. A wing vertex has exactly one parent in each cycle, with label (a,b) and quadrant 2(a mod 2)+(b mod 2). In each of X,Y the quadrant counts are 4,2,2,4; all its sites have one same-wing and one cross-wing mate in the opposite quadrant. There are no other old edges at a wing site. Every dark cycle site occurs twice in each wing (common-neighbor count with p and q). No label can appear twice in one wing, since both sites would share p or q and their two dark parents.

Thus each wing label table is a binary 6x6 array with row and column sums two. As in the preceding sieve, write C for the cyclic hexagon adjacency and E for the prescribed crossing matrix. If M sums the two wing tables, then M<=2J-E-CE-EC. The number of its entries in the even columns of row a, counting multiplicity, equals 2+Σ_b E_ab(-1)^b; the analogous even-row column value is 2+Σ_a E_ab(-1)^a. This follows by taking the zero-field neighbor sum at the old vertex on the opposite cycle; the four wing contacts contribute signed halves. Odd values follow by subtraction from four. In this orbit rows 0 and 3 each have all four of their wing contacts in the matching-parity three labels. The two crossed entries in such a row have capacity one each and the last has at most two. Hence both crossed entries in each of those rows occur once: all four dark crossing edges are wing-capped. This observation explains the word saturated; it is not substituted for enumeration.

The enumeration scans all choices of two bits in each row and checks these bounds and both four-cell totals. The two wings may be exchanged as labels. Exactly 968 unordered wing table pairs satisfy these necessary tests. Independent dihedral reindexings preserving the parity agreement, and exchange of A,B, stabilize E in a group of eight. They act on the 968 pairs with exactly 168 representatives. The retained labels are reindexings, not assumed symmetries of the unknown full graph.

Each pair of opposite quadrants independently specifies four perfect matchings: two within wings, and two across them. Their sizes are four and two respectively, giving 24^4 and 2^4 choices before even the old common-neighbor checks. Let B0 be the fixed old adjacency omitting only these eight matchings (counted with the two sign groups). For a proposed matching component L:
* For every wing vertex i with two newly assigned mates y,z, the dark-parent columns of y,z must fit the remaining common-neighbor budgets between i and every dark vertex. Also y,z already share i, so they can share at most one dark parent.
* For old wing sites i,w in the same quadrant but opposite wings, each common new mate uses one unit of their old pair budget. Check both possibilities.

These are necessary tests, not a claim of sufficient old graph validity. They are verified across every labelled permutation. Components L0,L1 act on disjoint sets of vertices, so L0L1=L1L0=0. On combining them into B=B0+L0+L1, the change in B+B² is the sum of L+B0L+LB0+L² for the two parts. No hypothesis of independent interaction with exterior stations is made. All remaining component pairs are tested.

### Exterior columns and first exact tests

For the 60 outside vertices, all binary old-neighbor columns z have zero on p,q. With r=z_t, they use 2-r sites in each wing since p,q each need two common neighbors. Both centered fields vanish there; the signed sum of its A-dark contacts and similarly of B-contacts must equal one half of the corresponding signed parent sum over its selected wing sites. The generator tries every such wing subset and every possible subset of dark contacts. Two old sites used by z must have a common-neighbor unit available. In addition z_i+(Bz)_i<=2 for every old i. These checks are applied first under B0, then with the exact local matching contributions. Skipping additional constraints only enlarges the candidate set.

Writing the outside old-neighbor rows as z_x, the SRG identity and degree imply
K=12I+2J-B-B²=Σ_x z_x z_xᵀ,  d=14·1−B·1=Σ_x z_x.
Hence 60K-ddᵀ is positive semidefinite. Where the verifier rejects a chart here, it uses an explicit integral vector a and checks aᵀ(60K-ddᵀ)a<0; an approximate eigenvector only chooses a. If any demanded old-pair entry of K has no candidate, the chart is impossible.

### Two projector tests without numerical feasibility assumptions

For the actual full adjacency A the positive semidefinite integer Gram matrices
G₋=27I−9A+J and G₊=44I+11A−2J
are positive multiples of the spectral projections onto the −4 and +3 eigenspaces, respectively. This follows from A1=14·1 and the nonconstant eigenvalues −4,+3. Each has form hI+jA+cJ with diagonal h+c. Denote its old restriction g; if x has old row z_x then its old Gram products are R_x=j z_x+c·1.

For each possible x, and for each Gram separately, select *arbitrary* integral coefficients T_x and a positive integer S shared among this chart's columns. If g_i,x denote corresponding Gram vectors, the putative residual vector Sx−Σ_i T_xi g_i has integer squared norm
V_x=S²(h+c)−2S T_x·R_x+T_x g T_xᵀ.
A row with V_x<0 is impossible. If x,y are distinct then, for l=0 (nonedge) or l=1 (edge), their residual product must be
H_xy(l)=S²(c+jl)−S(T_x·R_y+T_y·R_x)+T_x g T_yᵀ.
The adjacency value l is impossible whenever H_xy(l)²>V_x V_y, by Cauchy's inequality. In particular this proof never assumes an approximate inverse, eigenvalue cutoff, or computed numerical rank is exact. The implementation uses a numerical pseudoinverse exclusively to propose integer T; any other proposal preserves soundness. Multiplications in exact binary64 integer range have explicit 2^53 guards, and comparisons of squared integers use signed-64 guards. The old covariance cut has an independent 64-bit magnitude bound.

Each outside row has at least three distinct old neighbors (if r=1: t and one site in each wing; if r=0: four wings), so two distinct actual stations cannot have the same row: they would have three common neighbors. Hence the 60 actual vertices are distinct members of the enumerated set, a crucial point for the following upper-count tests.

### Propagation and exact terminal certificates

For different rows z_i,z_j, a nonedge is impossible if they already share three old neighbors; an edge is impossible if they share two. An old k has exactly ℓ_i(k)=2−z_i(k)−(Bz_i)(k) common-neighbor units with i to be supplied by its exterior neighbors. If ℓ_i(k)=0 and z_j(k)=1, they cannot be adjacent; likewise interchange i,j.

Starting from the still-possible outside rows, retain a row i only if at least 59 *other* rows can coexist with it, including ≥14−|z_i| possible neighbors and ≥59−(14−|z_i|) possible nonneighbors. Its possible neighbors' old station incidences must cover each ℓ_i(k). All rows coexisting with it must cover each component of K−z_i z_iᵀ. All these are just necessary conditions, so deleting a failing row preserves every true completion. The verifier tries the scarcest old-pair demands first, requiring at least K_ab surviving rows of that type, and may stop its local propagation early to save time. If a chart survives this lazy pass, a second pass builds all currently admissible pair relations and iterates the same necessary counts to a fixed point, including all old-pair demands. This cannot admit fewer genuine completions, since no deletion ever removes an actual station. If a chart still remains, the banked integer row y gives a Farkas certificate on every retained column (vech(zzᵀ),1): y·col<=0 but y·(vech K,60)>0. Coordinates and reconstruction keys are supplied.

### Exact outcome

All 168 representatives reached a terminal contradiction. Across their labelled matching choices (not multiplied by the size of the table orbits), 180,688 passed the elementary local screens. Exactly 83,415 passed the integer old covariance test. In 37,399 of these an old-pair demand already failed after the one-point tests, leaving 46,016 for pair propagation. All but 19 closed there; the verifier checks the 19 remaining integer separating vectors, with no unresolved chart. The tables, counts and certificates are included.

### Replay

Use Python with NumPy and SciPy, single-thread BLAS. The expensive part regenerates physical choices, not reading a claimed count:

```sh
OPENBLAS_NUM_THREADS=1 python verify.py 0 168 duals.json
```

Start/end indices select a half-open range to permit sharding. After redirecting the output to a log, run `python compare.py run.log` (or pass all the shard log paths). It checks exhaustive per-table physical layout totals against counts.json and requires zero unresolved charts. Different BLAS proposals can alter intermediate skip counts, so the proof is always the exact acceptance tests (and not a floating comparison). The archived benchmark uses the supplied proposals recipe; a new Farkas row may be proposed if a generation run does not use the bank. No other far-orbit geometries are claimed excluded by this computation.

Replay archive SHA-256: `54237fe4ba9213f020dde0e5ff86e17b727eefccd897c1878cc195a2189f6051`. Its full replay was run in two shards, and comparison accepted all 168 terminals.
