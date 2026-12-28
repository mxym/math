# Two complete root grids: a simultaneous perfect-matching obstruction

Zhang, Yongxian

Consider an induced 42-station board containing the two ordinary 016 cores of the pure-red construction and the full neighborhoods of their common roots p=0 and q=3. This gives a rank-free completion test. Its output excludes the specified board, not the whole e=2 or e=3 family. The finite demonstration below consists of an explicitly recorded **selection**, not a representative coverage theorem.

## Two permanent labels for every missing vertex

For each r=p,q the graph on the 14 neighbors of r is a perfect matching. Each nonmatched pair x,y of neighbors already has r as one common neighbor and has exactly one other, at distance two from r. Conversely each station at distance two from r identifies its unique pair of r-neighbors. Thus at each root precisely 57 two-neighbor cells have not yet been occupied by known stations, and each missing station occupies one of them. Every missing station has a pair of labels (one p-cell and one q-cell). Both label projections are bijections. This is stronger than separately requiring that every cell is hit by a candidate.

Enumerate 42-bit outside masks using the two marked core restrictions (the 129 signed 016 restrictions on each core as in the pure-red earlier stages). They avoid p and q. Choose 0,1,or 2 hits in each six-station added sleeve to reach exactly two neighbors of each root; check all available degree and common-neighbor capacities. For each available mask z, test the 43 by 43 real Gram extension K=27I+J−9A. In a real (99,14,1,2) graph this is positive semidefinite. Discard only when an explicitly constructed vector x of integers gives a strictly negative directly evaluated quadratic form. The factorization used to look for x is not evidence. Each rounded coefficient is checked finite and bounded by 10^7, and each integer sum uses 128-bit arithmetic. If a witness cannot be certified the mask stays.

Build a bipartite graph of the 57 left and 57 right cells, retaining an edge if at least one allowed mask has that label pair. If no perfect matching exists, report a Hall obstruction. On a failed augmentation the implementation explicitly verifies that the visited left set has **strictly fewer** distinct right neighbors. If a matching M exists, let the directed graph on the left cells contain x→M⁻¹(y) for each allowed edge xy. The edge xy can belong to some perfect matching exactly when x and M⁻¹(y) belong to the same strongly connected component: a matching change is an alternating cycle (or the identity). Reachability is evaluated by exact bit sets. Every edge that cannot participate in any perfect matching and every mask on it can therefore be dropped.

For each partition into cells in turn enforce the remaining diagonal capacities 14−deg_B(i) and pair capacities 2−B_ij−|N_B(i)∩N_B(j)|. A cell definitely contributes to i,j when every mask in it hits both; it can contribute when at least one hits both. Test their exact lower and upper counts, and force optional incidences if either bound is already exhausted. Reconstruct the second partition from the same individual masks, not independent field counts. Iterate perfect-matching filtering, p-cell and q-cell moment filtering until fixed point or contradiction. All these deletions are necessary and preserve any actual extension.

## Recorded finite sample

The data contain 326 distinct explicitly named 42-site boards from earlier direct extension experiments on four labelled e=3 mothers and one e=2 mother. The earlier numerical screen for positive semidefiniteness was used **only to select difficult examples**, not as a certified premise. The proof checks these 326 literal matrices directly, including core labelling, root neighborhoods and all partial codegrees. There is no claim that all possible 42-site boards were selected, nor that all selected matrices are realizable or genuinely PSD.

Run `python3 -IB replay.py` with Python 3 and a C++17 compiler supporting signed 128-bit integers. No solver, network, external archive or numerical Python is needed. Counts: 69 fail an initial missing pair capacity before spectral filtering; 1 falls below 57 remaining candidate masks; 93 have an explicit Hall deficit; 163 fail forced moments after imposing the two cell systems. No member of this sample survives. The proof does not use an F7 rank.

