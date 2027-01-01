# Three ordinary mate classes carry at most 53 lines counted with multiplicity

Zhang, Yongxian

At any station of a hypothetical rank-38 Conway graph, mark three distinct physical mate pairs in its fourteen neighbours. If their ordinary-016 through-line loads are l₁,l₂,l₃, then **l₁+l₂+l₃≤53**. In particular at most two mate pairs can have total load eighteen or more. No ordinary light-pair exclusion or palette assumption is used.

A through line is a four-tip block, uses neither both members of a mate class nor a triple already used by another block. Exactly one of its six tip pairs is private, used by no other block; the other five are full. The number s of distinct full pairs satisfies s+2m≤84 for m through lines. These are the [ordinary through-block rules](../2026-12-28-rank38-ordinary-016-cap142/). The [676 proof](../2027-01-02-ordinary-low-stars-676/) gives l₁+l₂+l₃≤2m+8: a block hitting all three classes uses one of eight possible signed triples. Since m≤23, the only case to rule out is equality 54 at m=23. Then all eight triples occur and the other fifteen blocks contain exactly two marked tips. All six marked tips are active. By the [twelve-tip cap](../2027-01-01-ordinary-twelve-tip-cap-twenty-two/) there are thirteen or fourteen active tips altogether. Write o=7 or 8 for the number outside the six marked tips. Every one of the twelve pairs of marked tips from distinct marked classes is full: it already occurs in two different triple blocks. Since s≤38 there are at most 26 other full pairs.

Fix an active outside tip p. Write A for its set of marked triples from three-marked blocks, B for its set of marked pairs from two-marked blocks. Write a=|A|, b=|B|, q for the number of distinct marked tips met, and n_j for the number of A and B sets containing marked tip j. Within A no two triples share a pair, and B consists of distinct pairs absent from all A triples; otherwise the common triple with p would recur. The private pair of each three-marked block is p with a marked tip, so every member of A contains some j with n_j=1. Let i count the two-marked blocks whose private pair also joins p to a marked tip. Then i cannot exceed the number of members of B containing a j with n_j=1. The number of full mixed pairs at p is exactly q−a−i.

Let e,f be the numbers of private and full **exterior** pairs at p (both endpoints outside the marked six). A private pair is used by just one block; therefore 0≤e≤b−i. On a fixed pair p,p′ the sets of two marked tips used by its blocks must form a matching: a shared marked tip repeats a triple. This implies b−e≤min(3,⌊q/2⌋)f; also e+f is at least the maximum degree of B as a graph on the six marked tips. Always e+f≤6: at o=8 all outsiders have their mate among the other seven; at o=7 there are at most six others, and only the unique tip whose mate is inactive can have e+f=6.

Set c=e+2i and w=2(q−a−i)+f. Then
~~~
Σa=8,   Σb=30,   Σc=30,   Σw=2(s−12)≤52,
~~~
summing over p. For c, each of fifteen two-marked blocks has a private pair that is either exterior (e counted at both ends) or mixed (i counted once). For w each full mixed pair is counted twice at its single outside endpoint; a full exterior pair is counted once at each end.

The following two integer inequalities hold on every possible row:
~~~
o=7:    87w ≥ 106a+99b−21c−24[e+f=6]+204,
o=8:     9w ≥ 11a+10b−2c+21.
~~~
The checker generates every A among the eight signed triples, every B among the remaining pairs, and the enlarged integer ranges for i,e,f just proved. It tests these two inequalities directly. Summing gives respectively 87Σw≥4592>87·52 and 9Σw≥496>9·52. This contradicts the full-pair bound in both cases.

Run `python3 -IB verify.py` with the standard library. No linear solver, graph database, cached tables or nonstandard dependency is used.
