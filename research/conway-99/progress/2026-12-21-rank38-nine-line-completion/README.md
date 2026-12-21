# The extreme 12-fiber triangle shares one native line

Zhang, Yongxian

Use the norm-5 rank38 modular compatibility graph and the exact 651-vertex replay in the ten-line bound. Every set of nine pairwise **non**-coeligible norm-5 lines has exactly one tenth norm-5 line non-coeligible with all nine. To verify, use [Witt normalization](../2026-12-21-rank38-ten-noncoeligible-337.md) of its first two lines exactly as in the ten-line theorem. In the stable 651-vertex graph, enumerate every seven-clique and count common neighbors. There are 3,528,000 such cliques and every count is one.

Run the standalone `verify.py` in this directory (Python standard library). It replaces the maximal-clique search, after the same pinned compatibility matrix is built and reordered, with:
```python
counts=Counter()
full=(1<<len(A))-1
def visit(path,P):
    if len(path)==7:
        common=full
        for i in path: common &= A[i]
        counts[common.bit_count()] += 1
        return
    Q=[];C=[];Z=P;k=0
    while Z:
        R=Z;k+=1
        while R:
            bit=R&-R;i=bit.bit_length()-1
            Q.append(i);C.append(k)
            Z^=bit; R&=~(bit|A[i])
    for i,k in zip(reversed(Q),reversed(C)):
        if len(path)+k<7: return
        visit(path+[i],P&A[i]); P^=1<<i
visit([],full)
assert counts=={1:3528000}
```

For twelve actual 337 fields sharing one positive pair, connect two if they are jointly eligible in at least one maximal extension. If this graph has no disjoint edges, then it is either a star plus isolates or a triangle plus isolates, since all its edges intersect one another. The star case would have 11 independent vertices, contradicting the ten-line non-coeligibility bound. In the remaining case the nine isolated fields have nine distinct pairwise non-coeligible native lines; each of the three triangle fields must complete those lines. Unique completion shows that the three fields therefore have the **same native line**. Consequently all three are jointly eligible together in every extension perpendicular to the line, although a general triangle in the joint-eligibility graph need not have a common extension. This is a finite necessary geometry result, not an exclusion of a twelve-member same-positive family.

## Largest numerical exchanges within a pairwise-joint triangle

Independently of the preceding special triangle alternative, let b_i (i=1,2,3) be same-positive fields, and r_ij the exchanges. Write B=Σb_i, R=Σ r_ij, and X=d_p+d_q. The field F=B−X+1 has charge −2 and norm 172−2R, from B²=333−2R, X²=50, B·X=78 and the coordinate sum −77 before adding 1. This arithmetic is rank-free when p,q are nonadjacent. If the three pairs are coeligible somewhere at rank38, no exchange can be 25: this is class r=4 mod7, non-coeligible by the native table. The absolute upper bound is therefore R≤72. At R=72 (24,24,24) or R=71 (24,24,23) the negation of F is a genuine unit228 or 230 respectively by the standard low charge-two unit lemma, with no common-extension assumption.

Assume no unit026 and R=72. For each pair the clean near-deck overlap excess plus far overlap equals one. The resulting 228, −F, has three positives: each common negative of a pair on the far sites (none can be common to all three since that would be a double), and each near-exclusive site negative in all three. A far-made positive x is the unique far common negative of its pair, so their g=b_i+b_j−X is a charge-four norm46 field with one −2 at x and no + entries. Its adjacency sum at x is zero, implying that x misses every other g-negative. All the other positives of −F are g-negative: a far point shared by either other pair is old negative in at least one of the chosen pair, and a near point chosen in all three is old negative in both, giving g=−1 there. Thus every far-made positive is isolated in the positive graph of −F. In particular, three far overlaps produce a unit228 with independent positives. No claim is made that the census forces R=71 or 72.

**Exactly two coeligible edges.** If a twelve-field family has exactly two such edges, they must be disjoint; otherwise deleting their common endpoint would leave eleven mutually non-coeligible fields. For either edge, the eight isolates and one endpoint of the other edge are nine distinct pairwise non-coeligible lines. Its two endpoints both complete these same nine lines, so each edge joins two fields on one native line. The two resulting lines are distinct (otherwise all four fields would be pairwise coeligible).
