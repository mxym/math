# Every eleven mixed participants force an actual 022, with a matching of C-keys per axis

Zhang, Yongxian

Take the first rank-38 [native J=1 two-pin regime](https://github.com/mxym/math/commit/37d0a9c85d3a28bb1ee2d05fae81dbabfc524400). In particular each genuine 018 line balances on the fixed 22-coclique C, with t=0,1,2,3 sites on either shore; distinct signed products have absolute value 0,1,2,3,4,7. Write I for an unordered pair in C and orient its participating fields positive on I. We count a mark (I,{f,g}) when their signed product is 7. Its output is the genuine unoriented 022 axis ±(f−g). The theorem concerns all such mixed marks, not just pairs of a given t.

**Demand from any eleven.** Set S to the sum of any eleven distinct participants at I, and use station d_x=(3I−A)e_x, D_I=d_p+d_q. For e_j the number of pairs at signed product j in this group (j=2,3,4,7), put T=S−4D_I+3·1_C−2·1. It is an integral charge-four field; D_I has charge two, 1_C charge minus two and 1 charge minus nine. Its norm is
~~~
T² = 40 + 6 e7 − 2 e3 − 4 e2 ≥ 44.
~~~
Indeed the translate squared is 634 by D_I²=50, D_I(C)=6, D_I·1=−22. Every participant has product 14 with D_I, zero with 1_C and 1. The inequality is the charge-four mass bound. Thus 3e7≥2+e3+2e2 even without casting the types separately; every eleven has a mark. More generally, summing all participants gives 2Σ_{f<g} f·g≥94m−590 at an m-pencil by exactly the same translate. Here T(C)=−2 for every m. At eleven and equality in the mass bound T is an actual nonpositive 444 with just two of its negative sites in C; a second possibility has cost 46, but neither is presumed absent.

**Supply: a simple matching, globally for each axis.** No cost-22 neutral field can be nonunit since shifting a double gives charge one of cost at most 17. Choose a sign δ of a fixed output. At each mark order its participants to have f−g=δ, without changing their positive orientation. Any fixed splitting of δ up to order and simultaneous negation gives at most one positive pair key on each common shore (positive C triples determine a t=3 field, as [proved previously](https://github.com/mxym/math/commit/e0dc393c4998c0017fd2c9e2e18f5cdfc4dc7349)); its two possible keys are disjoint. For two genuinely distinct splittings let f',g' be the similarly ordered fields. No two across the splittings have the same underlying line: in addition to direct cancellation, a reversed coincidence would give a third genuine 018 equal to 2f−g or 2g−f of squared norm 62, or the negated ordering of the same splitting. Since f·δ=11, g·δ=−11, the cross products satisfy
~~~
f·f'=g·g'=a,       f·g'=g·f'=a−11.
~~~
The signed spectrum allows only (a,a−11)=(7,−4) or (4,−7). If two keys share x, all four participants are positive there, ruling out −7 as the corresponding sum of norm 22 would have a positive double at x. The pair (7,−4) also proves that the keys cannot be identical: the two cross sources on that key would have signed product −4 rather than ≥2. It remains to rule out distinct intersecting keys I={x,y}, J={x,z}.

Both f',g' are zero at y. They agree there because δ(y)=0. A negative value contradicts the absence of opposition at product 7 between f and f'; a positive value would make f+g' have +2 at both x,y. In that case D_{x,y}−(f+g') has cost 50+28−56=22 in charge two and value +1 at x,y, impossible at mass equality. Similarly f,g vanish at z. Now
~~~
R=d_x−f−g'     is raw123,  R(x)=1,  R(y)=R(z)=−1,  R(C)=3.
~~~
Its cost is 23+28−28=23. No raw123 of C sum 3 with a unit positive can take negative values at two distinct sites of C, as follows.

* If genuine, R has six positives. At a C-negative, (A+4I)R=−2 forces at least two positive neighbors, both outside C. But with ≥2 C negatives and C sum 3 it has ≥5 C positives.
* Any negative double, after adding its station, gives charge two of cost 22 with +1 at the pivot; smaller values violate the mass bound. Any positive triple makes the field exactly its station, which cannot take value +1. A positive double at v gives R=d_v+F for a genuine norm-14 Fano F. Since C is native, F(C) is a multiple of seven. In fact F(C)=0 here (the J=1 Fano intersection result; see [fixed Fano and C](https://github.com/mxym/math/commit/52134a80e6c239e34a1b1df8e11432d599e1f334)). A coclique cannot contain two positive and two negative sites of F by its Fano incidence design, so C contains at most one F-negative. Now d_v(C)=3 at v∈C and −4 otherwise, forcing v∈C. Thus R is negative at at most one C site. This includes nonunit cases and assumes no absence of true 123.

This contradiction proves the matching claim. If δ has tδ marks on each C shore (it is balanced as a difference), every key is in its 22−2tδ zeros. There are at most 11−tδ keys. When tδ=0 the two source traces coincide on both shores, so both have type 2 and each splitting gives exactly two keys. Hence the uniform tariff is **min(10,11−tδ) marks per actual axis**; different axes can of course reuse the same C key. This does not bound all decompositions of a general 022 by this count.

**Actual global counting.** If m_I participants meet each key, the marked-pair graph on those participants has independence number at most 10. The total number of marks is therefore at least Σ_I β(m_I,10), where β(m,k) is the minimum collision count for m objects distributed in k bins (Turán). In particular it is at least Σ_I (m_I−10)≥54+2n0+2n3 by the published V=2n2+6n3≥2364+2n0+2n3. Also there are at least seven *line-disjoint* pairs having a mark: deleting both ends of a maximal matching of size M removes at most 12M total pencil incidences, and at most 4M+4n3 since a type-2 line has just two, a type-3 line six. The remaining total is ≤2310, so both 12M≥54+2n0+2n3 and 4M≥54+2n0−2n3. M≤6 would require simultaneously n3≤9 and n3≥15. This is a global lower bound for this narrower marked type only, not additive with other matchings. None of these bounds alone closes J=1.

Run `python3 -IB verify.py` for the small arithmetic check. The matching inverse above is a mathematical argument, not an extrapolation from the check.
