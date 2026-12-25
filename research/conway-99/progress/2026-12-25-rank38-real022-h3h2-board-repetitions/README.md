# A shared physical 022 high–satellite board can repeat only through a genuine 016; at most 36 mother boards per physical 022

Zhang, Yongxian

On the rank-38 seven-mark face, consider *two actual* signed-unit 337 fields with the same two nonadjacent nonblind positive points and physical difference f of norm 22. The shores of f are independent, each of size eleven. Consider the adjacent height-three high x and height-two satellite t of the [unmarked receiver](https://github.com/mxym/math/commit/640abf5a416c1e640089b3f60f0bab99f3fa14ea). The following count does not multiply all raw 232s by all 022s:

* At a fixed physical unoriented f there are at most **36** possible **boards** (P,x,t), not necessarily that many actual 337 source pairs.
* If two distinct source pairs use the same such board, the second direction between their identically oriented starts is necessarily an actual signed-unit **016**. No 014,020,022,028 repeat is possible. A strict certificate leaves 19 necessary 016 root-height settings out of the original 224. A surviving setting is not a graph or even a realized repeated source.
* On the seven-mark face, a fixed such board accounts for at most five actual unordered source pairs (including the first). This bound is for *all* its 232/335 receivers jointly, not per receiver. The corresponding coarse numerical cap 180 per actual 022 is not an exclusion of a whole rank or even of this source class.

## Fixing the four real points

Use the [H3–H2 isolated old negative edge](https://github.com/mxym/math/commit/8465cf398a4018b7960709e13a8ad24ec5a8848d). The old positive roots p,q both see x. The satellite t sees only p, which is the unique common neighbor of x,t; p is t's mate inside the matching N(x). Both centers are common negatives and their only other common negative neighbor in either old source pair is each other (here “common” means negative at both ends of the exchange). The induced four-site edges are px,qx,pt,xt. Write h for the f-height at each external site (equal counts to the two sign shores). With b an old 337 source, the charge-four field d has outside coordinates h−2−b and is −1 on the 022 support. Its value at x is 2, at t is 1. With d_v=(3I−A)e_v, the unmarked receiver w=d−d_x−d_t has charge 2, norm 32 and no entries greater than one (unit 232 or a single negative double). Hence at p,q, w equals h(p)−1,h(q)−2, respectively. Both are nonblind, so h(p)=1,2 and h(q)=1,2,3. All f-heights among the eight exterior neighbors of x sum to 22−5·3=7 (apply the SRG identity A²=12I−A+2J to one shore and subtract the four opposite signed neighbors for each of the three near points). Removing t leaves h(p)+h(q)≤5.

No ordinary point besides x can have d≥2: d−d_x of charge 3 norm 49 is already +2 at t, so a second such site would give a charge-one field of square at most 49+50−2(20+20)=19 by subtracting both stations, below the floor 21; d at a distinct point does not decrease when d_x is subtracted. The positive roots have h≤3. Thus there is no exterior height four (the general height bound is floor(22/5)=4), and an exterior height-three point other than x can be only an old zero or a positive.

## The 36 physical mother boards

If no such board exists we are done; otherwise the preceding global height-four absence holds for this f. Among 77 exterior vertices the sum of heights is 110 and the sum of binomial(h,2) is 44: count exterior neighbors of each signed vertex and common neighbors of the 55 same-shore pairs, which have exactly two common neighbors each, including 11 times six opposite-shore pairs. Thus if there are H height-three vertices, there are 11−H blind vertices. At a possible high x with z blind neighbors, k=8−z of its exterior neighbors are nonblind, of total height 7. There are at most min(k,7−k) possibilities for t (height two), then its mate p is fixed and at most k−2 other choices for q. If k<3 or k>7 the contribution is zero. Also z cannot exceed the total blind population and the sum of binomial(z,2) over *all* H highs is ≤2 binomial(11−H,2) by actual blind-pair codegrees. For H=0 through 11 the exact upper budgets from these few integers are
[
0,6,12,18,24,30,36,32,24,8,0,0.
]
They count board choices, never multiplicities of old source pairs on a board.

## A repetition is a true marked rectangle

Orient f once, so identically oriented starts have values −1 on the same shore and 0 on the other. Distinct starts at fixed P differ by signed-unit g, with support disjoint from f. All four ends are real 337s: b,b+f,b+g,b+f+g. Put |g⁺|=|g⁻|=s. Write M=supp f, U=supp g, C=the common negatives in all four, O=common zeros. Both g-heights at x,t are zero because the starts share the complete old sign pattern at both links (outside M they have just the stated old positives, x/t and zeros); x,t are in C. No other C or U site is adjacent to x or t. The two common neighbors of p,q are in C by the no-true-026 old-root theorem. The [two-root rectangle count](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-21-same-positive-337-low-contact-single-use) yields 7≤s≤14, h_f(v)+h_g(v)≤4 for v=p,q, and 11+s≤17+their combined four heights. This is a true signed-unit g, so the seven-face absence of signed 018/024/026 removes s=9,12,13. Write (a_p,a_q,c_p,c_q) for those two f-heights then two g-heights. The general g-height floor(2s/5) at its zeros follows from the four or more opposite neighbors inside the support at each signed site and the SRG two-step count. These are precisely the 224 coarse settings tested.

The eight vertex classes are p,q,x,t,M,U,C minus {x,t},O, of sizes 1,1,1,1,22,2s,22−s,51−s. Use bits 1,2,4,8 for adjacency to marked p,q,x,t. Among the 95 other points the possible masks and populations are
[
0:50,quad 1:11,quad 2:10,quad 4:10,quad 8:11,quad
3:1,quad 6:1,quad 10:1.
]
Indeed each marked adjacent pair in the triangle pxt already uses its one common neighbor. Of the p,q common points x is marked and one remains; q,x have one common point and q,t have x and one more. These three ordinary double memberships cannot coincide by the triangle-pair saturation. The singletons follow from degree 14. Mask 3 belongs to C. No mask seeing x or t belongs to ordinary C or U.

At any site let a,b count f,g shore neighbors: on their respective moving supports they count the degree in the *same-sign* shore, and elsewhere the equal external height. With eta the number of old positive neighbors, the degrees into M,U are 2a+4[site in M] and 2b+4[site in U]. The degree into the whole C is 10−a−b at a root, 6+eta−a−b at an O-site and 2+eta−a−b elsewhere, by choosing a negative corner and the 337 field equation. The U same-shore degree is ≤3: any U-site can be made negative with η≤1 in a corner, where it has exactly 2+η negatives. The ordinary C column degree omits the adjacent marked x,t. Nonnegative integral degree vectors bounded by class sizes and these facts are a relaxation containing every physical column.

For classes i,j of sizes n_i,n_j and a physical column at v with degrees d_i, the sums of the class counts are prescribed, class-pair edge imbalances vanish, and
[
sum_vig(d_i(d_j-[i=j])+[vin i]d_jig)
 =2n_i(n_j-[i=j]).
]
This last identity follows directly from A². Include the eight ordinary mask counts and subtract the four marked columns, whose heights are specified. Each row array in integer_rays.json is a multiplier nonnegative on every remaining candidate column. Strict negativity at the prescribed right side is a literal integer contradiction. Run `python3 -I -B verify.py` (standard library only). The 20 integer multipliers cover exactly 205 of 224 settings. The precise other 19, all s=8, are listed in verify.py; this statement neither presumes their realizability nor rules them out. None of the integer multipliers uses conditional rows about a specific 232/335.

## Physical multiplicities at a board, summed over its receivers

For each distinct actual pair i at this fixed f,P,x,t form w_i=d_i−d_x−d_t from its identically oriented source. These are all perpendicular to f, are charge two of norm 32, and w_i−w_j has norm 16 by the rectangle result (the sign is immaterial). Distinct pairs give distinct w_i. The scaled projected Gram 9u·v−11a(u)a(v) in the [original six-dimensional rank-38 residue space](https://github.com/mxym/math/commit/5065c5800267bbfb8f4c91047ba75bc6056f60ea) has diagonal 244 and off-diagonal 172, since w_i·w_j=24. Six would have Gram 72I+172J, with determinant 72^5(72+6·172) not divisible by 7. They lie in the orthogonal complement of the nonisotropic f (scaled square 198), of dimension five. This proves the conditional five-source cap. An unsigned original source pair has only one start for the chosen orientation, so there is no orientation factor.
