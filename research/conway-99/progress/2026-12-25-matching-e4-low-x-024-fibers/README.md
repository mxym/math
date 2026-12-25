# Paying actual low-X 026 axes to 024 lines and short physical 026 pairs

Author: Zhang, Yongxian.

Write T20 for the number of unoriented true 026 axes in a Conway graph with matching e=4 and X=20. In this notation each sign shore has four disjoint edges and five singletons and X is the number of opposite-endpoint edges. For either orientation u let s be its signed singleton indicator and F=(3I-A)s-3u. The physical singleton-field identity gives a genuine 024 with F·u=-8. (Directly, there are zero edges among the ten singletons, so ||Ds||²=210 and Ds·u=70; hence ||F||²=24. A coordinate of magnitude two would give absolute charge one of norm at most 19 after a station shift.)

Fix an actual unoriented 024 line, choose its orientation F once, and let m be the number of distinct low-X unoriented 026s assigned to it. Orient the source axes uniquely so their image is F. For two of these oriented axes u,v put ||u-v||²=14j. Their difference is an actual neutral **native** field (an integral integer combination of stations):
```
    3(u-v)=D(s_u-s_v),  7(u-v)=D(u-v),
    u-v=D(5(s_u-s_v)-2(u-v)),      D=3I-A.
```
The coefficient vector on the right has sum zero. Therefore its squared norm is divisible by seven, by D²=21I-7A+2J, and even since u-v is an integer neutral field. Let p_j count actual unordered pairs of distinct axes in THIS fiber with that value j. No abstract raw shell is being counted.

Set V_u=(3u+F)/sqrt(21). Then
```
    V_u²=10,     V_u·V_v=10-3j,     1<=j<=6.
```
Indeed u·v=26-7j, F·u=F·v=-8, and Cauchy bounds j by 6. The exact norm of the sum of these V_u implies
```
    9p_1+6p_2+3p_3 >= m(m-6)+3p_5+6p_6.
```
In particular any physical subfamily of this fiber whose pairwise differences all have squared norm >=56 has size at most **six**. Equality six forces every difference to have squared norm 56 and sum u = -2F. This does not cap unrestricted m at six. Where the neutral native minimum 28 has been established (in particular rank 38) p_1=0. Without that input keep p_1, so the proof and the six-cap remain rank-free.

For a global statement let L be the actual number of 024 lines hit, T=T20 and P_j the total of p_j over those lines. Each axis determines its F up to sign, so no source and no unordered source pair is counted in two fibers. Summing the above inequality and applying Cauchy gives
```
    T² <= L [6T + 9P_1 + 6P_2 + 3P_3 - 3P_5 - 6P_6].
```
At rank 38, the only short prices needed are the real 028 and 042 differences. P_j counts pairs, NOT distinct difference vectors. A short physical axis may be reused, and limiting that reuse or combining it with independent inventories is still necessary to close a global branch.
