# Actual Fano/016 wedges almost double rank-38 norm-26 short-pair demand

Zhang, Yongxian

Use the [physical 026/337 projective pool and spherical short-pair certificate](https://github.com/mxym/math/commit/6e86cbb901839bf12fc67c7ccff0d379bec836b3). Let M=U026/2+B, counting distinct projective centers of squared norm 26, and E_r count unordered pairs with r=26−|x·y|. Write J for the graph-wide number of the bad Fano wedges defined below. Then on all of modular rank 38,
```
E_≤17 + (134317792098981323/371476398262439157) E_9
      + (88461177938783713/1485905593049756628) J
 ≥ (s M²−d M)/2,
s=10450837379341879613201/11881397705889402231668820,
d=33005474091518964097/990603728699837752.
```
J is at most (U026/2)·L018, and at most binom(L014,2)·L018, where L018,L014 count actual unoriented neutral lines. E9≤floor(M/2)·L018. If 018 is absent both extra terms vanish, regardless of 337. If also 337 is absent, the proven [U026≥138160](../2026-12-21-rank38-no018-no337-force026/README.md) gives at least **947916** different actual 026-line pairs at r≤17. The old unweighted joint-ball certificate gave 491158. There is still no full bound on the supply of those pairs. Nothing here proves absence of an entire rank.

## All actual intermediate centers at the two short distances

Choose any representative x of a projective pool vertex. Its r=7 and 8 neighbors admit the unique sign y with y=x−f and x·f=t, f²=2t, t=7 or 8. Such a short center f must be neutral and unit; any charged folded field would have cost 2t+11<33. Thus f is an actual Fano or 016, even in the mixed pool (in fact an individual such edge preserves the charge species after orientation). Different neighbors give different underlying f lines, since x·f>0 fixes their sign. Given two steps f,g of half norms t,u and scalar product b=f·g, let y=x−f, z=x−g. Here
```
y·z=26−t−u+b>0,   r(y,z)=t+u−b,   ||x−f−g||²=26+2b .
```
For positivity, the [016 angle bounds](../2026-12-24-rank38-016-joint-axis-and-frame.md) give |b|≤8 with 7 excluded for two 016s; distinct Fanos have |b| in {1,2,4}, now with [all orthogonal pairs excluded at every rank](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394). For a mixed pair the neutral minimum gives |b|≤8. At absolute 8 the shorter sum would be another Fano, requiring a sum of two Fanos of norm 16 (absolute product 6); at 7 it would be another 016, requiring two 016s to have absolute product 9. Neither is possible: the new line in either case cannot coincide with the old line by the nonmatching norms. Thus it suffices to admit mixed |b|=0,…,6, even keeping 5 as a harmless extra value.

For fixed endpoints orient y,z once to give positive product. Their actual difference g−f identifies the two distinct underlying short lines by [Fano/016 binary-support Sidon](../2026-12-24-all-016-sidon/README.md). Signs for either assignment of the lines are then unique, by real linear independence. The only two possible corner centers are x and x−f−g (reversing all field signs gives the same projective objects). The second has squared norm 26+2b, so it is not a further pool center unless b=0. This argument applies to the combined 026 and 337 pool, not just to 337, and never adds independent supply for the two short-step colors.

For an FF wedge b is ±1,±2,±4; r(y,z) is in {10,12,13,15,16,18}. Every such endpoint pair has at most one FF center. The last kind (b=−4) is J. Its other corner w=x−f−g has norm18, so its charge must be zero and x must be neutral, not a 337. Moreover x·w=12, w·f=w·g=−3, and w is a true 018. For fixed projective x,w the sign with product 12 is fixed and x−w=f+g recovers the two steps by Sidon. Conversely, fix oriented w then the Fano lines f,g: both signs are specified by product −3 and recover x=w+f+g. This proves the two upper bounds for J. The narrower FF row used below is therefore
```
sum_x binom(deg7(x),2) ≤ E10+E12+E13+E15+E16+J .
```
Counting just FF contribution never presumes these E are disjoint from the later joint wedge bill.

## A single weighted wedge bill

To the two step types t=7,8 give weights w7=5,w8=4. At x put W=Σw_t, H=Σt w_t over its incident steps. The projection inequality ||Σw_t f||²≥H²/26 gives the following for the sum over unordered distinct incident pairs:
```
2 sum w_t w_u(b+2) ≥ H²/26 + 2 W² − Σ(2t+2) w_t² .
```
For r(y,z)>17 one has b≤−2, so all such terms can be discarded on the upper side. For a fixed distance r, define τ_r as the maximum of 0 and (b+2)w_t w_u(1+1_{b=0}) over the three allowable color-pairs with b=t+u−r and the absolute-angle sets above. Because endpoints identify the two lines, τ_r is an upper bound **once per endpoint pair across all colors**, even at orthogonal steps. Thus twice Στ_r E_r bounds the total left side, while the right retains each center's incident steps. In particular the possibly negative discarded contributions are never demanded as supplies. The factor of two on the endpoint sum is from the displayed doubling, not from counting opposite projective representatives.

Write A_r=2 E_r/M (take M>0). Apply the integer tangents W²≥79W−39·40, H²≥587H−293·294 separately at each actual center. The resulting known nonnegative affine form, with means over centers, is
```
sum_r A_r [τ_r−158w−(587/26)rw+(2r+2)w²] ≥ −2·39·40−293·294/26,
```
where w=5,4 at r=7,8 respectively, zero elsewhere. The FF bound, using binom(m,2)≥4m−10, gives
```
sum_r A_r [1_(r in {10,12,13,15,16})−8·1_(r=7)] ≥ −20−2J/M .
```
Both inequalities concern the same actual A_r. Taking their nonnegative linear combination with the original real/finite Gram forms is valid; no additive interpretation for duplicate endpoints has been assumed.

The independent standard-library verifier regenerates the five PSD finite matrices on all 16856 norm-five vectors, ten real/finite product kernels, the actual angle table, and both wedge coefficients. In each of the 25 permitted off-diagonal angular/residue cells the full priced expression is at most 1_(r≤17), except r9 where the explicitly reported positive surcharge is allowed. The diagonal, constants, and final ceil of **102386913169545884873273393465/108012706417176383924262** at M=69080 are checked exactly; the right side is increasing thereafter. Run `python3 -I verify.py`.