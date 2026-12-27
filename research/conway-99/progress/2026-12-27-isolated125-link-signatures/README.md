# Isolated positive 125 root signatures: three-field distance and real edge charges

Zhang, Yongxian

At an isolated positive p of a genuine 125, the link N(p) consists of seven matched pairs, with six negative tips C and eight zero tips. Let j=0,1,2,3 count the pairs fully selected in C. Fix p and the entire six-tip selection C. Distances below are squared. Results are independent of rank or palette.

**Three-source budget.** For three distinct fields with that signature, let L be the sum of their three pair distances. Then:

| j | upper bound on L | simultaneous remote constraint |
|---|---:|---|
| 0 | 118 | At 118,116,114, at least 6,3,1 original dirty-edge receipts respectively (see below). |
| 1 | 102 | At 102 at least two dirty-edge receipts. |
| 2 | 88 | No three all at 30 or more. |
| 3 | 72 | No three all at 26 or more. |

In particular, even the j=0 capless signatures cannot support three mutually far (distance ≥40) fields. If at j=0 all three have no dirty-edge receipt then L≤112, so one pair has distance ≤36. At j=0 there are exactly 448 signatures per positive root and 44,352 graph-wide; at most 3g of the graph-wide signatures can realize the top total 118, where g is the actual 121 population. That bound counts *signatures*, not the number of triples. These are not upper bounds on the total number of 125s or on the number of fields in a signature.

**Station transfer.** Let S be the sum of n fields in the signature, D_C=Σᵥ∈C dᵥ with dᵥ=(3I−A)eᵥ, and put F=S+D_C+d_p+1. Write c for charge in AX=−4X−2c1. The fixed multiplier set K=C∪{p} has size 7 and 6+j internal edges. Each source satisfies Y(K)=−5, dᵥ·Y=7Y(v)+2. Thus

    charge(F) = n−2,     ||F||² = 25n²−64n+106−14j−L.

At n=3 its root value is +1 and its negative link tips are exactly C′, the mates of the six tips in C; every other link value is zero. The charge-one floor 21 implies L≤118−14j. A true 121 has an independent negative shore, so j>0 precludes equality and gives L≤116−14j by parity. At j=3 the following exterior bound gives L≤72 directly without requiring any further shell classification.

At j=3, let sᵢⱼ be the sum of Y values on the exterior vertex uniquely labelled by the unordered pair of nonmate link tips i,j. The uniqueness follows from λ=1 within each mate pair and μ=2 otherwise. At each of the 6 negative tips the sum of the exterior labels involving it is 2n; at each of the 8 zero tips it is −3n. In the integer inequality s²≥(wᵢ+wⱼ)s+min_z[z²−(wᵢ+wⱼ)z] take w=3/2 on negative tips and −3/2 on zero tips. For n=3 this gives Σ s²≥90, so L≤25·9−7·9−90=72. The 15 fixed named coordinates have aggregate squared norm 7n². For n=2, j=2 the transfer F is neutral but nonzero (at either singly selected negative tip F=+1), yielding d≤36 by the neutral floor 14. At j=3 the same transfer gives d≤22 or 36 exactly, not a guarantee that 36 can occur.

**Real receipts at j=0.** Besides the signed tips C, C′, there is one empty mate pair of hole tips U. For an input field Y let b(Y) count its actual negative exterior vertices labelled by one tip in C and one in U. Each gives a negative edge of Y incident to the selected C tip; if all six negative tips are isolated in the negative graph then b(Y)=0. For every hole u the signed sum of the F exterior sites labelled by u is −3 by its eigenrow, because p=+1 and its mate is zero. A label between C and U has F=S, so each unit of negative mass there costs at least one original receipt. Every negative F label between C′ and U pays one negative edge of F. The two holes are mates, so no exterior label contains both. If F has no negative doubles we conclude:

    6 ≤ Σᵢ b(Yᵢ) + e(M_F).

At L=118,116,114 the norm of F is respectively 21,23,25. A charge-one field of norm 21 is a genuine 121 with no negative edges. At norm 23 the unit case has e(M)=1+e(P)≤3 because the six-point positive-set shift 2F−D_P−1 has charge 5, norm 85−14e(P) and hence norm at least 55. A positive triple corrects to the station dᵥ itself, which cannot have F(p)=+1; a positive double corrects to dᵥ plus a neutral norm-14 Fano, with the pivot on its negative shore. A smaller neutral correction excludes entries of larger absolute value. The weighted positive support (the double pivot and the three remaining positive singles) has no internal edge. Summing the charge eigenrows against the weighted positives and the negatives gives e(M)=2Σ_{F>0} F²−11+Σ_{ij∈E(P)}FᵢFⱼ=3. A negative double is impossible at norm 23: F+dᵥ would have charge 2, norm 22 and a positive entry. At norm 25 every field, unit or not, has at most five negative edges, all entries on its negative shore −1; see [the complete raw 125 edge classification](../2026-12-27-125-exact-nonunit-triple/README.md). This proves the three thresholds. For the bound 3g, F at norm 21 is a true 121 whose isolated root p and link selection recover C by taking mates. Each true 121 has only three isolated positive roots; [see the vertex-star result](../2026-12-26-121-positive-star-code/README.md).

If j=1, in the same count there are two wholly empty mate pairs (four holes). Their total exterior demand is 12. Four exterior labels between distinct holes can supply at most eight units because F has no negative doubles when ||F||²=23. All other holes either pay b(Yᵢ) from a selected tip or e(M_F) from an unselected tip whose mate is selected; the one fully selected negative link edge in F has already consumed one of its at most three negative edges. Thus at L=102 one needs at least 12−8−(3−1)=2 original receipts. These arguments do not use a numerical relaxation. Run `python3 verify.py` for the finite integer identities and signature multiplicities.