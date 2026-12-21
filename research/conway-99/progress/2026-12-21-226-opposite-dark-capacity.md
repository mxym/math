# Dark intersections of 226 fields on opposite square diagonals

Zhang, Yongxian

Consider an SRG(99,14,1,2), and true charge-two norm-26 fields \(u,v\) whose actual positive pairs are respectively \(P=\{p,q\}\) and its opposite square diagonal \(H=\{h,z\}\). The *hats* of each field are the two vertices of the other diagonal. Write S for a field with one negative and one zero hat, and T for a field with two negative hats. Let \(L,L'\) be their sets of negative vertices missing all four square corners, and \(k=|L\cap L'|\).

These all-rank results concern **opposite** positive diagonals, not two fields with the same positive pair:

* T/T: \(1\le k\le6\), unconditionally.
* S/S: \(k\le3\), unconditionally. At \(k=3\), there is the explicit genuine charge-one unit transfer of cost 21, 23 or 25 below. If unit121 is absent, the output is true123 or true125.
* S/T: if unit228 is absent, \(k\le4\); at \(k=4\), if both 228 and 230 are absent, the explicit transfer below is a genuine 232. Without the 228 absence, the case \(k=5\) necessarily gives a genuine 228.

This is a pairwise dark-capacity theorem. It does not say that a square with no clean 226 carries at most two dirty fields.

## Square geometry and the shared moment

Denote the four distinct square-edge caps by \(M\). Write \(A_p,A_q\) for the ten-site private wings of \(P\), \(B_h,B_z\) for those of \(H\), and \(D\) for the 51 sites missing all four corners. Both fields are negative at all four caps, by the [positive-pair classification](2026-12-21-226-single-hat-127-paths.md). The single-hat and double-hat wing profiles used here also follow from the elementary rows in the [mixed-margin note](2026-12-21-226-mixed-square-margins/README.md):

* S has five negative sites in each of its two positive-corner private wings, including its forced cap-adjacent sites on those wings. It has four isolated negatives in the private wing of its **zero** hat, none in the other hat wing, and five isolated negatives in \(D\).
* T has four negatives in each of its positive-corner private wings, no negatives in either of its hat wings, and ten isolated negatives in \(D\).
* Each dark negative avoids every cap. The cap set is independent. Each cap has one private-wing neighbor opposite each of its two endpoints, and ten dark neighbors. The four cap neighborhoods in \(D\) have union of size at least 32: any two caps sharing a corner have at most one common dark neighbor, and opposite pairs at most two, for a sum of at most eight pairwise intersections. Thus all possible dark negatives belong to the same set of at most nineteen candidates.

