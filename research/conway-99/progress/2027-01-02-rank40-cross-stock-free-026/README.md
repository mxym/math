# Rank 40: release the raw 026 shell in both cross-stock bounds

Zhang, Yongxian

Suppose **only the raw 016 and 020 shells vanish** at original station rank 40. Denote by L and R the first and second population expressions of the [two cross-stock prices](../2027-01-02-rank40-positive-cross-stock/), **each divided by its displayed right side**, so both are normalized to a lower bound of one. Without any assumption on 026,121,024,018,337 or the other marked families,
~~~
 L + (839567240·N026 + 11783969150·N121)/1621404070119 ≥ 1,
 R + (34563/51156364)·N026 + (34859647/3683258208)·N121 ≥ 1.
~~~
For example, if N127=N226=N230=0 (125,228,337 are unrestricted), the first gives N026+15N121≥1932. The notation N counts genuine signed units, with both signs for neutral 026; G026=N026+8N121 is a different, raw count. This proof does not allow raw 020 and 026 simultaneously under the older 020-release formula.

Use the same two rational identities as before. Opening 026 inserts the angle-five class E5 into the 018-pair inventory. There is no proportional residue correction at five. For each square/tangent inequality its coefficient is 2; for each finite-real Gram test it is twice the kernel on independent residues at product five times the real normalized degree-d kernel at 5/18. Sum against the positive prices to obtain A5. The fixed-extension L022 formula gains L026/2, L026=G026/2. Mixed 020/024/028 boxes and angle eight remain absent; all 028 chord rows remain valid, as in the [four-stock proof](../2026-12-25-rank40-four-stock-unrestricted-020/). No inequality or equality for a 337-free palette is used.

For a short 022 axis use the same four-stock table (n,d,e,y), where n is the number of actual 018 decompositions, d,e count the native and nonnative 028 complementary boxes on that axis, and y counts 022/024/026 mixed boxes. With a,b,c the respective positive prices on stock22/6, 22cap, 24cap, the two 022 rows incur total defect
~~~
 H = a(d+e−n−40) + b(n−10).
~~~
All table rows with y=0 have H≤0; enumerate the 1136 possible rows for k=max(H/y) over y>0. Thus the 022 defect costs at most kY, counting each mixed box only on its one 022. At a 024 the departure from the old cap E6≤2L024 is at most Y in total. At any 026 there are m≤3 splittings and each pair contributes exactly one of those Y; summing m gives E5. These are the rank-40 finite bounds checked by the earlier four-stock proof, under the present two raw absences, not assumed for arbitrary rank or palette.

Consequently correcting both the 022 population and all defects that depend on a 026 costs at most Z·L026 with
~~~
 Z=(40a+10b)/2 + max_{m=0,1,2,3} [(k+c)·m(m−1)/2 + A5·m].
~~~
The two values of k are 5790092/180156007791 and 307/10962078; the maximizing 022 tuple is (14,10,64,17) for both. The corresponding A5 are 265958/10597412223 and 157/7308052. Release the two signed absence prices e026,e121 of the old certificate and substitute G026=N026+8N121. The genuine-population coefficients are Z/2−e026 and 4Z−e121, as stated. No disjointness of E5 and Y is asserted: their contributions were maximized on the same actual 026.

Run `python3 -IB verify.py` with the two cited packages as siblings (or supply the path to the old four-stock verify-pop.py). All source data are pinned, and the physical four-stock table is rebuilt from its finite point-set generator. No optimizer is needed.
