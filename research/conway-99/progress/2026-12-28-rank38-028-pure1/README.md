# A pure-red 016 pair cannot have a one-edge 028 difference

Zhang, Yongxian

Take distinct ordinary 016s f,g meeting in exactly two entries, both positive for both, after sign choices. Their unit 028 difference has 14 sites in each shore, with equally many physical edges e on each. Then e is **not 1**. This is a physical obstruction using SRG(99,14,1,2) and the ordinary 016 incidence; it needs no separate absence of 228 or 230 and does not exclude every pure-red pair. In conjunction with a separate e=0 obstruction and the 028 height bound e<=4, the remaining pure-red possibilities are e=2,3,4. The [internal-edge debit](../2026-12-28-028-stock-debit/) can therefore spend at least four oriented positive-single edge receipts per pure-red pair.

**Labelled bases.** The 016 design has independent 8+8 shores with 4-regular incidence, rows encoded by the masks (53,77,83,106,154,166,169,212). A positive pair shares one or two negative neighbors. Write p,q for the common positive sites of the two fields. They must be a deficient pair in both, since they have at most two physical common neighbors and the two negative shores are disjoint. The eight deficient positive pairs form one orbit under the shore-preserving incidence group; the transposed design is isomorphic too. The verifier checks these facts by all 8! permutations. We may therefore use positive coordinates 0,3 in each source, with either correspondence between p,q. Their many other identifications are not suppressed: the definition of the pair is that none exist. Thus the two cores name exactly 30 distinct stations.

Let Fp,Gp be the private positive sets (6 each), Fm,Gm the negative sets (8 each). On any station outside either 016, the numbers of adjacent positive and negative sites are equal (height 0,1,2). Applying this to the private positives from both cores shows
```
edges(Fp,Gp) = edges(Fp,Gm) = edges(Fm,Gp) = e.
```
The equality to e follows also directly since the positive shore of f−g is Fp union Gm, and each component is edge-free. For e=1 take the unique Fp×Gp edge i,j; the two other lone edges must emanate from that same i,j, so have form i,k in Fp×Gm and l,j in Fm×Gp. The remaining 8×8 block Fm×Gm has row sums
```
number of neighbors of its Fm row in {p,q} + (row == l)
```
and the analogous column sums with k. These sums cannot exceed 2. All other entries in the 30-board were specified by the two cores. This gives the 3,528 possible seeds, not a sample.

**Physical pruning.** A partially assigned board never exceeds 2-common neighbors on a not-yet-adjacent pair, nor 1 on an edge; adding edges cannot decrease common neighbors or relax the cap. The accompanying generator enumerates every 8×8 row with the specified residual sums, and always checks the completed board independently at the end. It also uses the single-source [eight-high physical identities](../2026-12-24-016-eight-high-one-edge-physical.md). Outside each core let H,L,Z denote vertices of height 2,1,0. At a point in H, the corresponding H,Z degrees have form (t,4+t) with 0<=t<=1; in L they have form (t,1+t); in Z they have form (2+t,t), 0<=t<=3. If h=e(H) is 0 or 1, then the sums of t in H,Z are 2h and 10+2h, and the sum of binom(t,2) over H,L,Z is 9−5h. Thus observed degrees in the partial board give lower bounds on each t and its binomial moment. No additional unspecified edge is declared absent in these bounds. Enumeration counts (before pricing):
```
seeds 3528; primitive survivors 148; filled after prefix pruning 438204;
codegree-feasible 109186; feasible after all shadow bounds 109186.
```
The 109,186 are labelled possibilities, not asserted nonisomorphic.

**External columns and exact certificate.** A putative completion adds 69 stations with binary adjacency columns z against the 30-board B. Every z on an individual core is either empty, one vertex of each shore, or a deficient pair on each shore (a saturated pair already has 2 common neighbors). Hence 1+64+8·8=129 masks. The two restrictions must agree at common 0,3; neither can contain both since these sites already have their two caps. For a family of 30-boards let C be the edgewise intersection. For an external column every i must have popcount(C_i & z)<=2-z_i. Also, a pair (including a repeated coordinate) with zero remaining Gram moment in each board of the family cannot be in z. The verifier enumerates the entire relaxed column set under these NECESSARY restrictions.
```
G(B)_ii = 14-deg_B(i),   G(B)_ij = 2-B_ij - |N_B(i) intersect N_B(j)| (i != j).
```
Indeed the SRG requires Σ zz^T=G(B). We divide the boards into 124 buckets by the three cross-edges outside the last 8×8 block. Some buckets split further by presence/absence of individual Fm×Gm edges. For each resulting family the accompanying integral vector (c,w) satisfies
```
c + Σ_{i>=j} w_ij z_i z_j > 0      for every admitted external column;
69c + Σ_{i>=j} w_ij G(B)_ij < 0    for every board in the family.
```
Summing the first inequality over all external stations contradicts the second. All 109,186 supplied board incidences must match exactly one leaf, with no empty leaves; 360 strictly separating integer prices suffice. No floating-point operation or LP solver is used to reproduce the certificate.

**Replay.** Run `python3 -IB verify.py` (Python standard library, a C++17 compiler). The program compiles the small board enumerator in a temporary directory; it does not require intermediate board files. The certificate prices in `prices.b64` are compressed JSON encoded as base64. Original research used numerical optimization **only** to find candidate prices.

