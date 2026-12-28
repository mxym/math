# The complementary 230 of a three-source 125 matching fiber is globally unique to that key

Zhang, Yongxian

In either rank-38 fourth support containing genuine 125 and 230 but no 018 or 026, **each genuine 230 field is the complementary payment of at most one three-source 125 positive-matching key in the whole graph.** If F counts these three-source fibers and V₀ counts (unrooted) genuine 230s with independent positive shore, then **F ≤ V₀**. The previous bound was 2V₀. This is a physical injection across different four-vertex matching keys; it is not a construction, the absence of genuine 230s, or an exclusion of either support. This payment and an ordinary-016 root of a 230 are different notions.

## What a second key would force

Use the [fixed matching theorem](https://github.com/mxym/math/commit/53ae1155ce0a454783b0eac75854b4334a397b9c), [two-key upper bound, actual Fano uniqueness and common classes](https://github.com/mxym/math/commit/9c7235b08e4c830e74e2083bca7393b0d094c9bb), and the [unique private square and four forced caps](https://github.com/mxym/math/commit/184f153dae41b248b68e645917b8c83259345ad0). Assume two different matching keys X₁,X₂ pay the same physical W. In their common Fano line P,N are the respective triples of negative W sites, p,n the remaining four sites on each Fano shore; I consists of the three W-zero blind sites, i the twelve W-negative blind sites. C is the four positives of W and M its eight bright negatives. All four positive vertices are independent. The known Fano cross graph on labels 1 through 7 is binary dot product one, with P=(1,2,3), N=(1,4,5). Its four edges between these private sets form a square, with C exactly their four distinct triangle caps. This square and the other two private vertices form closed negative components of W; thus no site of M sees a private Fano vertex. A site in M sees one point of p and one of n. All hypotheses and the preceding restrictions cover both supports.

H₁,H₂ are the respective sets of ten two-neighbors of X₁,X₂. Endpoints and two-neighbor sets of different keys are disjoint. The thirteen classes ordered
```
P, N, I, p, n, i, C, M, D, X₁, X₂, H₁, H₂
3, 3, 3, 4, 4,12, 4, 8,30,  4,  4, 10, 10
```
are a partition. D is the remaining bright class. The six 125s, three for each index a, are the objective physical fields with positive/negative shores
```
(Xₐ ∪ P , Hₐ ∪ C ∪ n),  (Xₐ ∪ N , Hₐ ∪ C ∪ p),  (Xₐ ∪ I , Hₐ ∪ M).
```
All local degree vectors used below start from the 110 two-key types in the private-square proof; the checker regenerates them. The previously aggregated X and H neighbors split without guessing: at a point outside both X,H the X counts agree and the H counts agree. At Xₐ the two X counts are (1,0) in owner order and the two H counts (5,0). At Hₐ they are (2,0) and (b,b+2) in owner order. In particular the split rows do not impose agreement between the two candidate keys as labeled graphs.

**An integer zero before the labeled test.** We claim that I has no edges to C, and M is independent. To see the first, take the 135 aggregated necessary equalities of the private-square theorem (class sizes, handshakes, class-pair common-neighbor counts and the three two-center sums). Add the neighbor histograms on P,p,N,n into the opposite private triple: number of sites with j such neighbors, j=0,…,4. These 20 numbers are read directly from the Fano cross matrix above. The explicit signed integer price in the archive is at least 7000 times the I-degree at every type of C, and nonnegative on all other types. Its total on the margins is 4416. Therefore 7000 e(C,I)≤4416, forcing e(C,I)=0. This verifies 155 equalities on all 110 types. For independence, write b for the degree into one Hₐ where it is common to both keys, and e=e(C,I). At M the first and third signed fields give d_C=2−b and d_M=d_I−1−b. At C one has d_M=3+d_I; at I one has d_M=6−b=4+d_C. Summing first along C-to-M and then along I-to-M gives Σ_M b=4−e, Σ_M d_I=12+e. Hence Σ_M d_M=2e=0. The three zero edge rows C–I, I–C, M–M may now be enforced at individual vertices.

## Complete lists of anchor graphs

Each of the four endpoints of a key sees exactly one site on each of p,n and exactly one site of C. Conversely each site of p,n,C is in the one-neighbor layer of that key, and sees exactly one endpoint. Thus one key consists of a bijection p→n on four points, followed by a matching of the four endpoint labels (three ways), and a bijection of the four C labels to them. Without caps, the two unordered keys are enumerated from the 72=24·3 possibilities for each. They induce two disjoint matchings with no edge between their endpoints.

Use only actual relabelings: binary linear maps on the first Fano shore, their inverse transposes on the other, compatible shore exchange, swapping the two keys, and the symmetries of each unordered pair of unordered matching edges. The Fano stabilizer of (P,N) allowing shore exchange has 16 members. Its action on the caps is forced by their defining Fano edges. No symmetry of the unknown whole graph is asserted. A known anchor pair already having more than 2−adjacency common neighbors is impossible. This enumeration followed by the physical price tests below yields:
  
| stage | labeled stations | canonical cases after preceding stages | graph failure | strict prices | survivors |
|---|---:|---:|---:|---:|---:|
| both keys, neither cap assignment named | 14+8 | 159 after elementary graph failures | already removed | 144 | 15 |
| one key and its complete cap assignment | 14+4+4 | 36 required on at least one side of those 15 | 0 | 17 | 19 |
| both keys and both cap assignments | 14+4+8 | 1,309 combining only the survivors | 736 | 571 | 2 |
| integer occupancy of those final two | same | 2 | 0 | two finite chains | 0 |

## Integer verification of the whole graph obstruction

For each named board with matrix G, generate one type for each possible station. At a named vertex its mask on the named board is its actual row of G. At an unnamed vertex enumerate **every** subset of every named class whose size is compatible with its degree vector and the remaining outside class size. Multiple unused physical vertices may carry the same type, so give each allowed column nonnegative **integer multiplicity**. A proposed mask cannot have more common neighbors with a named site than 2−adjacency and cannot contribute to an already filled named-pair quota. The restrictions just proved on C–I and M–M apply to both the named and the unnamed types.

Demand precisely one choice for each named vertex, the remaining quota 2−G_uv−(G²)_uv for each pair of named sites, and the correct external degree in every unfinished class for every named point. For all thirteen classes require their sizes, each unordered distinct-class edge handshake, and for every class pair a,b (including equality) the global row
```
Σ_v [d_a(v)(d_b(v)−[a=b]) + [v∈a]d_b(v)] = 2s_a(s_b−[a=b]).
```
Finally, for each of the six fields separately, require two-center total two: zeros with two positive neighbors plus negative vertices with four positive neighbors. This is the 40 common-positive-pair budget minus the 38 compulsory negative contributions from the private-square proof. The table is a necessary projection of one physical graph, not an existence oracle.

A direct strict price means an integer row combination nonnegative on every candidate column and strictly negative on the prescribed margins. In the two residual canonical cases 368 and 376 use the following elementary additional step: if a row combination is nonnegative on all as-yet possible columns, with total B≥0, every column with value >B has **zero** integer multiplicity. Delete all such columns and repeat. This uses neither an optimizer nor a tolerance. Six such deletions on case 368 leave 1,989 columns and a strict terminal price −641; three on case 376 leave 1,708 columns and a strict terminal price −617. The checker recalculates all deleted column sets, all strict prices, the populations, the orbit lists and the complete covered case set. No Gram rounding, modular heuristic or floating-point feasibility flag enters the proof.

Run `python3 -IB verify.py` with `prices.json.gz.b64` beside it. The gzip/base64 certificate is SHA-256 pinned after decoding; the verifier is standard-library only. The result proves uniqueness for this entire payment type, not a numerical estimate of how many 125s/230s a Conway graph contains.
