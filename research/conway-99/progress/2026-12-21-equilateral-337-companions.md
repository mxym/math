# Binary and ternary same-pair companions for 337 fields

Zhang, Yongxian

Write D_s=(3I−A)e_s. Work in any candidate SRG(99,14,1,2); the companion identities need no rank. A charge-a field b satisfies (A+4I)b=−2a·1 and sum b=−11a. For signed unit 337 fields sharing positive nonadjacent p,q put d=D_p+D_q and let r_ij=35−|N_i∩N_j|. The Gram quantities are b_i·b_i=37, b_i·b_j=37−r_ij, b_i·d=26, d·d=50, d·1=−22. Thus:

* G_ij=b_i+b_j−d has **charge 4, norm 94−2r_ij**.
* F=d−b_1−b_2−b_3−1 has **charge 2, norm 172−2(r_12+r_13+r_23)**.

Both are actual integral fields. If the inputs are eligible in a *single* maximal extension, so are the corresponding outputs. Pairwise noncoeligible inputs, for instance the equilateral exceptional triples below, do not guarantee any single extension containing them.

## Literal cells when 026 is absent

Both common neighbors C of p,q are then negative in every field. Excluding the roots and C, the 24 private neighbors Y (one positive contact each) and 71 far vertices Z (no positive contact) contain respectively 16 and 17 negatives per field. Let k be the number of input negative sets containing the site (two sets for G and three for F). On the fixed roots G=F=−1 and on C both outputs are zero. On Y, G=1−k and F=k−2; on Z, G=−k and F=k−1.

For the three-field construction, the complete 8-cell table follows. Pair order is 12,13,23; singletons are written in the usual indicator notation.
```
membership     F at a private neighbor       F at a far site
000                    −2                         −1
001                    −1                          0
010                    −1                          0
100                    −1                          0
011                     0                         +1
101                     0                         +1
110                     0                         +1
111                    +1                         +2
```
Thus, for the binary 454 at r=20, its +1 sites are **common private zeros** of both inputs and −2 sites are their **common far negatives**, with their total exactly five. For the ternary 252 when every r=20, its +2 sites are precisely the **common far negatives of all three inputs**. Its −2 sites are common *private zeros*, not common negatives. The shared negative C are zeros of F, and the private shared negatives are its +1 singles. The equilateral r=20 phenomenon is forced in a ten-member same-positive-pair family whose pairs are all not jointly eligible; it is not known to follow merely from the existence of eleven fields on one pair.

## At most three common far negatives, with a genuine 125 at equality

Write T for k common far negatives in such an equilateral r=20 triple. For f=F−Σ_{x∈T}D_x,
```
charge(f)=2−k,       norm(f)=52−13k+2k(k−1)−14e(T).
```
Here F_x=2, D_x·F=7F_x+2a=18 and D_x·D_y=2−7[x~y] for x≠y. For k=4 the norm is 24−14e(T): if e=0 this is the excluded charge-two/cost-24 shell; otherwise even the elementary bound on the norm, ≥11|a|=22, fails. Thus **k≤3**. For k=3, the norm is 25−14e. Nonzero e is impossible since charge of absolute value one has no cost below 21. Hence all three sites are independent, and −f has positive charge one and norm 25. On each of these three stations −f=+1, and on the two roots −f=+1 since T misses both roots and F_p=F_q=−1. The five marked positives are pairwise independent.

For clarity the latter is a **true** unit125, not merely a raw cost-25 vector. A value ≤−2 is impossible, since adding its station would produce charge two, cost at most 24, with 24 itself absent (and lower value at most 10 for entry <−2). For entry −2 the cost is precisely 24. [For charge two, cost 22 can occur, but is not a possible output in this arithmetic progression.] For an entry ≥3, subtracting its station yields neutral cost ≤2, impossible (the cost is exactly 2 at +3 and negative beyond). No two +2 sites can occur: subtracting both stations produces charge −1 with cost 25+50−2(16+16)−14e=11−14e<21. If one +2 occurs, the remaining 21 sites of squared norm must all be ±1 and have signed sum −13, leaving four +1 sites only; we already have five distinct +1 singles. Thus all sites are units. In particular **if 125 is absent the triple intersection on far sites has size at most two**.

For two adjacent common far sites x,y, f=F−D_x−D_y is neutral of norm 30−14=16. As above any |f_z|≥2 can be canceled by one station to give charge of absolute value one and cost ≤11, impossible. It is therefore a **true 016**, with both common positive roots of the original 337s in its *negative* shore, since F_p=F_q=−1 and x,y are far. In particular if 016 is absent, every common far pair is nonadjacent.

A modest binary restriction in the same equilateral branch: for k common far negatives of any one input pair, write G_ij+ΣD_x+1. This has charge k−5 and cost 65−11k+2k(k−1)−14e(T). At k=3 and k=4, two edges violate respectively the charge-two or charge-one minimum. At k=5, any two distinct edges would already lie on a three- or four-subset. Thus the common far part of a distance-20 *pair* has at most one internal edge. This does not directly bound its number of vertices below five.

## Endpoint exchanges and limitations

At r=25 the binary companion is a true 444, i.e. minus the indicator of 44 sites: its cost 44 equals the absolute signed sum and x²≥−x for every integer. At an equilateral r=25 triple, the ternary field has norm 22, also exactly the absolute signed sum; thus F is minus the indicator of a Hoffman 22-coclique containing p,q. The field equation gives four neighbors in the coclique at every exterior vertex, and zero at every member.


This does not rule out the equilateral distance-20 case with at most two common far negatives. See the [ten-field theorem](2026-12-21-rank38-ten-337-differences/README.md) for the separate conditions that force equilateral triples.
