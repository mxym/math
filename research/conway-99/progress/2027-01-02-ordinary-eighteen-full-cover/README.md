# A coherent eighteen-family covers every site; at least 149 pairs share an edge

Zhang, Yongxian. In a hypothetical strongly regular graph with parameters (99,14,1,2), select eighteen ordinary 016 axes admitting orientations with mutual real products +2. No rank or palette restriction is imposed.

* The fields cover **all 99 vertices**. Their common sign has classes of 50 and 49, and every vertex belongs to **one to five** of the selected fields.
* No edge is in three of the selected fields. Among the 153 pairs, at most four intersect in a nonedge. In particular at least ten of the fields meet **every other field of the family in an edge**.
* More precisely, for some integer a between 0 and 4 inclusive, there are exactly 153−a double edges, 270+2a single edges, and 15−a unused edges in the common 438-edge cut. These are necessary alternatives, not examples. This does not rule out an eighteen-family.

**The extra moments.** Let C be the 99 by 18 unsigned support matrix, let e be the completed common sign vector, and put m=C1. The [separate-shore incidence identity](../2027-01-02-ordinary-coherent-coverage/README.md) uses the [pure-red exclusion](../2026-12-28-allranks-pure-red-two-edge-complete/README.md): any two distinct fields meet once on each of the two signs, not just twice with unspecified signs. Each individual field has eight sites of each sign. Consequently every entry of Cᵀ diag(e) C is zero, including its diagonal. For a fixed site x write l_y for the number of fields through x and y, so the column l equals CCᵀ e_x (where e_x denotes the coordinate unit vector). Multiplying the matrix identity by Cᵀe_x and 1 in the three possible quadratic or mixed forms gives

    sum_y e_y m_y² = 0,
    sum_(y != x) e_y l_y² = −e_x(sign) m_x²,
    sum_(y != x) e_y l_y m_y = −e_x(sign) m_x².

These identities use neither a field-count conjecture nor rounded matrix ranks. For sites of like sign l≤1: otherwise two fields would meet in two sites of that shore.

**Input and orientation.** The [eighteen edge ledger](../2027-01-02-ordinary-eighteen-edge-ledger/README.md) supplies 42 necessary (L,U,a,B) lists, the vertex types (m,e,c,b,g,d), distinct-site flags (h,l), and the third-order-free demands in its file model.py. Its sources include the [one-empty bound](../2027-01-02-ordinary-eighteen-one-empty/README.md). Here L is the positive total sign, U the number of unused cut edges, a the number of nonedge field pairs, and B the sum of binom(l−1,2) on nonempty edges. The upstream proof replays from the 642 original budgets in this checker. Its one six-site bound rules out a pair of distinct six-sites. Two empty sites are already impossible.

Write E for the number of empty sites, so E is zero or one. For E=1 choose the global orientations so the sum on occupied sites is nonnegative, then put positive sign on the empty site. This is always an admissible completion: the two possible completions both meet the old sign bounds. Since the empty site's opposite degree is seven, E=1 requires U≥7. Now the 42 lists split into 75 necessary cases. Unlike an upper bound on E, each case uses its value as an exact equality.

**Integer ledger.** Append the global signed-square row to each station column; append both rooted moments to the old distinct-site flag vectors. The target at x contains the global inventory with x itself removed, and the 15 flagged demands. A root-removal certificate is a vector of integers whose price is nonnegative on every still available flag with that root, and strictly negative on the exact target. The code removes the root only after checking the entire current list. Global terminal prices work in the same way.

Other cases close by coupling both endpoints. For each remaining type i introduce a nonnegative variable for its population. It contributes its station column globally and the negative of its root demands in the block for i. For every unordered distinct pair of types and every permitted flag, one nonnegative pair population supplies both endpoint columns, with the reversed flag used at the second endpoint. If the types coincide the variable may count ordered pairs and supply just one endpoint column. Blocks with the same selected type signature can be added before pricing; the verifier still checks both actual endpoint types on every pair column. Every physical graph gives such a nonnegative solution. A terminal integer functional nonnegative on each column and negative on the target therefore excludes the case.

There are 3,903 additional ordered root-type removals, checked on 440,197 flags. Terminal checks cover 54,527 columns; the smallest strict integer gap is 2. Seventy entire cases are excluded. In each of the other five, the root removals already exclude six-sites. Their budgets are exactly (L,U,a,B,E)=(1,15−a,a,0,0), for a=0,1,2,3,4. Since the two-element exception can touch at most 2a fields, at least 18−2a fields have all their 17 partners on edges. Each field has 32 edges, and each double edge is charged by exactly one pair; this gives the edge counts above.

**A cut projection consequence.** For the unique common sign up to reversal, the square of its projection onto the real minus-four space perpendicular to the eighteen fields is exactly 4048/1575. Indeed the full projection has square 5968/63 by the 438-cut calculation and L²=1; the ordinary span takes 18·256/50. In particular any perpendicular physical Fano field has |e·f|≤4, since e·f is even and 14·4048/1575<36. For a perpendicular second coherent ordinary family of size k, put t_i=(e·g_i)/2 (an integer). Its Gram 14I+2J gives the joint necessary condition (k+7)sum(t_i²)−(sum t_i)²<9(k+7). These statements concern the chosen family, not the entire graph's ordinary inventory.

**Replay.** Use Python 3.10+ and only its standard library:

    python3 -IBu verify.py --up ../2027-01-02-ordinary-eighteen-edge-ledger

The upstream seal, every upstream file, all 75 splits, and every integer price are checked. The certificates do not rely on trusting an LP solver.
