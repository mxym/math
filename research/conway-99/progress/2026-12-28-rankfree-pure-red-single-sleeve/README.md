# A rank-free exclusion using one complete root neighborhood

Zhang, Yongxian

Fix one of the explicit 30-station matrices left in the pure-red three-edge reduction. The two published signed 016 cores meet exactly at stations 0 and 3. The proof below eliminates the example in file `example.txt` for **every** strongly regular graph with parameters (99,14,1,2), without assuming any modular rank, sign palette, or additional automorphism. It does not claim that all three-edge matrices are eliminated.

## Root positions

Choose the common root with fewer candidate six-station sleeves (either is a permissible proof). Its old support contains eight of its fourteen neighbors. Add the six remaining neighbors exactly as in the published two-neighborhood verifier, including every possible perfect matching induced on the 14 neighbors. This step only needs the first root, independently of the second. The graph now has 36 named stations, including r and its entire neighborhood. Two adjacent points of N(r) are matched and already have r as their unique common neighbor. Every unmatched pair in N(r) has exactly one more common neighbor; it lies outside the closed neighborhood. Conversely each station at distance two from r is adjacent to exactly two members of N(r). Thus the 63 omitted stations occupy **63 known and mutually distinct pairs** of N(r), exactly once each. Twenty-one of the original 84 distance-two pairs already have their station on the named board.

Generate every prospective 36-bit neighborhood mask using the two 016 restrictions on the old 30 stations. Choose exactly the remaining number of hits (zero, one or two) from the six new members of N(r), so the mask occupies one of the 63 free pairs. Require no partial degree or codegree already to exceed the strongly regular constants. Any actual remaining station is retained.

## Spectral filtering and exact accounting

The real matrix K=27I+J−9A has eigenvalues 0,63 in such a graph, hence every principal submatrix is positive semidefinite. First test the 36-station board and then the matrix formed by each one-station extension. A floating factorization merely proposes a witness. No board or mask is rejected unless the program constructs an integer vector x and directly finds
`27 Σ x_i² + (Σ x_i)² − 18 Σ_{ij an edge} x_i x_j < 0`.
The tested integers satisfy |x_i|≤10^7 and the sum is evaluated in signed 128-bit arithmetic. Numerical degeneracy or a failed proposal is harmless: it leaves the mask in the allowed set.

Within each free pair's list of masks, repeatedly impose the exact counts G_ii=14−deg_B(i) and G_ij=2−B_ij−|N_B(i)∩N_B(j)|. The minimum number of sites hitting a specified pair i,j is the number of cells in which every allowed mask hits both; the maximum is the number of cells in which some mask does. An empty cell or incompatible minimum/maximum is a contradiction. If the required value is a minimum, optional hits in every non-mandatory cell are removed; if it is a maximum, force the hit in every capable cell. This propagation makes no assumption of independence or mutual compatibility between cells.

For any surviving sleeve, the supplied integer price (c,w) satisfies the two strict inequalities
`c + Σ_{i≥j} w_ij z_i z_j > 0` on every retained mask z and
`63c + Σ_{i≥j} w_ij G_ij < 0` on the actual named board.
Summing the first over the 63 physical cells contradicts the second. The published sample has 17 sleeves at root 0: 8 are already nonpositive by an integer negative witness, 2 have an empty exterior cell after the same rigorous filter, 4 fail forced-cell accounting, and the remaining 3 have strict integer prices.

Run `python3 -IB replay.py` with Python 3 and a C++17 compiler supporting signed 128-bit integers. No LP solver, numerical Python, network, or input beyond these files is used. Prices were discovered using an LP but all prices are verified in Python integer arithmetic.

