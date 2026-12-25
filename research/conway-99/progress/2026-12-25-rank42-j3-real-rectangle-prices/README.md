# Repeated intersection-three pairs must pay for actual high intersections, not merely raw shell stock

Zhang, Yongxian

Use the [five real exchange-direction prices](https://github.com/mxym/math/commit/359885c92466a10708763d41c51faf3403c35af9) on the selected rank-42 determinant-49 face with its actual 333 spectrum. J_k counts unordered pairs of distinct equitable 33-sets of intersection size k; U_t counts unoriented neutral axes of squared length t (nontrading axes count zero in directional sums). For the three types of rectangle formed by two different decompositions of the same overlap-three sum, put X=R₃;₁₆,₂₀, Y=R₃;₁₇,₁₉ and Z=R₃;₁₈,₁₈. Then
```
2X ≤ min{2J20, J16, 8U26},
2Y ≤ min{2J19, 3J17, 8U28},
2Z ≤ min{J18, 4U30}.
```
These are separate physical inequalities, not a claim their individual upper bounds are attained simultaneously. A more useful version of the raw-stock terms counts only actual trading axes with the indicated shore edge counts. All lower and upper demands below can be applied jointly. No full endpoint exclusion is claimed.

## Where the three lower-order quantities are counted

An overlap-three pair determines its actual unit g=1_T+1_U−1. If p_g is its number of decompositions, then Σ_g p_g=J3 and Σ_g binom(p_g,2)=X+Y+Z. Thus if A is any upper bound for the number of actual g that can be so used, then
```
 t J3 − binom(t+1,2) A ≤ X+Y+Z    (every integer t≥0).
```
Indeed (p−t)(p−t−1)≥0. On the no-Fano N=412, (M,S)=(0,1), G335=G444=0 endpoint one may take A=231+σ+I, counting triangular, one-edge and independent positive triples of the actual unit 339s; see [the shell classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc). A nonunit cannot yield this sum. This conditional substitution is not asserted for other endpoints.

Equivalently 4X,4Y,4Z count the **actual unordered triples of marks** with sorted pair orders (3,16,20), (3,17,19), (3,18,18). More generally four times each of the six rectangle counts in the [exchange table](https://github.com/mxym/math/commit/998721245775dac91aaf00a9b5cb363208856127) counts actual triples with that signature. Given its low pair T,U and third V, |V∩T|+|V∩U|=33+|T∩U| forces T∩U⊆V⊆T∪U. The opposite 1_T+1_U−1_V is another 33-set indicator, and its corresponding field is genuinely native (additive combination of the three original fields). It differs from all three. This gives the unique fourth corner. Conversely each rectangle has exactly four three-corner subsets of this signature. This also shows that the six global triple counts in question are separately divisible by four.

## Positive price on each actual axis and the improved 032 bound

Fix a trading difference q with s points on each shore P,Q and e edges per shore. For each oriented mark pair write E_i=P∪K_i, E_i'=Q∪K_i. For an exterior site let b be its number of P-neighbors and μ its number of K_i memberships. If μ>0 then **b≤2**, since the mark E_i containing this exterior site induces degree two. The following polynomial is therefore nonnegative at each physical site:
```
20−9b−15μ+3bμ+b²+3μ² .
```
At μ=0 it is (b−4)(b−5); at b=0,1,2 it is respectively 3μ²−15μ+20, 3(μ−2)² and 3(μ−1)(μ−2), nonnegative at every integer. For a 032 shore with e=0 and five exchanges the spectrum forces |K_i∩K_j|=3. The moments in the cited five-direction proof give 67 exterior sites, Σb=160, Σμ=85, Σbμ=160, Σb²≤448 and Σμ²=145. Their polynomial sum is at most −12, impossible. All e>0 already had at most four. Thus a true 032 can support **at most four** J17 exchanges, and its unordered repetition count B32≤(3/2)J17. From the previous 034 bound two one has B34≤J16/2.

For each of s=13,14,15, retain the **actual signed-label populations separately**, instead of discarding them on taking the maximum possible Σμ². Apply the previous first/second moments, integer square intervals, and the displayed polynomial to each composition. As |K_i∩K_j| for every pair is determined by its two labels, the number C of pairs with common-three cores is fixed by the composition. The verifier proves C≤n at every trading axis (n is its number of edges), and the following maxima for C by e, in the sense of valid upper bounds:

|squared length|e=0|1|2|3|all e≥4|
|---:|---:|---:|---:|---:|---:|
|26|4|2|1|0|0|
|28|4|4|1|0|0|
|30|4|4|2|1|0|

No assumption of equality or graphical realizability is made for any remaining population. An unoriented 026 pays for X, a 028 for Y, a 030 for 2Z. Using C≤n, or pricing separately by actual e, proves the three inequalities. The high-shell counts B34=X and B32=Y are exact rectangle identities, so their per-axis bounds can be used at the same time. The calculation is independent of any particular stress table of all 412 marks.

Reproduce: `python3 -I -B verify.py`. All finite tests are in the standard library, with exact integers; the F₇ charts are checked by explicit rotations and all signed label multiplicities up to the established upper bounds are enumerated.
