# M48/Y8, t=0: positive stations on the two-root chart

Assume the same no-Fano rank-42 face and shell absences as in the singleton 335 chart. Let f and g be distinct actual 335 fields, p and q their unique positive stations, and m=f·g. Both have one +1 and 34 negative units. Let d_x=(3I−A)e_x. Then ||d_x||²=23, d_x·d_y=2−7A_xy for x≠y, and h·d_x=7h(x)+2a for charge a. In particular 020, 121, 127 are absent in the applicable chart, and no charge-one field of cost 17 exists. The two grades have separation s=1,2,3,4 around the eight unit phases; their angle lists are respectively (3,10,17,24), (4,11,18), (5,12,19), (1,8,15,22).

Unordered named types: common positive (one option); otherwise the cross signs (g(p),f(q)) up to interchange are (−1,−1),(−1,0),(0,0), and p and q may be adjacent or not (six more options per angle). No physical automorphism is used: interchange is just renaming the fields.

* A common positive gives m≥1+2×10−14=7, by ten negative neighbors of each field.
* Distinct p,q with any negative cross have f−g=±2 at one of them. Translate its sign by minus d there: neutral cost 70−2m becomes charge-one unsigned cost 65−2m. This forbids m=24,22,19, by 17,21,27 respectively.
* If crosses are both zero and p∼q, then among the 13 neighbors of p other than q at least 10+7−13=4 are negative for both: for g, p has value 0 and sees its positive q, so it sees seven negative sites. Similarly q sees at least four common negatives. Since λ=1 these two lists overlap in at most one site, and m, exactly the number of common negatives here, is at least 7.
* When m=1 and both crosses vanish, w=−1−f−g has charge 3, norm 39, and two entries −2. Their cost in Σw(w+1)=6 leaves at most 2, so no +2 and at most one +1. Yet at a −2 site (Aw)_x=2; impossible.
* When m=1, p∼q, g(p)=0, f(q)=−1, z=−1−f−g+d_p has charge 4, norm 46. It takes +1 at p and −2 at q, costing at least 4 in Σz(z+1)=2. Impossible.
* When m=18, p,q are distinct and nonadjacent, and both crosses are −1, the neutral field f−g−d_p+d_q has cost 70−2m +42−56=20, impossible on this face.

These rules remove exactly 23/98 unordered angular/contact/adjacency combinations, leaving 22/28, 18/21, 15/21, 20/28, or 75 potential combinations in total. This is not an exclusion of the graph. A standard-library enumerator reproduces the census; each dropped type already has an explicit hand contradiction. The sets of eligible 121 and 127 fields refer to the selected no-Fano palette, not unrestricted rank 38.


Independent Python replay returned the four stated counts and exactly 75 necessary types.

