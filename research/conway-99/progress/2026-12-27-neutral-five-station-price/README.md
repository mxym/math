# A five-station price for nonadjacent uses of a neutral repeat

Zhang, Yongxian

In the [all-rank neutral repeat ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), suppose W=(3I−A)e_p−f−g also issues at q nonadjacent to p. Then its first difference u=f−g satisfies **||u||²≥36**. More precisely, change its sign so that u(q)=1, and let t be the number of edges among its four positive neighbors. The necessary price is **||u||²≥36+10t**.

By the [two-root parity argument](https://github.com/mxym/math/commit/761df68b8cfd39bc2a172b4b6bcb49d578abf1e6), the entries of u at the fourteen neighbors of q are four +1, eight −1 and two zeros. This works without a signed-unit assumption on u elsewhere. Put T={q and the four positive neighbors}, D=3I−A. There are five sites and 4+t induced edges, with 0≤t≤2 by the link matching. Let Y=D1_T−u. Its coordinate sum is −55, and D u=7u. Using D²=21I−7A+2J one gets
~~~
||Y||²=||u||²+21·5+2·25−14(4+t)−14·5
       =||u||²+29−14t.
~~~
The center has Y(q)=3−4−1=−2. On the leaves outside matched pairs Y=3−1−1=1, and the matched leaves are zero. Every integer y contributes y(y+1)≥0; the center pays two and the 4−2t positive leaves pay two each. Therefore ||Y||²≥55+2+2(4−2t). Subtraction gives the stated price.

**Consequences.** Since ||u||²≤99−c for an actual W of squared norm c, all its roots must form a clique whenever c≥65. Positive neighbors at a root are independent, hence the clique has size at most two. Combining this with the previous adjacent-root price gives capacities 4 for odd c≤63, **2 at c=65,67,69**, and **1 at c≥71**. If 337 is absent, the roots are independent, giving capacity one at c≥65. If true signed-unit 026 is absent, all actual neutral sources have square ≤24, so the cost ceiling becomes ||u||²≤91−c, and roots are already independent by the adjacent-root degree argument in the ledger. Thus **without actual unit 026, every c≥57 has R_c=H_c** (c>77 is empty). This applies whether or not nonunit raw 026 or 337 exists. Analogously, when the largest eligible source square is at most n, c≥4n−39 makes all roots mutually adjacent; if no 026 is eligible, such shells are single-root. The sharp integer cutoff follows because all costs are odd and differences even. Counts of 337 themselves remain separate. None of the statements implies a numerical upper bound on the stock of W.
