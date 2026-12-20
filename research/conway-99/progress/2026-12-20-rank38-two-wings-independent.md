# The 24 marked columns on any two triangle wings are independent modulo seven

Zhang, Yongxian.

**Theorem.** In a hypothetical strongly regular graph with parameters (99,14,1,2), let T be any triangle and P,Q be any two of its three twelve-vertex wings. The 24 corresponding columns of the **full** matrix G=3I−A+4J over F7 are linearly independent. This does not assert that their 24-by-24 principal Gram matrix is nonsingular; exterior rows matter. This is a restriction on every such graph, not an assumption on symmetry, rank or existence. It does not eliminate rank 38.

Input is the [two-wing reduction](2026-12-20-rank38-two-wing-code.md) and its [elimination of the weight-24 case](2026-12-20-rank38-two-wing-support20.md). These leave just one possible nonzero relation, of weight 20. We eliminate that case with three finite integer calculations described below. All indexing is fixed; the eight physical results, for example, are not asserted to be eight nonisomorphic configurations.

### 1. Nine value-count tables, not nine graphs

Normalize the three eight-cycle P seeds to (0,1),(1,3),(2,4) using the earlier reduction. The twelve P coefficients a, in order, are (0,1,0,6,1,3,6,4,2,4,5,3); the Q coefficients b are (6,3,1,4,0,1,0,6,2,3,5,4). On each consecutive block of four indices the physical P-mates are (01)(23) and the Q-mates are (03)(12), with the block offset added. Identify the P-to-Q and P-to-R transverse matchings with the identity. The third transverse matching joins R_i to Q_{π(i)}. Its two-wing equation is b_{π(i)}=−a_i.

Use the count z_{pq} of far vertices of a given unordered P-value pair p and Q-value pair q; p and q contain multiplicities and their combined value sum vanishes in F7. Use all P-type and Q-type multiplicities as well as the mixed counts already proved independent of π in the preceding reduction. This gives 101 rows in 98 nonnegative integer unknowns. Each column j of the integer matrix A0 has elementary upper bound U_j=min floor(y_l/A0_lj) over its positive entries. Sort columns by nonincreasing U_j, breaking ties by the original index. Exact rational RREF has 78 pivot columns and 20 free ones, each with U_j=1. All 2^20 possibilities are covered: partial assignments are pruned only by interval bounds and an integer divisibility test on the remaining coefficients. Nine tables survive. Independently, directly checking every one of the 2^20 complete substitutions, without branching, gave the same nine masks: 4225, 18953, 37508, 68096, 74276, 283648, 524800, 526976, 545344. Order them as listed, 0-based.

### 2. Eight fully placed P/Q contact banks

Each far point chooses an unordered nonmate pair E on P and an unordered nonmate pair F on Q. Each of the sixty nonmate pairs on either shore occurs **exactly once**: the pair already shares its root and has no other common old neighbour. Enumerate π by matching, colour by colour in increasing a-value, the increasing P list to all permutations of the increasing b=−a list; use lexicographic product order. There are 32. For fixed π, the count of far vertices containing both P_i and Q_j is
`2−[i=j]−[M_P(i)=j]−[M_Q(j)=i]−[π(i)=j]`,
by the adjacency correction and the three possible old common neighbours. Every physically allowed placement is thus a zero-one selection of cells (E,F). Impose these 144 counts, the sixty unit sums on each shore and the appropriate value-table counts. The checker branches on a required count row using all subsets of its currently undecided entries of the required cardinality; empty and forced rows propagate. The node guard is checked as an error on any unfinished enumeration. Nothing depends on a timeout, an LP solver, or unreported candidates.

All 32×9=288 systems were exhausted in 371,333 search nodes with the implementation provided. Nonempty systems (π index, value table, number of placements) are (23,1,3), (23,2,1), (30,0,3), (30,3,1), giving eight labelled banks. The intermediate JSON optionally included with the proof encodes each as [π-index,table-index,placement-index,bank]. Its integers are 60p+q, with p and q the zero-based lexicographic nonmate pair indices in their own wings.

### 3. No bank admits the third wing

