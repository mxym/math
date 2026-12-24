# Rank 38 with either 020 or 024 absent: a three-inventory lower envelope

Zhang, Yongxian. Let B=G337 be the number of physical positive-charge 337 fields. Put F=G026/2, J=G022/2, the **raw unoriented** axes at costs 26 and 22. The first can contain nonunit axes. The second is entirely unit but does not require empty induced shores. The following simultaneous inequalities hold without bounds on the other shell populations:
```
only G020=0 assumed: B+F+J≥2286,   B+F+100J≥21887;
only G024=0 assumed: B+F+J≥1635,   B+F+100J≥17808.
```
Thus even forbidding 337 and *all raw* 026 does not mean that these large faces have been excluded: it forces at least 4,572 directed genuine 022s on the first, 3,270 on the second. Conversely if J is small the other two physical shelves must compensate. No small budget is imposed on 016, and J is not assumed zero or small. These are necessary restrictions, not proof of nonexistence on either face.

## Actual count conventions
We use the complete graph-wide angle classes of the two antipodal populations of real 016 and 018, with n=G018/2, D=G016/2. Distinct actual 018 pairs have absolute angles 0,1,2,3,4,5,6,7,8,10. Angle 9 is excluded at all ranks and larger than 10 is impossible. Unordered counts are denoted a_t. The 016 counts t_j and the cross-population counts x_j use the complete lists in the [previous physical all-angle proof](https://github.com/mxym/math/commit/d3298cb04cb95ab6c1e72c42b2983d5541e1adc0); the 016/018 cross-angle 9, in particular, would produce a 016 sum decomposition of a true 018, contrary to the 016 angle-seven exclusion. Missing 020 removes a_8 and t_6; missing 024 removes a_6 and t_4. Each of the thirteen physical four-source boxes is a *single* count W (with native labels on 028 collected on the same physical axes); absent costs and the already excluded (16,16,40) are discarded. Raw J is recovered from the previously proved all-inventory scalar identity
```
J = 8n−28294−(7G014+7G020+G024)/4−G333−G335/2 +D+F/2+B/2 .
```
The [mixed physical normalization](https://github.com/mxym/math/commit/6b46fc5c07a22a81522a0edc30344ea61febafef) covers nonzero 016,026,337. We do not identify true 026 angular pairs with four-source boxes.

## Local prices used here
On an actual q shelf let e_q be its number of 018 splits and let r,u be the numbers of unordered pairs of these splits which are red or nonred. Here red means one of the two remaining box axes costs 16. The [signed lift](https://github.com/mxym/math/commit/1cceda647aed1dbb0447c0a629213c10eafa3418) gives red degree ≤12 and forbids red K4. Thus r≤6e_q and 3r≤e_q², equivalently e_q+2u−r≥0. Deleting one endpoint from each nonred pair gives e_q≤3+u. Also 6u+3e_q≥e_q²≥2k e_q−k² for any integer k. If q=026 and 020 absent no red triangle is possible: the positive case requires cost20, and the negative case would give cost q−6=20. Thus on that shelf e_q≤2+u, with every nonred pair a (22,24,26) box. The positive mass of angle t=0 over all physical q of cost 36 would be 2a_0, not a_0; the attached program retains this factor where it generates red rows at 36 (none of the four prices uses one).

Let A=18−s/4 and J2=e_q^{−2}Σ_(ij)(u_i·u_j)^2 for half-splits u_i=x_i−q/2. For the unit 020/022/024 shelves, the [actual support/edge frame](https://github.com/mxym/math/commit/98a0c2bafa25911257c2539a15fe5985ec2df7d8) proves J2≥25/4,63/10,63/10 respectively. Other shelves have the ordinary bound J2≥A²/43 without a unit assumption. If the maximum absolute nonred half-product is h and every red product has absolute value r', then for n_q=e_q>0 the twelve-degree bound directly gives
```
(J2_lower−h²)n_q ≤ A²−h²+12(r'²−h²).
```
For cost 022, h=3/2 on no020 and 5/2 on no024, r'=9/2, giving whole-shelf maxima 91 and 6360. For cost 026 on no020, h=1/2 and r'=7/2 give 97 with no restriction on nonunit 026. Each new cap M gives both Σ n_q≤M L_s and Σ_q 2C(n_q,2)≤(M−1) a_((36−s)/2). The left sum is the same physical box inventory with multiplicity of s as appropriate.

Finally every actual 016 has ≤19 such 018 decompositions; if there is no 020 the same-axis e12 sector permits ≤1, hence the total is ≤17 per individual 016 (two different e12 splits would produce an actual norm-20 difference of their disjoint ten-site tails; [two-tail proof](https://github.com/mxym/math/commit/f70f880a22f45a7e1e0092536b3f45bb6a384ea1)). This cap and its associated n_q(n_q−1) bound are used; they are not an unproved extra 026-angle to box injection.

All remaining inputs are from the earlier [all-angle and signed harmonic pricing](https://github.com/mxym/math/commit/d3298cb04cb95ab6c1e72c42b2983d5541e1adc0), [016 Sidon](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e) and [19-split theorem](https://github.com/mxym/math/commit/a0c64aa66c95bceaf8bfdf835fbc973a94558496). This includes the real 44-dimensional two-population harmonic quadratic and degree-four anchor, exact physical angle cardinality tangents, native/nonnative 020/024 finite-space projector rows and the cited independent-replay 138-coordinate original atlas.

Run `python -I verify.py /path/to/atlas-and-unres` with prices.json beside it. The script checks the two input hashes and all 174 or 175 coordinates, including the constant, using fractions only. The (positive,signed) counts for weight one are (70,20)/(70,52); for weight one hundred they are (74,36)/(63,25). None uses a numerical feasibility conclusion or a provisional graph.
