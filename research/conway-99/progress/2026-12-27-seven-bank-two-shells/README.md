# An upper price on the entire neutral bank from two charged inventories

Zhang, Yongxian

For the [joint seven-family ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), let R_c count **rooted** neutral repeats whose actual charge-one field W has squared norm c; H_c counts the distinct W there. Write V_t and Y_t for the full physical inventories of integral charge-three and charge-four graph fields of squared norm t (one charge orientation only). It suffices to count the subpopulations with the neighbor patterns below. Then for every odd c=45,…,85,
~~~
H_c ≤ R_c ≤ min( floor(α3(c) V_(c+2)/4), α4(c) Y_(c+9) ).
~~~
Consequently the sum of the right sides is an upper bound on the entire H7 **and even on RN7=ΣR_c**. No 337/026/018 absence or graph-rank restriction is required. For the first four costs:

| c of W | charged-3 cost | α3 | charged-4 cost | α4 |
| --: | --: | --: | --: | --: |
| 45 | 47 | 1 | 54 | 1 |
| 47 | 49 | 2 | 56 | 1 |
| 49 | 51 | 3 | 58 | 1 |
| 51 | 53 | 4 | 60 | 2 |

This is a price in terms of actual inventories, not numerical values for V_t,Y_t. The two payments are alternative upper bounds on **the same receipts**, not quantities to add. The [four-root theorem](https://github.com/mxym/math/commit/0edfc4a599a4bd412efa31153597403b863e20e9) still gives R_c≤4H_c independently. No nonexistence conclusion follows without capping these inventories or paying them in another way.

## Signed source and all four charge-three images

In a strictly eligible neutral slot (p,Q) the founder f and extra g both equal 1 at p, −1 on the independent four-neighbor set Q, and zero elsewhere on N(p). Let D=3I−A, d_p=D e_p and W=d_p−f−g. As f+g is neutral, its product with d_p is 14, and ||f+g||²=c+5. The integral far-site obstruction in the [original receipt](../2026-12-26-neutral-026-rooted-shelf/README.md) gives c≥45; it applies to any pair with exactly this near pattern. The minimum nonzero neutral norm is 14 and each source has square at most 26, so c≤2(26+26)−5−14=85. The norm c is odd by integrality and odd coordinate sum. These are bounds, not a claim that every cost occurs.

For each one of the **four distinct omitted negative sites q** let K=Q minus {q}, and set V=f+g+D1_K. It has charge three (sum −33) and squared norm c+2, since ||D1_K||²=81 and 2(f+g)·D1_K=−84. Its values are −1 at p; on N(p) it has +1 at the three K, −2 at q, −1 at the three mates of K, zero at all other seven sites. Therefore (V,p) uniquely determines q,K,Q, the founder, g and W: W=d_p+D1_K−V. The four images at one p are different by their displayed double, and the set of rooted images of different receipts is disjoint. Thus we must pay **4R_c** different (V,p)'s, not merely R_c.

For one such V let s be the sum of its positive entries (mass, not cost) and let b be its number of entries exactly −2. For a fixed −2 site q let r be the number of eligible paying p neighboring q. These p are negative units. Their three positive unit neighbors all lie outside N(q), because Q is independent. A positive site outside N(q) can belong to at most two triples (it and q have two common neighbors), and two different triples intersect in **at most one** position since their roots already share q. Their union therefore contains at least
~~~
max(3,ceil(3r/2),3r−C(r,2)) sites  (r≥1).
~~~
Meanwhile AV(q)=2 forces the positive mass inside N(q) at least r+2. The two positive masses are disjoint. Write h(s) for the largest r∈{1,…,14} permitted by r+2+max(3,ceil(3r/2),3r−C(r,2))≤s, or zero if none. In particular one, two and three candidates require respectively at least 6,9 and 11 positive mass. Even if V has other nonunit coordinates, its square cost is at least 33+2s+2b. Thus α3(c)=max_s [((c+2−33)/2−s)h(s)] is a valid uniform cap for the number of paying p per V. Each such p has just one indicated q; no multiplicity is lost. The first claimed inequality now follows by summing V at the matching cost and dividing by four.

## One charge-four image per rooted receipt

Use Y=f+g+D1_Q. Its charge is four and square cost c+9: the two added terms are 116 and −112. It has Y(p)=−2; on N(p) exactly the four Q are +1, their four matching mates are −1 and the other six sites are zero. Thus a paying (Y,p) likewise recovers the slot, the two sources and W. There is **one** such image per rooted receipt. If Y has positive mass s then its number of paying roots r is at most its number of negative double sites and therefore r≤(c+9−44)/2−s. Each has four different positive unit neighbors; at two roots the four-sets meet in at most two sites by the SRG bounds. In particular r>0 needs s≥4, r≥2 needs s≥6, and
~~~
4r≤C(s,3),    6r≤2C(s,2),    β(4r,s)≤r(r−1).
~~~
The first inequality counts unrepeated triples inside a four-set. For the second, each pair of positives has at most two common neighbors; for the third sum root-pair intersections over positive unit sites. Replacing the actual count of positive unit sites by the larger positive mass s only relaxes these tests. β is the balanced integer pair minimum. Maximizing r over these finite constraints defines α4(c) and gives the second inequality.

Run `python3 -IB verify.py` for the entire 21-row capacity table. This small integer checker does not assume or manufacture numerical shell supplies.
