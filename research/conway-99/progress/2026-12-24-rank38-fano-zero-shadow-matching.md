# Actual Fano–zero-angle shadow matching and a whole-support angular price

Zhang, Yongxian

For rank 38, let X denote the odd nonsingular projective support of the five actual payer types and Y the odd singular support of the nonoriginal Fano lines, with cardinalities s,f. The [native point identity](https://github.com/mxym/math/commit/88cef19f4504cda23cd3b361b0ed3f5ee9f790f1) is n_X(K)+m_Y(K) odd at every one of the 2752 singular points K, where m excludes K itself. The [signed tangent detector](https://github.com/mxym/math/commit/c29ca8a670fadaeb428563682e25a09118a648a3) supplies an additional exact equation counting secants. The combination gives a geometric matching between **actual** Fano directions and angular neighbors in X, and an unconditional full-inventory price. These are not counts of unmarked local normal forms.

For 0≤f≤8, let k=min(f,8−f,4), let Z and T denote the numbers of unordered zero and tangent pairs of X respectively, and let P be the number of **noncollinear** unordered pairs in Y. Then

    2 Z + T + 6 P ≥ k s.

Thus for f=1 the true angular inventory must satisfy 2Z+T≥s. For f=2 it must satisfy 2Z+T≥2s if the two Fano points are collinear and ≥2s−6 otherwise. For f=3 and f=4 the corresponding lower bounds are 3s−6P and 4s−6P, at worst 3s−18 and 4s−36. The species magnitudes in the original atlas may be used alongside these quantities: s≤G020/2+G024/2+G026/2+G335+G337, f≤F*, with the published parity constraints. The angular terms here are actual pairs of odd projective directions, not separate independently available copies of a shell. We do not claim the 138 population coordinates already determine Z,T or a positive bound on f.

## The exact fixed-source relation

Fix x∈X and use norm-one normalized representatives, square roots of the selected type taken after an ambient similarity. Write a,t for its numbers of zero/tangent partners (inner product squared 2/1). For K singular in the parabolic five-space x-perp, let z_K count zero partners perpendicular to K, m_K the tangent partners whose radical equals K (these give identical projected circles), and h_+(K) the number of first-color transverse tangents at K. Counting n_X(K) as x plus good, zero, tangent partners and using that the transverse tangent count is even gives

    z_K + m_K + m_Y(K) + h_+(K) = 0 mod 2

at every K. Here (and below) true zero partners need not be orthogonal to x.

Suppose every tangent radical of x has even multiplicity. This is automatic when t≤6: odd roots have even open-neighbor multiplicity on Q(4,7), and one root's 56 neighbors cannot be covered by at most five other roots each having at most eight common neighbors with it. For each tangent group normalize its sources to y=x+λ e with λ≠0, fixing an arbitrary scale of its radical e. Let U be the set of roots where the product of the λ's is a quadratic nonsquare; the condition is independent of the scale of e, since the group size is even. Then |U|≤t/2. At K=e the group contributes m_K even. At K collinear with but distinct from e, the projected nonzero singular lifts are λ times the same vector, so their colors relative to the fixed test circle differ exactly by the quadratic character of λ. Choice of which color is named first changes no parity on this even group. Thus a group with nonsquare product contributes precisely the 56-point open neighbor set N(e) in Q(4,7), otherwise zero.

For each zero partner, orient it as y=3x+w. Then w∈x-perp, w²=6, and the K perpendicular to y form the elliptic hyperplane section E([w]) of 50 points in Q(4,7). For each Fano direction p not perpendicular to x, normalize p=x+v; again v²=6 and its contribution is the identical kind of 50-point section E([v]). A Fano direction p perpendicular to x contributes N(p). The map from a projective nonsquare normal to its elliptic section is injective (the quadric spans its hyperplane). After canceling identical 50-point sections across both *physical* inventories, let Γ denote the γ distinct surviving elliptic sections. Put D=(Y∩x-perp) symmetric difference U, a set of distinct singular roots. The 400 individual point equations above are precisely the binary equality of subsets of Q(4,7)

    XOR_{E∈Γ} E = XOR_{e∈D} N(e).

In particular, if γ+|D|=0 then the odd projected zero-partner and exterior Fano inventories are exactly matched and the true interior Fano set equals U. When the raw quantities satisfy a+f+t/2≤7 (with all tangent-root multiplicities even), this exact matching is forced, as follows.

## The gap in the reduced real populations

Every elliptic section meets a distinct elliptic section in one or eight points: these are plane sections of an elliptic quadric in its projective three-space. It meets N(e) in zero points if e lies on the section, eight otherwise: each of the eight generators through e meets the ovoid once. Two different open neighbor sets meet in six or eight points. A nontrivial binary equality thus requires at least eight total sets (50 and 56 are both greater than 6·8).

If exactly eight sets occur, **either all eight are elliptic sections or all eight are neighborhoods**. In fact each neighborhood's 56 points must then be covered separately once apiece by the seven sets each supplying eight; in particular no site of multiplicity ≥4 lies on a neighborhood. Any elliptic section tangent to another one would have at most 1+6·8=49 sites paid, fewer than fifty. Consequently all 28 pairwise intersections have size eight. Subtract half the total point incidences from the total pair intersections. The result is 224−(50γ+56(8−γ))/2=3γ. An individual point of even multiplicity h contributes C(h,2)−h/2, always a multiple of four. This forces γ=0,4,8. If γ=4 all high sites lie on the four elliptic sections and have multiplicity four. Exactly three must exist, paying four each. Any three common points of these four sections are noncollinear inside an elliptic quadric, so their projective plane lies in the four defining hyperplanes. Its section in an elliptic quadric, containing three points, is a full nonsingular conic with eight points. All eight would be common to the four, impossible. This proves the strict mixed gap: if Γ and D are both nonempty, γ+|D|≥9.

## Summing with multiplicities on the real X,Y

For x in the inexpensive case define p_x to count unordered exterior actual Fano pairs with equal elliptic shadow in x-perp. A fixed shadow has at most two distinct exterior Fano preimages: in the normalization x+v these are x+v and x−v. Hence f_out−2p_x singleton Fano shadows each require at least one actual zero partner when Γ=0, giving f_out−2p_x≤a. With D empty, f_in=|U|≤t/2. In particular f≤a+t/2+2p_x. Conversely an exterior Fano y can partner a zero source only at one of the two norm-one rays 3x±(y−x), so the assertion is more than a scalar count.

For a fixed exterior Fano pair sharing shadow one has representatives p=x+v,p'=x−v, v²=−1. Their span is hyperbolic, as p·p'=2, and contains x. Among the eight projective points of that hyperbolic plane, two are singular and only three of the six nonsingular rays have the fixed norm square class of X. Therefore Σ_x p_x≤3P, with no cost multiplied by an additional sheet of the field atlas.

Finally, for each x with t≥8 one already has a+t/2≥4≥k. If t≤6, the even-root condition holds. When a+f+t/2≥8, one has a+t/2≥8−f≥k. Otherwise matching applies and gives a+t/2+2p_x≥f≥k. Summing across X and using Σa=2Z, Σt/2=T proves the claimed single-inventory inequality. No upper bound on these actual pair supplies is asserted in the absence of a separate theorem.