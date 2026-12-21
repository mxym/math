# Seven closed-neighborhood centers for a 337: exact necessary forest list

Zhang, Yongxian

This continues the unconditional minimum of seven closed-neighborhood XOR centers for the binary support of a true337 field. It does not prove that any representation of length seven exists. For the following list, there is no restriction on rank or on the presence of any field type.

Let T consist of seven distinct centers and label them 0..6. Use edge bit order (0,1),(0,2),…,(5,6). A center of odd degree in T is an old zero; one of even degree is an old negative or one of the at most two nonadjacent old positive roots. This is parity of (3I−A)1_T. Let A_T be the seven-by-seven adjacency matrix and let b_i be the old labels there. For each sign vector s in {−1,+1}^7, the half-field g=(b−D s)/2 is integral. Write m=Σs and K=Σ_i s_i b_i+Σ_{ij∈E(T)} s_i s_j. Then
```
  charge(g) = (3−m)/2,        squared norm(g) = (184+2m²−12m−14K)/4,
  g_i = (b_i−3s_i+(A_T s)_i)/2 on T.
```
This uses ||D s||²=147+2m²−14e_s and b·D s=7Σs_i b_i+6m. In the fixed maximal extension it is legitimate to divide by two modulo seven.

Every induced core has valid λ/μ counts within T and enough possible old negative contact stock to cover all exterior old negatives once. Precisely, start from the individual negative-degree upper bounds (old negative 2 plus its root degree; old zero 6 plus its root degree; old positive 10), subtract the incidences to negative stations still inside T, and compare with 35 minus the number of negative stations. In bounding unknown root adjacency, if no root is in T, total extra root contacts across the seven sites are at most |T∩N|+|T∩Z|+3 (at most two common negative neighbors and at most one common zero); if one root is in T, add at most one per nonpositive station. For a coarse check add |T∩N| (all internal negative sites, whether adjacent to a center or reached only by the closed center itself) to the un-subtracted contact budget: T∩N contributes at most 3|T∩N|+2 negative incidences, T∩Z at most 7|T∩Z|+1, and T∩P at most 10|T∩P|. This yields 35≤4|T∩N|+2+7|T∩Z|+1+10|T∩P|.

For every sign pattern demand the exact norm and signed-sum floor (nonzero neutral ≥14, |charge|=1 ≥21, otherwise ≥11·|charge|), and the squared norm of the seven fixed coordinates plus the absolute signed sum remaining outside. Test the same short-shell floors after changing one coordinate by a station shift: the two possible norms are t+23±2(7g_i+2a) at charge a±1. A zero neutral shift value is allowed. Also demand each coordinate's g_i²±g_i not exceed the corresponding full t∓11a. Neutral norm24 is signed unit. At either sign of a norm24, any four affected sites span at most two edges, since shifting the four negative sites by their stations gives charge four and cost 84−14e, and the positive case follows by sign reversal. A charge-three norm35 is signed unit: its squared norm plus signed sum equals two, so any −2 would shift to charge four below its floor (positive doubles already exceed the mass). 

These finite tests yield exactly the following 12 necessary unlabeled colored cores, listed by their canonical nondecreasing (degree, old color) order, with ties resolved by the minimum edge bitmask. The final column counts sign patterns yielding true 024. All listed graphs are forests; each has four or six old zeros and at most one old positive.
```
 ID  mask     b(0..6)                  number of 024 signs
  1    42016  [0,0,0,0,0,0,-1]          0
  2   345088  [-1,0,0,0,0,-1,-1]        0
  3   393216  [-1,-1,1,0,0,0,0]         1
  4   410624  [-1,0,0,0,0,0,0]          0
  5   463904  [0,0,0,-1,-1,1,0]         1
  6   861216  [0,0,0,0,-1,0,0]          0
  7  1352736  [0,0,0,0,-1,0,0]          1
  8  1360928  [0,0,0,0,-1,1,-1]         1
  9  1393696  [0,0,0,0,0,0,-1]          0
 10  1444128  [0,0,0,-1,-1,1,0]         2
 11  1458176  [-1,-1,0,0,0,-1,0]        1
 12  1720320  [-1,-1,0,0,0,0,-1]        1
```
The raw census in nondecreasing uncolored degree order is 16,758 labeled masks, 5,329 after the old core pair-cap test, 52,460 after assigning nonadjacent positive choices and parity colors, 23,083 after the coarse/fine negative coverage filters, and 176 after all signed half-field tests, grouped into the 12 displayed cores. In particular any representation using a positive center would force true024. In a graph with no true024, the only cores on this preliminary list are 1, 2, 4, 6, 9.

## The rigorous exclusion of core 11

For an exterior vertex write (M,c) for its seven-bit neighbor mask and old color c in {−1,0,+1}. Its parity requires |M|≡c mod2. Known core common-neighbor bounds apply to the pair between the exterior vertex and each old core vertex, and to each pair of vertices in M. Its respective signed half-coordinates are (c+Σ_{i∈M}s_i)/2, so the same shift floors and 024 four-site rule apply. In addition its old b color requires no other positive neighbor at a positive, at most ten known negative and four known zero neighbors there, at most 2 plus the possible root contacts among known negatives at an old negative, and the analogous 6 plus root contacts at a zero. Use total zero degree 8 minus twice its known root contacts as an upper bound at an old zero.

Let n_{M,c} be the nonnegative count of each surviving exterior type. The count, station degree, station signed neighbor sum, and pair-codegree rows are exactly the following, in the stated order:
```
   rows N, Z, P
        deg_i, i=0..6
        eig_i, i=0..6
        pair_ij, pairs in the edge bit order.
   column [(c=−1),(c=0),(c=1);  M_i; c M_i; M_i M_j].
   RHS [35−n, 62−z, 2−p; 14−d_T(i);
        −4 b_i−6−(A_T b_T)_i; 2−A_T(i,j)−(A_T²)(i,j)].
```
For core 11 the resulting 117 permitted columns all have nonnegative dot with the following integer row vector, whereas its RHS dot is −4:
```
[-1,0,3,-1,-1,1,1,-1,-1,1,-2,-2,0,0,-2,-2,0,2,0,0,2,2,0,0,0,2,2,0,-2,0,0,-2,0,0,-2,2,0,0]
```
This rules out core 11 unconditionally. Exact dual and column certificate are below. No other core is claimed excluded: the other eleven pass the exterior-column relaxation even after adding the no026/θ=0 restrictions used in the experiment. Root-height and symmetric exterior-edge moment relaxations also leave those eleven open. These are not constructions of genuine markings or graphs.

## Independent standard-library replay

Run `python3 verify.py` in this directory. The independent replay reconstructed the exterior separator with all 117 columns (minimum 0, right side −4) and the complete sequence of 16,758 / 5,329 / 52,460 / 23,083 / 176 intermediate counts and all twelve canonical rows. The numbered core 11 is excluded; the other eleven are necessary candidates only. No SciPy or optimizer is required.
