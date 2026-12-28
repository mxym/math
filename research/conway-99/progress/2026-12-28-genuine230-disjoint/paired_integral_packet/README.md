# Every adjacent-opposition full b22 square has two edgeless 230 positive shores

Zhang, Yongxian

Let two genuine signed 016 fields f,g have two positive agreements a,b, two negative agreements r,s and two oppositions. Assume all four cross-edges of the square {a,b} by {r,s} and assume the two opposed sites are adjacent. Then **both** of the genuine positive-charge 230 fields
```
d_a+d_b−f−g,              d_r+d_s+f+g
```
have four pairwise nonadjacent positive sites. This is an all-rank assertion about **one** physical square; it does not require a pentagon or any fifth 016. It does not rule out a pair in which both positive shores are edgeless. Neither fourth support and not the full Conway-99 problem is excluded by this result.

The [036 square restriction](https://github.com/mxym/math/commit/59b7b6624bcd0440b896ef9bce01e437172277ef) says each positive shore has at most one edge, involving neither root. Reverse both parent signs if necessary and call a supposed one-edge field w. Its companion W either is edgeless or has one edge.

**Mixed (1,0) case.** The [physical paired-board proof](https://github.com/mxym/math/commit/af461a76a380c85bacc34024b9167cd7a20836a2) supplies 136 ledgers of two literal native decks on the same 26 sites. Each of the 73 external sites uses one common labelled word. Its integer occupancy X_H bounds were explained in that proof, as were the measured common-neighbour equations and the bounds on any remaining native-word selectors. The published strict linear certificates remove 108 ledgers. Each of the 28 others is eliminated here **without changing its rows or adding assumptions about an unknown edge**.

Write Mx=b and L≤x≤U for those exact rows and current bounds. For any signed integer combination y, put c=yM. The verifier computes the lower bound exactly:
```
m(c;L,U)=Σ_{c_i≥0}c_i L_i + Σ_{c_i<0}c_i U_i.
```
If m(c;L,U)>y·b the node is contradictory. For a group T of integer occupancies, the certificate may first assume Σ(T)x≥1, append the equality Σ(T)x−s=1 with 0≤s≤Σ(T)U−1, and certify a strict contradiction. Therefore all occupancies in that group are zero; no inference that a merely small floating-point value is zero is made. After this optional operation, at an internal proof-tree node split an actual bounded integer occupancy X_i between the disjoint exhaustive intervals X_i≤m and X_i≥m+1. Both children must verify. At each leaf the displayed strict integer inequality verifies with the current bounds. The 28 proof trees together use 293 integer splits, 321 terminal leaf prices and 28 group prices, for **349 strict integer combinations**. Minimum strict gap 1; maximum depth 16. This completes the mixed case independently of what a numerical integer solver reports.

**Both (1,1) case.** Run the *same* complete paired mother generator with the companion required to have one internal positive edge rather than zero. The 1-edge side's only possible source single-field rows are still 1.10 and 1.34; the companion must also use one of these actual rows. No positive is hidden outside the union of the two 016 supports; the four companion masks are fixed after exhausting each added positive's opposite-deck exterior word. In both the original and reversed source-labelling search orders there are 40 physical pretests reaching this layer and 56 full extra-anchor word assignments. Their counts by the companion edge indicator are 40 and 16. **None** of the 16 one-edge assignments passes the existing complete two-population necessary tests. This second part needs no new prices: `both_edges.py` changes just the companion-edge requirement in the pinned full generator and instruments the actual accepted-ledger count; it requires zero, not a missing output file. The original generation never stops on the first admissible partial assignment.

Combining (1,0) and (1,1) and using the symmetry of the two diagonals proves the statement.

**Plain integer replay.** Let BASE be the original native source directory and PAIRED the preceding paired-board package (linked above). First follow the paired package instructions to produce its canonical root_input.clean, board.cpp, work_oprow.dat, work_b22_ledgers.dat. Then, inside that scratch directory, with HERE this new package:
```
python3 -IB "$HERE/verify.py" "$PAIRED" root_input.clean work_b22_ledgers.dat "$HERE/prices.json"
python3 -IB "$HERE/both_edges.py" board.cpp both_edges.cpp
c++ -O3 -std=c++17 both_edges.cpp -o both_edges
./both_edges <root_input.clean > both.log
python3 -IB "$BASE/rooted_join_input.py" --reverse > root_input.reverse
./both_edges <root_input.reverse > both_reverse.log
```
The standard-library verifier requires precisely the 28 ledgers unpriced by the published 108 certificates and validates their regenerated ledger hash. It checks every bound split and all row prices with integers. The all-edgeless case is not used as a contradiction.
