# Excluding a two-actual-point Gram form under balanced 19-pencils

Author: Zhang, Yongxian.

## Result

Let X be a 118-cap in PG(6,3) with these three properties.

1. Hyperplanes have size at most 46 and projective four-spaces have size at most 19.
2. Each four-space of size 19 has pencil widths 46,43,43,43.
3. Every solid (projective three-space) in any hyperplane of width at least 45 has at most eight cap points.

Then its Gram matrix S cannot be aaᵀ+bbᵀ for two distinct **actual points** [a],[b] of X. Gram means the sum of xxᵀ for arbitrary nonzero representatives of cap points; both choices give the same term over F₃. This does not rule out a form of the same rank with other representing vectors, arbitrary 45-sections, or all 118-caps.

The point of the proof is that the common-point tests of mxym/math fa7dc7ed4c8094e5c69e912554e4d337afa7b81b work **after deletion** even when the removed point belonged to the chosen hyperplane. We give the transfer rather than invoking that note's narrower statement outside its hypotheses.

## A 117-point transfer lemma

Let Y be a 117-cap and [b] a point of Y. Assume:

* its Gram is bbᵀ, and all its four-spaces have size at most 18;
* every hyperplane through b has size at most 45 in Y; when of size 45 it meets every solid in at most eight points.

Then there is **no** 45-section G through b with Gram bbᵀ.

Suppose otherwise. Set G at infinity, with b=(b₀,0), and write the exterior points as (x,1). There are 72 such points. Comparing the blocks of the two Grams gives Σx=0 and Σxxᵀ=0 over F₃. In the vector quotient by b₀ their images form a set L of 72 distinct vectors: a repeated vector would give a forbidden secant through b. The origin need not be absent. These projected labels still have both moments zero. Hyperplanes through b have widths divisible by three since their normals evaluate to zero on the Gram.

By local Hill containment (add49445486c2b428dcb3683525174fd72d747e7, hill44 component SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490) and the 45-subset classification of 1d44672d654a9d98e9f58776f1d36d38206d8190, G has rank-one type with common 18-cut point b. Its 121 projective quotient normals have cut sizes h=18,15,9 with counts 44,66,11. For a normal p let nᵢ count labels of L at p·y=i. The other three hyperplanes in that pencil have widths h+nᵢ. The following checks specify exactly why the prior finite lists apply.

1. **Uniformity.** At each 18-cut another 45-section is impossible. Such a section also contains b, has the required Hill containment and four-space bound, and the two remaining rays would need 117−18−27−27=45 points in total, exceeding the bound 42 of 2db5593d4e13f0815ca68272076e45c6ec20d687. Thus all three other widths are at most 42; they sum to 117+3·18−45=126, so all equal 42. The 44 triples are therefore (24,24,24).
2. **Moment and edge tests** (b54c9edf5eb18c0560638f8fa52ccd8624f10833). The odd and even lifts use only these 44 triples and the projected moments. Distinctness is sufficient for Parseval. Neither the location nor absence of zero in L is needed. For h=15,9 the upper bounds are 45−h, namely 30 and 36, unchanged. A forbidden edge gives a Y-four-space with 7+12=19 points directly. The 308 edges, all triples, Σe=76 and the 16-dimensional residue list therefore apply. We do not use any count involving opposite labels relative to a distinguished origin.
3. **Fullness and Gram** (651c016bef8f82ce820c6bd5ae49490380fa7a41). Full means h+nᵢ=45 in Y, without any requirement on the index i. Every such section through b has the two classification hypotheses. Its Gram is zero or t′t′ᵀ for an actual point; in the latter case t′ belongs to G since 45−h≡0. The line test uses precisely the intersection with G and the projected counts. The all-zero residue vector is represented by b. The two orbit transports do not fix an exterior label. In particular do **not** discard the eleven no46 profiles per orbit at this step.
4. **Simultaneous cells** (75f20c625e376ff669b10d0a4f9d6fc94b1d636e). Each tested four-space contains b; the simultaneous four widths sum to 117 plus three times its size, which is at most 18 for the four-space. With a full member the residue and size tests on that member are unchanged. When the four-space has 18 points the other three members all have 42 by step 1 applied to the full member. Thus the preceding lists reduce to the same 160 and 620 necessary energy lists for profiles permitting fullness.
5. **Inversion** (fa7dc7ed). Both the full-phase filter and the separate residual plane proof allow an arbitrary translation of L. They use the identity 8+Σₚ(n_{p·y}(p)−24)/3=27·1_L(y) at every cell y, with either 0 or 27 allowed even at zero. The former rejects all reconstructed profiles from the 160 and 620 lists; the latter rejects all eleven remaining profiles in each orbit. No further conditions on the 72 exterior labels or an extra cap point are imposed.

This proves the transfer lemma with the existing finite inputs and no new enumeration.

## Application to X

Assume S=aaᵀ+bbᵀ. At a normal n of a hyperplane of width w,

    (n·a)²+(n·b)² ≡ 118−w   (mod 3).

As −1 is nonsquare in F₃, widths 43 and 46 force both a,b to be present. Every 19-cut contains both points by intersecting its pencil. Thus Y=X∖{a} has four-space maximum at most 18, Gram bbᵀ, and all its hyperplanes through b have widths divisible by three and at most 46, hence at most 45. Any such section of width 45 inherits the solid bound from a 45- or 46-section of X. The transfer lemma applies.

Suppose H has width 46 in X. Set G=H∩Y and G′=(H∩X)∖{b}. Both have 45 points, satisfy the solid bound and have four-space maximum at most 18, since removing either point breaks every 19-cut. Apply the two-spectrum theorem to both. If the Gram of G were zero then the Gram of H∩X would be aaᵀ, while its expression from G′ is bbᵀ or bbᵀ+uuᵀ with u∈G′. The former is unequal since a,b are distinct, and the latter has rank two since b,u are independent. The same argument applies to G′. Therefore

    Gram(H∩X)=aaᵀ+ttᵀ=bbᵀ+uuᵀ,    t∈G, u∈G′.

The two column pairs are bases of the same plane, the image of this matrix. If [b u]=[a t]P then multiplying by a left inverse of [a t] and its transpose gives PPᵀ=I. The only norm-one vectors for the standard bilinear form on F₃² are the signed coordinate axes. Hence b is projectively t, not a. Consequently G has Gram bbᵀ and contains b, contrary to the transfer lemma.

So X would have no width 46 and hence, by its pencil hypothesis, no 19-cut. But every 118-cap has a four-space of size at least 19: if all four-spaces had size at most 18 then 977bec411913bbafca5c80ba271e1417ec586772 forces a solid of size at least nine, while 92162703444d8415f28a9fb41fb99e075b82ef40 excludes that alternative under the same bound. This proves the result.
