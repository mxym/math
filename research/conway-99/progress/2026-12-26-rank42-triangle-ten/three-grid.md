# Three grids also force price ten for an actual rank-42 triangle

Zhang, Yongxian

On the same determinant-49 no-Fano rank-42 N412, (M,S)=(0,1) face, **every physical triangle on at most three grids has p_C ≤10**, for the number of unordered actual 333 intersection-three splittings. This extends the [two-grid theorem](two-grid.md). In particular eleven is possible only at a four- or six-grid line (five cannot occur because the remaining six sites would form a sixth prism). With the general price eleven already known and [G≤63](../../../theory-2026-12-13/conway-99/grid-bound-63/README.md), the total is at most 2310 + #(four- or six-grid lines) ≤2310+G≤2373: at least two private lines per grid leave at most 4G nonprivate incidences. No full face or rank exclusion follows.

## All geometries for three grids

At g_C=3 the 36-site wing consists of three prisms and one connected 18-block D, since any six-site wing component is a prism. The −4 vanishing subspace has dimension 7+4=11. Thus eleven actual sign columns would span the space, giving exactly the diagonal identity of the two-grid theorem, with the same 4×4 sector Gram K. The 60 remote sites each take one vertex from every prism and a triple F in D. In the notation of that theorem the diagonal computed from F is (23/10 − E_D(F))/7. Its equality with the sector-sign diagonal of the same site is necessary.

We use the complete [18-block catalogue](../../unpublished-neighbor-sieve/triangle-wing-eighteen-currents.md) at the *named-wing* stage only; no rank-36 conclusions are used. The replay repeats its elementary normal form directly. All three labels have six vertices. Name the A-to-B and B-to-C matchings identically, fix the mate involution P=(01)(23)(45) in A, choose mates in B and C (15 each), and the C-to-A matching (720). Simultaneous conjugacy by the 48-element centralizer of P gives 3,802 orbits accounting for all 162,000 inputs. Keep only connected blocks with all pair quotas m_ij=2−[i∼j]−[same label]−|N_D(i)∩N_D(j)| nonnegative. There are exactly 2,413, without permuting wings.

Every positive-quota pair *must* lie in some realized remote triple, with the same fixed sector population n used everywhere. An admissible triple needs positive quotas on all its pairs and a geometric diagonal attainable by a row sign sum of the fixed population. We allow all such triples and simply require them to cover every positive pair; ignoring exact multiplicity and higher compatibility weakens the test. This excludes 2,412 of the 2,413 boards for every one of the 364 sector populations. The last board has internal mate lists (1,0,3,2,5,4), (2,4,0,5,1,3), (5,3,4,1,2,0), and identity return matching. It retains just four n, namely (0,4,3,4),(3,4,0,4),(4,0,4,3),(4,3,4,0).

For integer energies the code forms the grounded 17×17 Laplacian B of D, omitting its last vertex, and computes an integer S and d>0 with BS=dI, checked entry by entry. Embed S with zero last row and column. The centered forcing 1_F−1/6 has zero total, so grounding at the last point yields exactly its energy under the Laplacian pseudoinverse. Thus E_D(F)=(6·1_F−1)ᵀS(6·1_F−1)/(36d). All sign and graph values are compared as rational numbers.

## The last board is impossible by true column moments

For any of its four populations name the two size-four sectors A,B and the size-three sector C. Let y be a row's vector of signed sector sums. Its only possible diagonals and corresponding moments are:

| diagonal | y_C² | y_A²+y_B² | y_A y_B |
|---|---:|---:|---:|
| 37/252 | 9 | 16 | 0 |
| 209/1260 | 1 | 32 | 16 or −16 (one fixed sign for each population) |
| 83/420 | 1 | 0 | 0 |

The finite checker enumerates all row sums; in particular the middle product cannot change sign between two rows of a fixed population. As K_AB=0, the inner product of the two groups' column sums must be zero. Thus no row has the middle diagonal. Let a count the first type among the 60 rows. Taking the size-three moment gives 60+8a=4(14·3+3²)=204, hence a=18. But the two size-four moments now sum to 16a=288, rather than the required 2·4(14·4+4²)=576. This rules out all four populations.

Run `python3 -I -B two.py` and `python3 -I -B three.py` (standard library; exact integer and rational arithmetic). Neither an external catalogue file nor a solver is needed.
