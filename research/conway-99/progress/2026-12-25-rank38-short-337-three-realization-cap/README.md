# Three-realization ceiling on a positive pair and a true exchange-15 line

Zhang, Yongxian.

In a hypothetical Conway graph assume no signed-unit 018, 026, 228 or 230. Fix an actual 337 positive pair p,q and an actual unoriented neutral signed-unit difference line f of norm 30. Then **at most three unordered pairs of genuine 337s with positive pair p,q realize this exact difference line**. For actual difference norms 32,34,36 the corresponding bound is **one**. These statements are rank-free and do not require the absence of 016 or 121. They apply to the seven-color rank-38 face. Neither the number of different physical positive pairs using f nor the number of true lines with these norms is assumed small.

## The exact variable sets

Orient f and each realization as b_i,b_i+f. Since no true 026 exists, the two common neighbors of p,q are negative in every field. Each 12-site private neighbor deck of p or q contains eight negatives, and the far 71-site deck contains seventeen. See the [fixed-pair transport](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-337-long-difference-packing/README.md). For r=||f||²/2 let h_p,h_q be the numbers of neighbors in either sign shore of f at p,q. Each realization has prescribed values on these f shores. On the remaining private decks of sizes 12-2h_j record the OMITTED common negatives: their counts are c_j=4-h_j for j=p,q. In the residual far deck record the INCLUDED common negatives, numbering 17-r+h_p+h_q. The resulting variable set of 25-r tokens specifies b_i. Write P_i for its near/private tokens, V_i for its far tokens, and y_i=1_(P_i)-1_(V_i). Differences b_i-b_j=y_i-y_j, so (A+4I)y_i is independent of i.

For two distinct realizations their variable-set exchange is at most 25-r. It cannot be smaller than seven by the neutral minimum. Exchange seven would form a [parallel Fano rectangle](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-337-fano-rectangle-width.md) with the fixed f. The supports of the two differences are genuinely disjoint: every variable token lies OFF the support of f. Its rectangle width r>=15 exceeds the bound thirteen. Exchange eight forces a genuine 230 by the [symmetric midpoint](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-conway-337-common-pair-midpoint/README.md); exchange nine itself gives a true 018. This proves the one-realization bounds r=16,17,18 and shows any two realizations at r=15 must exchange exactly ten. Their ten-token sets are therefore disjoint.

Each such difference y_i-y_j is a true 020 with two independent sign shores. Otherwise an adjacent pair x,y in one of its shores, oriented positive, gives (y_i-y_j)-d_x-d_y of absolute charge two and squared norm 20+36-28=28, which must be a genuine 228 by the [short-shell theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/short-shell-moments.md). In particular every P_i and V_i is itself independent, and there are no edges P_i--V_j when i differs from j.

## The common integer field excludes four

Suppose four disjoint token sets exist. Each of P_i has c=c_p+c_q sites, of which c_p lie near p and c_q near q. The overall available number per wing is 12-2h_j=4+2c_j, so 4c_j<=4+2c_j, i.e. c_j<=2, c<=4. Set z=10-c=|V_i| and s=c-z=2c-10. The integer vector Z=(A+4I)y_i does not depend on i.

For x in P_i, its value in Z computed via its own group is 4-deg(x,V_i); via any other group it is deg(x,P_j). These latter degrees are identical for all three j distinct from i. Their sum is at most three: if x is private to p it sees at most one other neighbor of p (the neighbors of p form a matching) and at most two neighbors of q (x and q are nonadjacent and have two common neighbors), and conversely in the other wing. Hence Z_x=0 or 1. In group i let a_i be the number with Z_x=1. The edges between P_i and P_j count as a_i from one side and a_j from the other; write their common value as a. Thus the number of P_i--V_i edges is 4c-a. At v in V_i, Z_v=deg(v,P_i)-4=-deg(v,V_j) for j distinct from i. The nonnegative integers -Z_v on V_i sum to L=4z-(4c-a)=40-8c+a.

Since A²=12I-A+2J, (A+4I)²=28I+7A+2J. Using the disjoint independent P_i,V_i and their within-group edges, we get
```
    sum Z = 18s,      ||Z||²=280-56c+14a+2s².
```
Each P_i contributes sum and squared sum a. Each V_i contributes sum -L and square at least Q_z(L), the minimal square sum of z integers of total L, obtained by equalizing them. The roots p,q are outside these 40 sites and have values c_p,c_q. The other 57 sites therefore have sum 18s-4(a-L)-c=3c-20, and their squared sum is at least 20-3c. Altogether
```
 280-56c+14a+2s²  >=  4(a+Q_z(L))+c_p²+c_q²+20-3c.
```
For 0<=c_p<=c_q<=2 and 0<=a<=c, the largest possible left-minus-right in each wing-size class is respectively
```
   (0,0) -180; (0,1) -130; (0,2) -66; (1,1) -64; (1,2) -24; (2,2) 0.
```
At (2,2) the difference is exactly -2a. The sole formal equality has a=0,c=4,z=6. All four private sites in each group then see four of its six far sites. The two private members of that group in the same wing would share at least two far neighbors and their common root, exceeding the allowed two common neighbors. This final contradiction proves the cap of three. It does not assert existence of a three-record fiber.
