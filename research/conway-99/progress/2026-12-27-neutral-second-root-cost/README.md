# A second repeat root costs at least 30 in the actual difference field

Zhang, Yongxian

**All ranks; all strictly eligible neutral sources of the [seven-family slot ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2).** Let an actual rooted neutral ticket at p use founder f and extra g. Put u=f−g, W=(3I−A)e_p−f−g. If W has any other issuing root q, then:

| Relation | Positive mass of u | Squared norm of u |
|---|---:|---:|
| p adjacent to q | at least 15 | at least 30 |
| p nonadjacent to q | at least 16 | at least 32 |

The second receipt need not have the same source families as the first. In particular a ticket with difference square at most 28 determines the unique root of its W, and one with difference square at most 30 can have no nonadjacent second root. This does not assume that u is itself signed-unit, nor that 018, 026 or 337 is absent.

**Shell capacities.** With the previous notation for rooted tickets R_c and actual distinct W fields H_c, let k(c)=4 at c≤67, k(69)=2, k(c)=1 at c≥71 (odd c=45,…,85). Then R_c≤k(c)H_c, and for c≥71 in fact R_c=H_c. If no 337 is present, also R_69=H_69. The 337 records themselves are not neutral inputs to these caps. In rank 38, if U is 15304 unconditionally or 79877 in the absence of 018, then

    B + 4Σ_{c≤67}H_c + 2H_69 + Σ_{c≥71}H_c ≥ U.

The older necessary price 44516−10N (N the unoriented 018 count) may likewise be substituted for U. In the [charge-three/four inventory price](https://github.com/mxym/math/commit/7db931ce74bd2e1a120bc4089f923abb3c5b5cb1), the joint upper at each cost is the **minimum**, not the sum, of k(c)H_c, floor(α3(c)V_(c+2)/4) and α4(c)Y_(c+9). These are not numerical shell supplies or a nonexistence theorem.

## Local proof

At p the fields f,g agree on the whole closed neighborhood N[p]. At a second root q the field W has only unit entries on its whole closed neighborhood; away from N[p] it is −f−g. Since f,g are signed-unit, W odd outside N[p] implies exactly one source is present, so u there is ±1. Any q≠p has exactly **twelve** neighbors outside N[p]: for adjacent p,q the other two are p and the unique common neighbor, and for nonadjacent p,q they are the two common neighbors. Thus the twelve u values there are ±1 and the other two in N(q) are zero. The graph induced by N(q) is a matching of seven edges, by λ=1. Every vertex outside N[q] can see at most two members of N(q), by μ=2. The equal positive and absolute negative total masses of the neutral integer field u are denoted M; ||u||²≥2M. We use Au=−4u pointwise, with all masses counted including multiplicities.

*Adjacent q.* Here u(q)=0, so exactly six of the twelve are positive and six negative. The six positive sites each need at least four adjacent negative mass. Inside N(q) they can collect at most six units from the matching; outside N[q] they can collect at most 2(M−6) by the common-neighbor bound. Thus 24≤6+2(M−6), proving M≥15.

*Nonadjacent q.* Globally change the sign of u if necessary so u(q)=1. Now eight sites in N(q) are negative and four positive. Of the eight negative sites at most four are matched to a positive and at most two to a zero: at least two have a negative mate. The eight sites therefore require at least 8·4+2=34 incidences of positive mass. The root q supplies 8, the four positive sites of N(q) supply at most 4, and external positive mass supplies at most 2(M−5). This gives 34≤8+4+2(M−5), hence M≥16.

Finally, ||u||²=2(||f||²+||g||²)−c−5≤99−c, since each source has square at most 26. At c≥71 there is no second root. At c=69 every two issuing roots would have to be adjacent, by applying the second bound to either receipt. Three mutually adjacent issuing roots are impossible: the four positive neighbors of any root in W are independent. By the [seven-family adjacent-root argument](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), 337 absence precludes adjacent roots as well. Combine with the [all-cost four-root bound](https://github.com/mxym/math/commit/0edfc4a599a4bd412efa31153597403b863e20e9) below cost 69. At one root the fixed founder makes each W unique, so these root caps indeed count tickets.

Run `python3 -IB verify.py` to independently exhaust the local sign profiles on the matching, including both possible zero placements. The program checks necessity and sharpness in the relaxed matching inequalities only. It does not assert that an equality configuration extends to a graph.
