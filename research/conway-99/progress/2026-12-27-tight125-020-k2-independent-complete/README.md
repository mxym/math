# No independent 020 difference with exactly two common positives on a tight key

Zhang, Yongxian

At every rank and with no absence assumptions, let f,g be two distinct tight genuine 125s at one signed square Q. If they share exactly its two positive roots, their difference is **not** a 020 with independent shores. This completes the previously frozen subcases where both positive shores were edgeless, or where the two root heights sum to at most one. It does not exclude genuine 020s with an edge in each shore. It does not exclude differences at three or more common positives.

Use the preceding two-positive independent-axis proof for the edgeless/edgeless and height 0/1 cases, including its verified 442-board boundary. This addendum **does not rerun those boards**. Suppose at least one positive shore contains an edge and H≥2. Write A,V for the private positives of f,g, D,E for their private negatives, all of size five, M for the thirteen common negatives. F=f−g is positive on A∪E, negative on V∪D. Each native positive edge of either tight field is a matching edge incident with one root of the positive diagonal p,x. Write a,b∈{0,1,2} for their respective edge totals and β_p,β_x∈{0,1} for the edges of g at the two roots. A one-sided cut of f determines h(r)=deg_D(r)+β_r at each root, and these must be at least deg_A(r). No private positive overlaps a negative, and there is no second private positive edge missing from these two root flags.

Generate all independently permitted cuts D on all 371 tight native source boards: D is independent, avoids both gates, and A sites must see at most four D. Choose both β bits. A common negative m has h(m)=deg_A(m)+s_m where s_m=deg_E(m) is zero or one, Σ_M s_m=b+3−e(M), and deg_M(m)+s_m≤1 because the second negative shore is a matching. Check that h(m)≥deg_D(m), h≤4, and Σ_M h−H=20 and that these exhibited heights fit one of the five established full independent-020 profiles. If b≥1 both negative Q-gates must be clean in g; if b=0 at least one must be. The signed and unsigned spectral tests of the preceding proof still apply (the axis has independent shores, regardless of native positive edges in either original field). All comparisons use exact integer arithmetic, with arbitrary-size fallback when a fast integer sum cannot be certified safe.

Run `node verify_upper.js` (no external dependency). States are matched by the 15-site overlap K∪M with signed labels and square preserved. The height at each of p,x and its actual root bit in one head must agree with the partner's predictions. As in the preceding case, the only undetermined rectangles are A–V and D–E. At both positive and negative ends the cross-rectangle degree is four minus the already fixed neighbors of the opposite axis shore. For example an A vertex with three native neighbors in D needs exactly one in V. All masks are checked against actual degree/codegree bounds; both complete SRG principal projectors are tested on any filled 35-site board.

The following counts are unordered candidate head pairs **before** physical identifications, not counts of graph realizations:

| unordered positive-edge types | H=2 | H≥3 |
| --- | ---: | ---: |
| 0/1 | 111,891 | 11,651 |
| 0/2 | 199,596 | 119,439 |
| 1/1 | 14,240 | 5,303 |
| 1/2 | 5,700 | 729 |
| 2/2 | 2,485 | 171 |

Only 0/1 at H=2 reaches the second completed rectangle: 16 assignments, eight distinct literal 35-site graphs, all failing exact spectral positivity. Thus there is no additional exterior census or floating solver involved. The enumeration covers h(p),h(x) in 0,…,4, hence all heights H up to eight in this addendum.

An independent useful upper check on truly paired heights is H≤5 (H≤4 if a,b>0). Choose an endpoint with a positive edge; its Q-gates are both clean, so each gate's height is at most one, and the other endpoint cleans at least one gate. Their combined heights are at most one (zero if both fields have a positive edge). The other eleven common negatives have base contribution 22, and the five full height profiles have at most three units of excess over height two in the whole graph. Since the two positive roots themselves consume at least max(0,H−4) of these units, 20+H≤23+3−max(0,H−4), with 23 replaced by 22 if both endpoints have an edge.

In particular in the no-228 fourth-branch subcase where every genuine 020 is known to have independent shores, an actual same-key tight 020 difference now requires at least **three common positive sites**; in the H1 program and this addendum, no different designated clean gates were excluded. No absolute global 020 population bound or full rank exclusion is claimed.