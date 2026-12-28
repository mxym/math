# Root slots for a complete same-sign 016 square

Zhang, Yongxian

Suppose two genuine signed 016 fields f,g have common positives a,b and common negatives r,s making the full square: each of a,b sees both r and s. Each native shore is independent, so these four sites induce exactly K2,2. For the positive-root 230 w=d_a+d_b−f−g, the other two square vertices have value zero. They are precisely the two common neighbours of the nonedge a,b. In the [raw-036 switch](https://github.com/mxym/math/commit/a7acad6ca9f98a1a0dd35253d4b4818081197aea), the number of incident positive partners of a,b plus their number of zero common neighbours is at most two. Thus neither a nor b has a positive partner. Any positive edge in w must connect its *other* two positive stations: j=e(P) is 0 or 1, never 2.

Apply this to the exact [native-deck square-root slot table](https://github.com/mxym/math/commit/771cfd73b5593321e6171860b3c76fe6c1acee2f), in the [published population numbering](https://github.com/mxym/math/commit/1b2bf664be89e4b9047cccfbb0303ac5eef51a0c). In that table j positive edges are labelled 01,23 in sequence, b22 means exactly two negative agreements (and hence exactly two oppositions). Allow b22 slots with neither root on those j edges. Of the initial 13/10/4 physical slots in the j=0/1/2 sections, precisely **13/2/0** remain in this projection. In the j=1 section the two are **row 10, root 23** and **row 34, root 23**, with populations
```
1.10 n=(1,4,4,1,4,2,2,0,4,2,2,0,0,0,0,0)
1.34 n=(0,5,5,0,4,2,2,0,5,1,1,1,0,0,0,0)
both z=(51,4,4,0,4,0,0,0,4,0,0,0,2,0,0,0).
```
The j=0 indices are 29,36,38,39,40,41,42,89,93,94,95,126, with rows 40 admitting root 01 as well as 23 and all others only root 23. Neither this calculation nor the full board projection proves any surviving root can be realized. This small table is already implied by the two cited results: a restriction that applies even without requiring the opposed points to be adjacent. A diagnostic separate enumeration does impose that adjacency and finds no additional slot exclusion in this projection.

**Both charges at the same square.** The reverse construction is W=d_r+d_s+f+g. The signed parents −f,−g have the same square on their positive diagonal r,s, and w+W=d_a+d_b+d_r+d_s, precisely the genuine C4 switch. The two inventories may thus be constrained on the same actual parent pair; the 13 and 2 are not counts of unordered paired field realizations.

Run `python3 -IB square_b22.py PATH/TO/rooted_join.json`. The optional full-board test is `python3 -IB square_b22.py PATH/TO/rooted_join.json --source PATH/TO/rooted_join.cpp --out board.cpp`, then compile board.cpp and supply the two published `rooted_join_input.py` orders. The modification preserves original identification and enforces the two additional literal tests on the same physical vertices. Positive results remain only a necessary local test.
