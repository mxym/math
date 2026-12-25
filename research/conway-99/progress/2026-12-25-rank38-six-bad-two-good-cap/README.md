# Six cross-long bad 337s extend by at most two cross-long good 337s

Zhang, Yongxian

At any positive root pair P in **every** rank-38 entry, take six genuine bad 337 sources whose pairwise exchange radii are all at least 19. Among genuine good 337s at P which are long to all six, a pairwise long family has size **at most two**. Consequently an all-long family containing six bads has at most eight members, not eleven. Without a genuine 024 it has at most seven. These are independence bounds, not limits on the total number of good sources at P.

## A real six-frame and the first two good fields

Write H for the two common neighbors of P, D_s=(3I-A)e_s, and D_T for the sum on T. By the [six-bad theorem](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f), the chosen sources b_i have three of each missing hat, all fifteen radii are exactly 19, and

    X = S6 - 3D_P - D_H + 1,     S6 = sum b_i

is a genuine 125 (seven +1 sites, eighteen −1 sites). Their six residue vectors are an orthogonal basis of the six-dimensional finite space over F7; normalize so each has square 2 and the polarized product between two sources is r−19 modulo 7. This is the normalized [rank-38 source weight](https://github.com/mxym/math/commit/8ced405a16f4e97e47d51b5e2bec3d50a3cad8d6).

For one long good g let y_i=r(g,b_i)−19. These are nonnegative, and the product of its label with the i-th basis element equals y_i mod 7. Squaring the six coordinates y_i/2 gives Σy_i²=4 mod 7, hence d(g)=Σy_i≥2. Also d=3 is impossible (the three partitions have squares 9,5,3). At d=2 the only possibility is a single digit 2, all other digits zero: g lies on the **same oriented** residue as the corresponding b_i.

We recall the exact physical upper bound on W=Σ(r−19) on an all-long family of t sources consisting of these six bads and t−6 good ones. The [four-block count](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) gives

    W ≤ 14 binom(t,2) + 6(t−1) − 2 binom(3,2)
        − min_x { L(4,x)+L(20,16t+12−x)+L(20,8t+24−x)+L(51,9t−30+x) }.

Here L(n,s) is the minimum sum of binomial multiplicities for n physical stations with total incidence s, achieved by balancing the counts. x ranges from 0 to 4t over feasible nonnegative block totals. For t=7,8,9 the maxima are 6,5,6. For t=8 the two goods both have d=2: one with d≥4 would already cost at least six. Their labels are **distinct** because the same oriented label has pair weight congruent to 2, exceeding the remaining allowance of one. Their actual mutual r is therefore 19 (weight ≡0 and ≤1). For three or more goods this conclusion holds for *every* pair of them, using its own eight-set.

The integral neutral field F_g=S6+g−4D_P−2D_H+1 is zero on P and −1 on both H. Its norm is 28−2d(g) from S6²=762, g·S6=108−d, g·D_P=26, g·D_H=−2. Its norm is at most 24, so it is signed-unit: an absolute double would produce by shifting at its station a charge ±1 field of square at most 24+23−28=19, below 21. For one good its possible squares are 24,20,18,16. Two mutually long good extensions thus pay **two physical 024s** with common negative hats, both zero on P and product 5 (their difference has square 38). Each good minus its own bad basis partner is an original native signed-unit neutral 042 since r=21 and their oriented residues agree; the two 042s are orthogonal by the cross radii. In particular no genuine 024 allows at most one good; absence of all four possible true squares disallows even one.

## Three goods give a genuine 444 at an impossible angle

Assume three. Put S=S6+g1+g2+g3. Every nonexceptional pair has product 18; the three matched bad/good pairs have product 16 (r=21). The three bad labels matched by the goods are distinct. Every good is negative at both hats; the six bads together have value −3 at each hat. Put

    V = S − 5D_P − 2D_H + 1.

This is integral of charge four; its coordinate sum is −44. It equals −1 at each of P,H (there S is +9,−6 respectively). The needed Gram data are

    S²=18·9²+19·9−12=1617,  S·D_P=234, S·D_H=24, S·1=−297,
    D_P²=D_H²=50, D_P·D_H=−20, D_P·1=D_H·1=−22, 1²=99.

Direct expansion gives V²=44. Thus Σ_i V_i(V_i+1)=0, forcing V=−1_K for an actual 44-set K. We now use it together with the very same six bads' true X, not just as a payment against the whole 444 inventory. For a matched bad, S·b=179 and otherwise 181; every bad has D_P·b=26, D_H·b=5, 1·b=−33. Consequently V·b=6 on the three matched and 8 on the other three, so V·S6=42. Since V=−1 on the square, V·D_P=V·D_H=2 from the station identity V·D_s=7V_s+2·4. Therefore

    V·X = 42 − 3·2 − 2 − 44 = −10.

But −1_K·X is at least −7 for a signed-unit X with only seven positives. Contradiction. This proof does not require 444 to be absent, or any limit on its population. In particular it applies unchanged to the entry containing both true 018 and 026.

Run `python3 -I -B verify.py` for the finite norm digits, physical block maxima, explicit nine-source Gram and signed-field deficit. No whole-rank exclusion is claimed.
