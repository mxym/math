# Removing dot-nine leaves a global inventory inequality for rank 38

Zhang, Yongxian

Write N16,N18,N20,N22,N26 for **oriented** genuine, signed-unit neutral fields of the indicated norms, B for oriented 337, V for the true 121 count. Write L16=N16/2, and split the physical 020 and 022 lines by the number i of edges on either shore into L20,i and L22,i. Thus N20=2(L20,0+L20,1) and N22=2(L22,0+L22,1+L22,2).

There are 55,440 slots (a positive vertex p with an independent four-set in its neighborhood). Every oriented 018 occupies nine: its two shores are independent, and at each of its nine positive vertices it has exactly four negative neighbors. Let m_s be the number of 018 fields at slot s. In any host,
    9N18 − 55,440 ≤ ∑_s max(0,m_s−1) ≤ ∑_s binom(m_s,2).
This counts actual root occurrences, not freely chosen roots or unsigned lines. By the four-difference theorem 9f9132db, a pair on the right has squared difference 16,18,20 or 22. The full rooted norm-18 A2 exclusion (e11: 15890f1e; e12: [complete 4,264-orbit proof](https://github.com/mxym/math/commit/aa277612dffdd43d47a8b17b7df020e00c20a7fe)) removes the second possibility. Use actual line ticket prices: at most 43 per physical 016 difference line by 8f38e22, at most 369/140 per 020 of type i=0/1 by f787c61e, and at most 22/12/2 per 022 type i=0/1/2 by 691af1e9. If L16≤3 the 020 prices improve to 333/128. Consequently, with no rank or omission assumptions,
    9N18 ≤ 55,440 + 43L16 + 369L20,0 + 140L20,1 + 22L22,0 + 12L22,1 + 2L22,2.
The bound is for the 018 family alone; it does not assert a cap on 026×018 or 337 collisions. It remains correct when there are no 018 records, by the same inequality.

At rank 38 retain the simultaneous exact 138-coordinate four-family inequality in 7017d63c:
    16(8N16+9N18+N26+B) ≥ 934,812+20N16+10N26+B+21(2772−V)+12N20.
Subtract 16×55,440=887,040 and substitute the preceding upper bound, accounting for N16=2L16 and N20=2∑L20,i. Thus every rank-38 host, no labels assumed absent, satisfies
    47,772+21(2772−V) ≤ 904L16+5880L20,0+2216L20,1+352L22,0+192L22,1+32L22,2+6N26+15B.
If L16≤3 replace 5880,2216 by 5304,2024. No upper bounds on unrelated shells have been assumed. For example if 016/020/022 are absent then 9N18≤55,440, N18≤6160, and 6N26+15B≥47,772+21(2772−V). As V≤2772, also omitting 026 gives B≥3185; it excludes all B≤1000 examples on this face, not all rank38. Even without omitting 020 or 022, at B=0, N16=N26=0, L20≤1 forces at least 121 physical 022 lines; at B=1000, N16=N26=0, L20≤2 forces at least 63. These two examples use the refined 020 capacities for L16=0, the largest 022 capacity and V=2772 for a conservative numerical bound.
