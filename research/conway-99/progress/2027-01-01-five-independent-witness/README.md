# An independent quintet with a missed opposite site owns its unique 018 completion

Zhang, Yongxian

Let U be five independent vertices of an SRG(99,14,1,2). Count oriented true 018 fields n for which U is in the positive shore and **some** negative vertex w sees none of U. If even one such n exists, **it is the only 018 line having U on one shore**, even among lines not required to have an opposite witness. The negative witness need not be fixed in advance. There is no station-rank or absent-shell assumption.

For an individual n the four positives K outside U are precisely the positive neighbours of w. A second negative vertex cannot share all four neighbours with w. In fact each of the other eight negatives is adjacent to at most two elements of K, hence to between two and four elements of U. Write q(v) for the number of neighbours of v in U. On these eight negatives the sum of q is 20, by looking at the four negative neighbours of each member of U. Globally q is at most four: exterior sites of a true 018 see at most three positives, positives see none, and negatives see four. There cannot be two points with q=4, since their 4-subsets of U would have at least three points in common. All q=4 points must therefore be selected negatives. All q=3 points not in the negative shore must be exterior triple-height points, of which there is at most one. These are the rank-free [018 support and height bounds](../2026-12-25-all-rank-018-slot-and-support/).

The eight negatives are accordingly either four q=2 and four q=3, or five q=2, two q=3 and one q=4. The pair budget over the full graph is Σ binom(q,2)=2 binom(5,2)=20. Write A for these eight negatives. The full cases are:
~~~
    global (q=4,3,2)       selected on A       largest q-sum on nine sites with ≤3 from A (upper bound)
        (0,4,8)                (0,4,4)                      19
        (0,5,5)                (0,4,4)                      18
        (1,2,8)                (1,2,5)                      19
        (1,3,5)                (1,2,5)                      18
~~~
For the last column, take the three highest degrees in A and the six highest outside A. This bounds all choices of at most three from A: every possibility outside A other than its at most one exceptional q=3 has degree at most two, and at least three sites of A have degree at least three. Allow as many q=1 sites as needed. Thus for example the first upper bound is 9+8+2 and the third is 10+6+3.

Suppose m is a different 018 with U positive. Its nine negatives require q-sum 20, so at least four belong to A. The [actual 018 support intersection theorem](../2026-12-25-all-rank-018-slot-and-support/) applies to the five positive and four negative coincidences: the angle must be +10, with exactly five common positives and five common negatives and no contacts of opposite sign. Thus f=n−m is an ordinary 016. If w is a common negative, it lies outside f and sees the four elements of K, all positive in f. This is impossible even directly: those four issue 16 incidences to the eight negative sites of f, accounting for at least eight same-shore common-neighbour pairs there, but after the exterior common neighbour w there are only six available. Since there are no opposite-sign contacts, the only other possibility is that w is private to n. In the signed splitting f=n+(−m), n contributes precisely four positive and four negative sites on the native board of f. Its four positive sites are exactly K. One of its four negative sites is w, seeing all four of K. Each of the other three sees at most two of K by its common-neighbour bound against w. The crossing size for this summand is at most 4+3·2=10. The [complete unrooted angle-ten theorem](../2026-12-24-018-angle10-low-crossing-excluded/) requires crossing 11 or 12 for *every* actual split, irrespective of palette or rank. Contradiction.

**Hoffman trace injection.** For any physical Hoffman 22-set C with an 018 trace of five positive and one negative point, no other 018 can have even the same five positive points, regardless of its trace elsewhere. In fact this statement holds for any independent C, since only the six specified points are needed.

**One minority blind point.** Suppose a Fano has exactly four positive and one negative 018 point on its blind fifteen-set W. The [signed Fano incidence argument](../2027-01-01-fano018-balanced-six-inventory/) forces exactly one positive point p in its fourteen-site support and no negative there: the signed support sum there is one, and the negative w in W needs four bright positive neighbours. Specify the four positive blind points T and p, but not w. The independent five-set U=T∪{p} is an exclusive label for the 018, even compared with lines of other Fano-contact types.

For a given signed 018, the nine choices of w on its negative shore give nine distinct sets U (two choices cannot share all four other positive neighbours); considering both orientations gives eighteen. Each of these actual independent quintets occurs on just one ordinary shore in the entire graph. This proves the existence of **18N distinct and exclusively owned quintets** for N unoriented 018 lines; it does not count eighteen different Fano contacts.

    python3 -IB verify.py
