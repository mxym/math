# Direct energy sieve for every one-field product-ten split

Zhang, Yongxian.

On the last rank-38 seven-family palette use the signed ten-site blocks, common H, charge offset s=2k−10 and common edge count e from 5b57fa6c28978c5e7afcfb381857e3f2db82328f. For an actual physical 020 f with a proposed unordered signed support partition A,B (ten sites on each side), put Q(A)=Σ_{x∈A}(4−deg_A x)², similarly for B. If this cut has even one actual third block C, then
```
Q(A)+Q(B)+L(k,e)+6|s| ≤ 7(40−2e)+2s².
```
This is a direct test using **only the induced graph of the original field f and the partition**. L(k,e) is the sum of the two balanced integer square minima for k nonnegative values with total 4k−e and 10−k values with total 4(10−k)−e. Explicitly for n>0 and c=nq+r, 0≤r<n, use (n−r)q²+r(q+1)²; the zero-size, zero-sum shore contributes zero.

Indeed H=(A_host+4I)S has H(x)=S(x)(4−deg x) on each of the three disjoint blocks, so its squared norm there is the sum of their Q's. On each block its coordinate sum is 4s, since the e internal edges contribute equal degree totals to the two shores. The sum of H over all sites is 18s. The remaining 69 sites thus have sum 6s; their integer squared norm is at least 6|s| without any spectral or distribution assumption. Combine this with ||H||²=7(40−2e)+2s² and Q(C)≥L. In particular 3L+6|s| is a necessary total cost.

For all possible integer 0≤e≤min(4k,15), this gives the following complete lists of possible e and of the residual allowance R=7(40−2e)+2s²−6|s|−3L in the same order:
```
k=0,1,2  none
k=3       11,12                R=2,6
k=4       10,11,12,13,14,15    R=4,14,24,22,20,18
k=5       9,10,11,12,13,14,15  R=4,20,24,28,32,36,40.
```
The k=4,e=15 entry is independently excluded by the published forbidden-026 transfer (8c9cfc28e5f1ad358f2814757a5b97aed61e8fa7). Accordingly 3+7, 4+6, and 5+5 are the only possible sign splits of any actual 020 product-ten A2. The residual pays **all three** excesses Q−L and the excess exterior energy above 6|s| together, not once per block. Passing this sieve does not give a completion or an exclusion of the remaining palette. In the aggregate formula previous theorem H10=4Σ_fΣ_cuts(F(A)+F(B))t one may omit every cut failing this test.

Independent exact integer table replay reproduced every entry.