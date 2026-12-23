# Four lost triangles at true 020 and 022 differences of same-positive-pair 337s

Zhang, Yongxian


There is no rank or shell restriction here. Let b,c have the same two positive vertices p,q. Their difference w=b−c is a unit neutral field, with r positive and r negative stations if r=37−b·c. Its positive shore P consists solely of b-zero/c-negative sites. Define N as its negative shore. Let e count edges inside P; this also counts the edges inside N, by the neutral field equation Aw=−4w. For any z off P∪N let h(z)=d_P(z)=d_N(z); write n_i for the zero counts at height i. For a shore vertex write d(x) for its own-shore degree. Let K=Σ_(x∈P∪N) C(d(x),2).

Sum the first moment and the pair counts over zero sites: Σh=10r−4e, ΣC(h,2)=r(r−7)−9e−K. Indeed a pair in P has two common neighbors except that an adjacent pair has one. A point in P accounts for C(d(x),2) pairs; a point in N for C(4+d(x),2). Subtract. Consequently
```
 n0+n3+3n4+6n5+…=r²−19r+99−5e−K.
```
At a zero z of height h, the SRG gives (A²1_P)(z)=2r−h. Its h negative-shore neighbors contribute at least 4h. Its 14−2h zero neighbors have height sum ≤2r−5h, so at least max(0,14+3h−2r) of them are blind. In particular h≤floor(2r/5). The two roots individually have h≤4: the h neighboring P sites are among their four b-zero neighbors.

Remove from P all neighbors of either root. Every remaining vertex is b-zero and remote from its positives. Each has 6 b-negative / 8 b-zero neighbors, and therefore lies in a b-zero triangle. Each such triangle is missing from c. If there are m remaining vertices, they account for at least m−e distinct triangles: in each selected triangle the excess of incidences beyond the first is at most the number of its internal P-edges; each edge belongs to exactly one host triangle. Apply the same reasoning to −w when starting from c.

**r=10.** The moment budget is 9−5e−K, so e≤1. A height-4 root forces all six of its zero neighbors blind, consumes 6+3 of the budget, hence e=0 and there are no further heights ≥3. When e=0, the two root heights sum to at most 6 even without a 4. Thus m≥4 and the shore is independent. When e=1 there is no 4; a 3 requires ≥3 blind neighbors, so two 3s exceed the budget 4. The height sum is then at most 5, giving m≥5 and m−e≥4.

**r=11.** The budget is 11−5e−K, so e≤2. For e=2, a 3 needs at least one blind neighbor and itself, which already costs two against budget ≤1; a 4 costs more. Hence m≥7 and m−e≥5. For e=1, a 4 needs ≥4 blind neighbors and costs ≥7 against ≤6. Thus m≥5 and m−e≥4. For e=0, two height-4 roots require two subsets of ≥4 blind neighbors; their two common neighbors bound the intersection by 2. These cost n0≥6 and 3n4≥6 against budget 11. Thus m≥4 and e=0.

In both cases the total number of common all-zero triangles is at most 27−max(t_b+a_b,t_c+a_c), since each separate field has 31−t−a zero triangles (01c20b03). This bounds in particular the simultaneous remote zero triangles of the double-marked short-pair inventory. The two common roots give at most twice as many (p,S) flags, not twice as many triangles. Combined with the Fano five-loss theorem (a766d6fd), this prices the first three possible same-positive-pair distance grades in the pure337 face (7,10,11). No full rank exclusion is claimed.