For each bank and each R_i guess its distinct mate R_h. Let B_i be the ten far points adjacent to R_i. They have exactly
```
2−[j=i]−[M_P(j)=i]−[j=h]−[j=π(i)]
2−[j=π(i)]−[M_Q(j)=π(i)]−[j=π(h)]−[j=i]
```
contacts at P_j and Q_j, respectively. For the first formula subtract from 2: the actual adjacency, the old P-mate common neighbour, the old R-mate common neighbour, and the old Q transverse common neighbour. The second formula interchanges P and Q while keeping the actual index map. Different root-triangle vertices do not supply common neighbours of these points in different wings. Two far points in B_i cannot share two or more of their already prescribed P/Q contacts, for their common neighbour R_i would be a third. Enumerate these binary row selections by the same forced-count principle. Their ten-element size follows already by summing the P_j counts (total 20 and each chosen point meets two P sites). A negative requirement is immediate impossibility.

The two rows belonging to a mate pair R_i,R_h are disjoint: their root already supplies their sole common neighbour. For distinct nonmates R_i,R_j the two rows must meet in **exactly one** far point. The common root supplies one of two; the R-wing itself is a matching, and the P and Q transverse matchings are bijections, hence no further old point supplies it. Finally no far card lies in more than two rows (it meets exactly two R sites). A realization would select six disjoint labelled mate pairs covering all twelve sites with these intersection conditions.

For π=23 the four banks respectively yield 483/488/488/428 choices summed over the ordered single rows (i,h) and 164/136/136/115 choices of disjoint mutual row pairs. The π=30 four have the same respective totals. No complete covering exists. The provided deterministic covering search fixes a site with fewest currently available mate-pair records; at the root these menu sizes are 11/4/4/7 for each set of four. In every resulting branch some remaining site already has no available record, so the cover-search has no nodes at depth two. **Arbitrary two records can be compatible**; the last statement is about this search on required sites, not an empty compatibility graph. An independent implementation of this final stage only, using the eight banks from stage 2, finds respectively 50/59/59/36 compatible unordered pairs of records and no three mutually compatible records. Either conclusion prevents six.

### Reproduction and controls

Place the adjacent files together and run:
```sh
python3 2026-12-20-rank38-two-wings-independent-tables.py > /tmp/conway99-tables.json
node 2026-12-20-rank38-two-wings-independent-placements.js < /tmp/conway99-tables.json > /tmp/conway99-eight.json
node 2026-12-20-rank38-two-wings-independent-third-wing.js < /tmp/conway99-eight.json
python3 2026-12-20-rank38-two-wings-independent-positive.py | node 2026-12-20-rank38-two-wings-independent-third-wing.js
```
Python 3.9+ and Node.js with BigInt; no packages or network. The final lines report 0 covers on every bank. The positive-control constructor independently builds the known additive strongly regular graph (243,22,1,2) and checks its intersection constants by translation. The same third-wing row routine retains all 20 authentic rows after mixing each true 18-site row with eight distractors; all 190 known true row intersection counts are also checked. This tests the row interface and mate intersections, not an unrestricted enumeration of the 243-point graph's completions. The nine nonnegative integer tables and eight verified physical P/Q selections are additional positive controls in stages 1 and 2.

Together with the previous scalar reductions, absence of a third wing exhausts all nonzero two-wing relations. No far–far adjacency is guessed in this last proof.

### Adding the root triangle gives rank 25

Include the three roots x,y,z, where P is the wing of x and Q the wing of y. The resulting 27 columns of the full matrix G have rank exactly 25. Indeed, for each vertex v let ℓ_v=(3I−A)e_v. The SRG equation gives G(3I−A)=21I−7A−42J, zero modulo seven. Thus ℓ_x and ℓ_y are independent relations on the 27 columns. Conversely, let (t₀,t₁,t₂) be the root coefficients of a relation, T their sum, and s the total coefficient sum. Adding the three root equations gives 2T+11s=0, and the third root equation is 4t₂−T+4s=0. Thus T=−2s and t₂=2s modulo seven, so t₀+t₁+2t₂=0. The root restrictions (3,−1,−1) and (−1,3,−1) of ℓ_x,ℓ_y form a basis of that plane. Subtract the corresponding combination to clear all three root coordinates. The established two-wing independence then forces the remainder to vanish. In particular only these two local star relations occur on this support.
