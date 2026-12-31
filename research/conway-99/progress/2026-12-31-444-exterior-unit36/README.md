# Exterior nonunit cost at least 38, and no exterior product seven

Zhang, Yongxian

Fix a genuine 444 with support Z, |Z|=44, and let B be its complement. Every integral neutral field supported in B with cost at most 36 is signed-unit (entries 0,±1); equivalently every nonunit field there has squared norm at least **38**. This strengthens the earlier threshold of 30. In particular exterior 024 lines never have absolute product **seven**. This result is rank-free and needs no absent palette.

Write m for the mass of each sign of a neutral field w. If the maximum absolute value c is at least three, orient it positive. Its six B neighbors must contain at least 4c negative units of mass, so the negative squared norm is at least (4c)²/6. The positive squared norm is at least m+c(c−1), and m≥4c. Thus the total cost is at least 42.

It remains to consider maximum two. At a positive double the six B neighbors must carry at least eight units of negative mass; hence at least two negative doubles are required, and conversely at least two positive doubles. Denote their counts by p,n. Two positive doubles have at most two common neighbors, of mass at most four between them. Their negative neighborhoods of mass at least eight apiece therefore force m≥12.

**Weighted pair count.** Write a=w⁺ and h_+(x)=Σ_{y∼x} a_y. Counting neighbor pairs with multiplicity yields
~~~
   Σ_all x binom(h_+(x),2) ≤ 2 Σ_{i<j} a_i a_j + 14p
                             = m(m−1) + 12p .
~~~
The first term uses at most two common neighbors for distinct i,j. The second counts two copies of an individual positive double, once at each of its fourteen neighbors. On the negative shore h_+(x)≥4|w_x|, by Aw=−4w. Even ignoring the positive shore, the negative sites already consume at least 6(m−2n)+28n=6m+16n. On Z, Σ h_+(x)=8m, because each B site has eight Z neighbors. The integer inequality binom(h,2)≥2h−3 gives an additional consumption of at least 16m−132. These two subsets of centers are disjoint. Consequently
~~~
   (m−11)(m−12) ≥ 16n−12p,       (m−11)(m−12) ≥ 16p−12n .
~~~
Their average is 2(p+n)≥8, but at m=12,13,14 the left side is only 0,2,6. Hence m≥15, and cost 2m+2(p+n)≥38. At equality necessarily m=15 and p=n=2; this is only a necessary shape.

If f·g=7 for two oriented exterior 024s, w=f−g has cost 34. It must be signed-unit, so every shared support site is an agreement and there are seven. This violates the [blind-core sign balance](../2026-12-31-444-exterior-no-nine/README.md) for at most nine agreeing common sites. At products eight and six the difference is likewise signed-unit; these even products are not excluded by this argument.

Run `python3 -IB verify.py` for independent exact threshold arithmetic.

