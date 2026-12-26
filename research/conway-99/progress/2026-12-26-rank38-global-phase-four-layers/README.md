# Four exclusions from the global native-shell phase

Author: Zhang, Yongxian.

Scope: rank 38, fourth branch (no true 018 or 026), no true 125; both remaining supports are included. The H=0 theorem ceae8f6324428911b5020e01a2813294abbaddca already applies. We exclude whole layers N=1,D=356; N=2,D=365; N=3,D=375; and the N=4,D=388,L=2 endpoint. Combined with b0d1b5c4e1aa2724d4c93a58b8837c08cc5065bd, the first three imply D≥357,366,376 respectively whenever N=1,2,3. For N=0 its existing D≥347 is not raised here.

Definitions: N genuine native 123; D unoriented physical 016; L unoriented Fanos; E the number of native 123 with a positive edge, always even by positive-edge reflection; J total number of native 123 negative edges with positive cap. Set W=T1+++ +2T2+++ of **raw native** 028, with orientation, and w=W−264N−20J. U counts all genuine 123; C=C028/2 includes nonunit directions. All integrality statements concern physical counts, not solver variables.

## Improved physical price for every E

We prove w≥−112E. An independent-positive native Y contributes 264+20J_Y, counting the six distinct forward fields Y−d_p and their opposites exactly as in cec19605963b92fbc6abfbe9f6e7237a877e1806. For a positive-edge Y, name its edge ab, its four other positives A, and the four negatives B that touch neither a nor b. The cap c of ab is negative by the universal true-123 cap theorem 446e906de99d3f7eec224fcd16db705dfa65e3bd. There are two disjoint negative edges. Put t=number of their endpoints in B and γ=1 if c is an endpoint. Besides the cap and B there are twelve wing negatives adjacent to exactly one of a,b: each endpoint sees 7 negatives and the cap is shared. An ordinary negative sees two positives, a negative-edge endpoint sees three.

Let z be the sum over pairs in A of their number of zero common neighbors. These six independent pairs have 12 common-neighbor incidences. The four vertices in B contribute 4+2t, c contributes zero, and the twelve wing negatives contribute 4−t−γ, one incidence per wing endpoint. No positive sees two members of A. Thus z=4−t+γ.

Write x for the number of negative edges capped by a or b, y for the number capped in A (so J_Y=x+y), and K for the number of positively capped negative edges whose unique missed positive is in A. Indeed, its endpoints each see three positives, share exactly its positive cap and miss exactly one of the six. The forward price of cec19605 with j=1 is 164+3z+8J_Y+3y. For each missed point p∈A the reverse −(Y−d_p) has only a positive double, and has eleven positive singles (all negatives of Y not adjacent to p); each negative edge among them contributes nine to W. This gives 9K more. All reverse fields here have no negative double and hence are disjoint from *all* forward images; the positive double recovers p and then Y uniquely, so the accounting is simultaneous over all native fields.

Subtract 264+20J_Y. The lower bound is −88+3γ−3t−12x−9y+9K. Its negative charge is ≤24, by summing over the TWO negative edges:
* For an end-capped edge (counted by x), neither endpoint is in B; it costs at most 12.
* For an A-capped edge not counted in K, its unique missed positive is a or b. At least one endpoint sees the other of a,b. Thus this edge has at most one B endpoint and costs at most 9+3=12.
* For an A-capped edge counted in K, the +9 and −9 cancel; for a nonpositively capped edge both are absent. In either case its B endpoints cost at most 6.

Consequently w≥−112E on all supports, without excluding one of the two possible negative cap types by assumption; the positive-edge cap sign is a theorem. E=0 recovers w≥0.

## Fifteen global signed prices and an integer-only scan

The verifier replays the 15 rational certificates of 6e7715567ada2abcb4dceca758ce444047193464 on the full 221 original coordinates. Instead of imposing N=4,D=387,L=4 or E=0, all case-defining rows, including rawC, saturated, noI, noQ, noH, t1 and physicalW, are explicitly retained as arbitrary signed affine terms. The N=4-specific fourFields inequality is forbidden. The 79 ordinary triple identities include both true positive-edge types. To allow general E in the 56 native identities, the verifier independently rebuilds all four graph-triple shapes and their 256 charged signatures for each real native 123 positive-edge/negative-cap profile (six positives, seventeen negatives; two negative edges if E=1). It verifies the explicit coefficients of N,E,J,1 on all 56 columns against the common 79-row normalization, rather than reusing an E=0 formula where native positive edges can occur.

We use the published three global affine shelves of 29458ff86f9479e321dec888b2e9788fd233feed, the whole G228 shelf b0d1b5c4e1aa2724d4c93a58b8837c08cc5065bd, and arithmetic phase e96d0a294674a851b604cabcc5158392cfa83574. For all N tested, L≤9 by ba3f1d2905ecd641b9358cf27555ebbf79dfe4ee; when L=9, G228≥16 by the complete nine-root ledger (546cd4709999add46fa1e7688df8dbf2ffce3453 and e4d5c6681c67476530941cb9ad4f59f7ca11a138). The scan uses U≥N, g≤2772 even and C integral; its U upper limit follows from the positive 82/207 coefficient of U in the published g price, not a search cutoff.

After ensuring integer I,Q,h are in the bounds furnished by the five initial prices, write v=G228, b=G226, e=G020/2, z=G333 and c=21+14L+36D+35g+21h+35U. The centered phase forms t1,t4 are as in the parent; for the actual c they are integers. Lifts of the parent prices bound t1, then t4 and e−v. Knowing these and v recovers
`z=4t1−t4+(e−v)−v+floor(4(c mod 49)/49)` and `b=49t1+17e−8z−23v+(c mod49)`.
We keep only nonnegative physical b,e,z,v. This is an exact finite nested integer interval proof; no floating point or MILP is called. For N=1,D=356 there are 4 coarse shell triples, all at E=0,L=8; for N=2,D=365 there is 1 at E=2,L=8; for N=3,D=375 there are 7 at E=2,L=8. None survives the lifted cuts.

For N=4,D=388,L=2 we use E=0 and the previously proved four dark native fields; the marked-wedge bound 9ae751fd4fc6389878bcca4170d5c4b60788c5ea is included (its payer minimum here is zero). Of 15 coarse triples, exactly (U,g,C)=(4,2772,358) and (5,2772,358) survive the scalar test. Two further original-221 prices give 30033/5201 ≤ C339−231 ≤ 53554/8967, strictly between 5 and 6. This eliminates this entire endpoint, not D=388 as a whole.

Replay standard Python: `python verify.py PHASE387 RAW FOURTHSTRONG H0 NINE N4SIX ORD79 NAT56`. PHASE387 supplies certificates.b64.json from 6e771556; other directory arguments match its reproduction command. extra.json contains the two new 221-coordinate certificates.