Put \(K=L\cap L'\). Its points are isolated negatives in both fields. Each \(x\in K\) has two neighbors in each private wing (the two common-neighbor slots with the relevant corner, since \(x\) misses all corners and caps), and six neighbors in \(D\). They must all avoid the negative sets of both fields. Thus a private wing with \(n\) simultaneous zero seats supplies \(2k\) incidences from \(K\). Write \(C(n,s)=\min\sum_i {a_i\choose2}\) over \(n\) nonnegative integers of sum \(s\); the minimum is achieved by the balanced split. Each pair of sites in the independent set \(K\) has exactly two common neighbors, so these four wings and the dark exterior together have exactly \(2{k\choose2}=k(k-1)\) pair witnesses. We may omit any one domain for a necessary lower bound.

## Both hats negative in each field

If both fields are T, the four private wings each have six simultaneous zero seats, and \(D\) has \(51-|L\cup L'|=31+k\) available dark seats. The necessary bound is
\[
4C(6,2k)+C(31+k,6k)\le k(k-1).
\]
At \(k=7,8,9,10\), the left side is respectively 44, 65, 86, 115, exceeding 42, 56, 72, 90. The two ten-sets lie in a common set of size at most nineteen, proving \(k\ge1\). There is no short-shell assumption.

## Exactly one negative hat in each field

Relabel so \(h\) is the negative hat of \(u\), while \(p\) is the negative hat of \(v\). The wings \(A_p,B_h\) each have just five zero seats. In \(A_q\), the five \(u\)-negatives and four \(v\)-negatives overlap in \(\alpha\) sites; in \(B_z\), the four \(u\)-negatives and five \(v\)-negatives overlap in \(\beta\) sites. Thus the remaining two wing populations are \(1+\alpha,1+\beta\), with \(0\le\alpha,\beta\le4\). The inequality is
\[
2C(5,2k)+C(1+\alpha,2k)+C(1+\beta,2k)\le k(k-1).
\]
For \(k=4\) or 5, replacing one of the last two populations by at most four makes the bound exceed \(k(k-1)\). Hence both populations must be five, so \(\alpha=\beta=4\). For \(k=3\), note that \(C(n,6)\) for \(n=1,2,3,4,5\) is \(15,6,3,2,1\). Since the first two wings use two witnesses, \(\alpha+\beta\ge6\).

Let \(d_x=(3I-A)e_x\). The field \(w=v-u+d_p\) is genuine charge one: before adding \(d_p\), the square values at \(p,q,h,z\) are \((-2,-1,+2,+1)\), after adding it they are \((+1,-1,+1,0)\). Outside the corners, the neighbors of \(p\) are its two caps (where the difference is zero) and its private wing \(A_p\) (where \(v=0\) and \(u\le0\)); subtracting one on these points never causes a double. All other positions already have values \(0,\pm1\). The product \(u\cdot v\) is \(2+\alpha+\beta+k\): four shared caps less two opposite-signed corners, plus the light and dark common negatives. The neutral difference uses cost \(52-2u\cdot v\), and adding \(d_p\), at the old value \(-2\), changes this cost by \(23-28=-5\). Therefore
\[
\|w\|^2=43-2(\alpha+\beta+k).
\]
For \(k=4,5\) with \(\alpha=\beta=4\), these costs are 19 and 17, impossible for a genuine charge-one unit field. Indeed with \(a\) positives there are \(a+11\) negatives, each seeing at least two positives by its field equation. The two-common-neighbor bound gives \(a+11\le2 {a\choose2}\), which fails for \(a\le4\). For \(k=3\) the possible sums \(\alpha+\beta=6,7,8\) give costs \(25,23,21\), respectively. No absence hypothesis is used until one deletes 21.

## One negative hat versus two

Let \(u\) be S, with its negative hat \(h\) and zero hat \(z\), and let \(v\) be T. The wings \(A_p,A_q,B_h\) respectively have five, five and six simultaneous zero seats. In \(B_z\) let \(\beta\) be the common negative count (the two selections have size four), so there are \(2+\beta\) seats. Thus
\[
2C(5,2k)+C(6,2k)+C(2+\beta,2k)\le k(k-1).
\]
At \(k=5\), this forces \(\beta\ge3\); at \(k=4\), it forces \(\beta\ge2\).

The sum \(D_P=d_p+d_q\) has cost 50, equals 3 on \(P\), \(-2\) on \(H\), \(-1\) on \(A_p\cup A_q\cup M\), and zero elsewhere. The field \(w=v-u+D_P\) is genuine charge two: the old square values \((-2,-2,+2,+1)\) become \((+1,+1,0,-1)\); the caps shift from zero to \(-1\); on the two \(A\) wings the difference is \(-u\) before subtracting one, because \(v=0\) there. The other coordinates do not move. Now \(u\cdot v=1+\beta+k\), by four common caps less three opposite-signed corners. The two station marks each have inner product \(-14\) with the neutral difference, so
\[
\|w\|^2=44-2(\beta+k).
\]
At \(k=5,\beta=3\) this is true228. At \(k=4\), the cases \(\beta=2,3,4\) give true232, true230, true228.

The remaining \(k=5,\beta=4\) is impossible even when 228 exists. Here \(w\) has positives exactly \(P\), negative hat \(z\), the \(A\)-negative set complementary to that of \(u\) on \(A_p\cup A_q\), its four extra wing negatives on \(B_h\), and its dark negatives exactly \(L'\setminus L\). These statements are coordinatewise: \(L\subset L'\), and the four \(u\)-negatives in \(B_z\) are exactly the four \(v\)-negatives there. Thus \(w\) is a single-hat 226, and its dark five-set partitions \(L'\) with \(L\).

Thus \(u,w\) are two single-negative-hat fields on the **same** positive diagonal, with different negative hats. Their ordinary eight-sets in the sixteen ordinary A slots are complementary, and their dark fives are disjoint. The mixed-margin theorem cited above excludes exactly this \((a,d)=(8,5)\) pair, without shell or rank assumptions. This uses the published exact finite proof for that one case; the two moment inequalities and all translations here are analytic.

Consequently no opposite S/T pair has \(k=5\) without a genuine 228, and the stated \(k=4\) transfer follows. None of the arguments needs an absence of negative triangles in a 337 field.


## Flag prices at the \(k=3\) single-hat intersection

Assume unit121 is absent. An unordered pair of opposing S fields with \(k=3\) gives two signed charge-one images, \(w=v-u+d_p\) and \(w'=u-v+d_h\), of the same cost \(t\in\{23,25\}\) and with a marked oriented positive edge. The two images are distinct, since \(w+w'=d_p+d_h\) has the odd value \(-1\) at \(q\). In \(w\), the marked edge \(p\to h\) is a whole component of the positive graph: the \(p\)-link has the single positive \(h\), while at \(h\) the single positive is \(p\) (the other corner \(q\) is negative and the entire \(B_h\) wing is nonpositive). The extra flag \(q\) is a negative neighbor of \(h\) whose \(h\)-link mate is the cap of \(hq\), with value zero in \(w\).

Given \(w,p,h,q\), reconstruct the other corner \(z\) as the common neighbor of \(p,q\) other than \(h\), then recover \(v-u=w-d_p\). The common negatives of \(u,v\) are the forced caps and a set of \(\alpha+\beta+k\le10\) sites in \(A_q\cup B_z\cup D\). If there were distinct preimages with this same oriented flag, the corresponding \(u\)'s would have equal positives \(P\), and would differ only on their uncertain common negatives. Their one-sided exchange would be at most ten, excluded by the [general 226 midpoint bound](2026-12-21-226-two-negative-hats-unique/README.md). The second field is then determined by the difference. This proves injectivity for the flagged orientation.

A positive endpoint with only one positive neighbor has seven negative and six zero neighbors by the charge-one row, so in its \(7K_2\) link there are at most six negative–zero pairs to supply \(q\). A true123 has at most one positive edge and a true125 at most two: if there are \(a\) positives and \(a+11\) negatives, and \(e,f\) edges on these shores, then \(f=e+2a-11\) by the signed rows. Counting positive pairs through each negative gives \(2{a\choose2}-e\ge a+11+4f\), by \({2+d\choose2}\ge1+2d\). Apply this at \(a=6,7\). Thus each field has at most \(12\) flags at cost 23 or \(24\) at cost 25. Each unordered opposing pair uses two flags and the two distinct oriented images, so the numbers of \(k=3\) opposing S pairs in the two cost classes are at most \(6U_{123}\) and \(12U_{125}\), respectively. These are collision prices, not absolute counts of individual 226 fields.

**Sharper cost-23 price.** At cost 23 we have \(\alpha+\beta=7\), necessarily \((3,4)\) or \((4,3)\). Each unordered pair has exactly one choice of the order \((u,v)\) for which \(\alpha=3\); count only the corresponding image \(w\). The old corner \(q\) is negative in \(w\), and its unique negative neighbor is the one \(v\)-negative, \(u\)-zero vertex in \(A_q\) (there are \(4-\alpha=1\) such vertices). Indeed its two hat neighbors \(h,z\) have values \(+1,0\), its two cap neighbors have value zero, and the negative neighbors in its private wing are exactly that difference set. Its unique negative neighbor is private to \(q\) in the old square and hence misses both \(p\) and \(h\). Therefore at most one endpoint of any negative edge in \(w\) can be such a \(q\) for either orientation of the unique positive edge. The candidate \(q\) itself determines the orientation: it sees \(h\) but not \(p\). Since \(w\) has two negative edges, the injectivity above gives the improved price **at most \(2U_{123}\)** (at most 1,412 given an independent \(U_{123}\le706\)). This does not bound the total number of dirty 226 fields.


**Sharper cost-25 price.** At cost 25 the alternatives are \((\alpha,\beta)=(2,4),(3,3),(4,2)\). For a pair of the first/last type retain just its \(\alpha=2\) oriented output; for a \((3,3)\) pair retain both. In a retained flag, the negative corner \(q\) has exactly \(4-\alpha\) negative neighbors, all in its private \(A_q\) wing and all missing \(p,h\), by the same row inspection as in the sharper cost-23 price. Fix a field and an *unoriented* isolated positive edge. Any negative edge supplies at most one endpoint as a candidate \(q\) for either orientation of that edge, and \(q\) determines the orientation by its contact with exactly one endpoint. Writing \(F_2,F_3\) for retained flags with \(\alpha=2,3\) in that field, each flag uses respectively two or one distinct negative edges. Hence \(2F_2+F_3\le e_- e_{\rm iso}\le5\cdot2=10\): the true125 has at most two positive edges and \(e_-=e_++3\). The whole number of cost-25 collisions is \(\sum (F_2+\tfrac12F_3)\le5U_{125}\). This and the improved cost-23 bound supersede the weaker collision prices above without strengthening the dark-capacity hypotheses.
