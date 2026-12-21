# The extreme 12-fiber triangle shares one native line

Zhang, Yongxian

Use the norm-5 rank38 modular compatibility graph and the exact 651-vertex replay in the ten-line bound. Every set of nine pairwise **non**-coeligible norm-5 lines has exactly one tenth norm-5 line non-coeligible with all nine. To verify, use [Witt normalization](../2026-12-21-rank38-ten-noncoeligible-337.md) of its first two lines exactly as in the ten-line theorem. In the stable 651-vertex graph, enumerate every seven-clique and count common neighbors. There are 3,528,000 such cliques and every count is one.

Run the standalone `verify.py` using Python's standard library. Its search stage is:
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
## Further sparse patterns and line orientation

If a subfamily of twelve has exactly two coeligible edges, they must be disjoint, because two incident edges would leave an independent 11-set. For either edge choose one endpoint of the other and all eight isolates. These nine non-coeligible lines are compatible-not-joint with both ends of the first edge, so the two ends occupy the same line by unique completion. The two doublings are on distinct lines (otherwise their four vertices would be mutually coeligible).

In the extreme coeligible triangle all three native vectors are on one line, with possible signs. Same-sign exchanges belong to {7,14,21}; opposite-sign exchanges belong to {10,17,24}. This is from 26−r≡±5 and the usual 7≤r≤25. The physical vertex signs are not projective normalization signs. Their product on the three edges is positive, and at least one of the three edges is same-sign. Absence 020 removes exchange ten; absence 121 removes exchange seven by its exact Fano midpoint transfer.

If the twelve-member family is considered with the hypothesis that there are no two disjoint coeligible pairs at this positive pair, and two of the three fields exchange seven, then the third must be equidistant from them (otherwise a fourth same-line field gives the disjoint pairs). Indeed the two endpoint residual vectors have the same native sign; differences to the third agree modulo seven, and the exchange metric says the distances differ by at most seven. An unequal pair therefore differs by seven. The third negative support then contains all seven sites of one exclusive Fano sign shore, and none of the other, because this is the only way to attain the extremal difference in its two support intersections. Swapping these two shores in the third field adds or subtracts the Fano difference, keeps all entries unit, preserves the positive pair and gives a distinct fourth field. Its native line is unchanged because the Fano difference was native-zero. If the third is equidistant at r=7 from both, the two distinct Fano differences have dot product seven, contradicting the global Fano difference dot cap of four. Thus the possible equal distances are 14,21 if the third sign is the same, and 10,17,24 otherwise.

### Refined Fano midpoint restriction

For a co-positive exchange-seven pair let S,R be its Fano shores, Z the fifteen exterior zero-height sites of their difference, I=S∪Z, I'=R∪Z, and v=b_1+1_I=b_2+1_I' the true 121 midpoint. For an equidistant third b_3 on the same native line, let r be its equal distance and n=|N_3∩I|=|N_3∩I'|. The old common positives p,q are outside I,I' and each has one contact to each Fano shore. Then g=b_3−v has charge two and norm 2r−16+2n. Its native residue is zero when b_3 has the same sign, and minus twice the midpoint residue (of square 5) when opposite. As the norm of its corrected version is its raw cost minus 44/9, this gives n≡5 mod7 in every case. The charge-one field b_3+1_I has cost 59−2n≥21, hence n≤19.

Without unit 026, the endpoint n=19 is impossible. Then both b_3+1_I and b_3+1_I' are true 121s. Write k=|N_3∩S|=|N_3∩R| and z=|N_3∩Z|=19−k; hence k≥4. In the first 121, the k negative sites in R have exactly two positive neighbors each. Their positive neighbors lie among p,q, the unselected sites of Z (which miss both Fano shores), and A=S\N_3. Thus 2k≤2+4(7−k) forces k≤5. If k=5, equality forces both sites of A to miss both sites of B=R\N_3, impossible since two Fano points have only one common nonneighbor on the other shore.

If k=4, all fifteen Z are selected negatively by b_3. The positive sites of the two 121s are respectively {p,q}∪A and {p,q}∪B, with A,B independent and p,q nonadjacent. The single positive edge in each is precisely one total p/q incidence into A and into B respectively. Hence there is one total p/q incidence into each of N_3∩S and N_3∩R. Counting the needed 8 positive incidences at the four first-121 negatives in R gives seven A-to-(N_3∩R) edges; similarly there are seven B-to-(N_3∩S) edges. Since A has total 12 Fano incidences, e(A,B)=5, and so e(N_3∩S,N_3∩R)=28−7−7−5=9. The four old 337 negatives on each respective side have total negative degree 8+1=9, hence no other old-negative neighbors. Their eight-site union is a union of whole negative components with only two total incidences to p,q. This contradicts the established theorem that each whole negative component touches each positive at least twice under no026.

Thus in the no-026 branch n∈{5,12}. With same sign and r14, n5 would make g a genuine 222 meeting I and I' in eight sites (differences b_3−b_i have norm 28). All three cocliques are eligible in a common extension because the two 337 endpoints and b_3 share a native line and all constructions are translations. This contradicts the existing eligible Fano-coclique theorem: any nonendpoint eligible 222 meets each eligible Fano endpoint in one site. Therefore r14 here forces n12. With opposite sign at r10, n5 is below the charge-two norm floor, so again n12. At opposite r17,n5 the field g has norm28, hence is unit228, its positives lying entirely in the independent negative shore of v. These are genuine restrictions on the Fano-edge subcase; they do not exclude all same-line triangles or force an r7 edge.

The contact claim above has a short independent count (also the [distance-seven coclique argument](../2026-12-21-337-fano-switch-fibres.md)): each pair of S points has both of its common neighbors in the seven R blocks, so an outside vertex of I∪I′ has at most one S neighbor. The 70 outsiders receive precisely 7·14−28=70 S incidences, since none go to Z. Hence each outsider, in particular p and q, sees S exactly once, and symmetrically R. In the n=19 argument the only place no026 is needed is the previously established negative-component contact theorem.

At opposite equal distance r10, the surviving n12 also gives norm28, hence the same independent-positive unit228 conclusion as opposite r17,n5.
