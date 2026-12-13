# The width-at-most-48 branch at size 118: no nine-solid, a single 19-cut profile, and rank one

Author: Zhang, Yongxian.

Let X be a cap of size 118 in PG(6,3), and h its maximum hyperplane width. A solid has projective dimension three, a cut has dimension four, and width is the number of points of X. Mark a hyperplane if it contains a nine-point solid. Throughout suppose **h≤48**. All commit references are to mxym/math. We use earlier local computations, not a new exhaustive search.

## 1. No nine-point solid

At size 118 the following are available:

* No solid has width above nine (9c7b21213266e25a8e82eb2ea91e4128d77532de). No cut of width at least nineteen contains a nine-solid (6f54604c8482bd552f23b70989891282244d06c3 and 159e902e6994813f1d06b7287a688b1244bc9c62). Call this last property P.
* No cut has width above twenty by P and the local completion in commoncut (add49445486c2b428dcb3683525174fd72d747e7); a 20-cut would force a hyperplane of width at least 49 by 439091f0e39dec87f5ff8bc831d27db9673be92f. Thus all cuts have width at most nineteen.
* Every nine-solid belongs to a hyperplane of width 44 or 45 by b152b2a70f5cc4c29b11ef2f01eca21f2632c840, using this cut bound. No hyperplane of width at least 45 is marked by the first part of 0a927c2e57feb82efcb97355acb1e749f6379f56 (not its application assuming h≤46).

Suppose some marked 44 contains a 19-cut K. The pencil on K has four widths summing to 118+3·19=175. No member can have width 47 or 48: by 7b6a8df6c001b8de3d6b42b1a6af27b45c382a6d, which includes the reduction at 19890b62fd7ad0171e12eef5e971ffc4e2f6e177, every other member in that case would have width at most 43. Thus this **one pencil** has maximum width at most 46.

The main marked-triple theorem in PROOF.md of 5066cf2628e2afea27e4f4df004278ee8605b3c6 assumes a 118-cap with no cut of width ≥20, property P, and no marked hyperplane of width ≥45. It forbids three members of width ≥44 including a marked one. We do not invoke that file's later application at h≤46. Hence our marked 44 has at most one other companion of width ≥44. Since 44+44+43+43=174, the only possibilities are

    46,44,43,42     or     45,44,43,43.

The main theorem of 82d1201c486d95b6236bc93b62f2fc474d8be54f excludes the marked 44 in both patterns. Its hypotheses are no cut of width ≥20, no 19-cut with a nine-solid and no nine-solid in the indicated width-45 or width-46 companion. These hold. It does not require a global maximum of 46.

Therefore **every marked 44 has maximum internal cut width at most eighteen**. The local classification in 0a927c2e now gives its 16 presentations in sixteen.txt, SHA-256 b0e9e8314cc7532705e4ea986d633d90c179333ee25debb7dd830dde055b4441. This is a classification of the marked 44 with its specified nine-solid: through the solid the four cut widths are 18,18,18,17 by P and their sum 44+27. No assumption about the widths of other hyperplanes is used in producing these 16 rows.

If a nine-solid J exists, take it as the common solid. The following are the **local panel tests** in 3022a8da1f42c9c6a187b08d00fca563e7301a63, not a reuse of its hypothesis h≤46. They need:

1. the 118-point total, J of size nine, the solid bound nine, and every cut on J of width at most eighteen;
2. at least one hyperplane of width 44 on J and none larger on J;
3. all 44 members on this very J covered by the marked 16-row list.

Indeed, in the quotient plane on J let the 13 point deficits be 18 minus cut width. They are nonnegative and sum to eight. Hyperplane widths on J are 45 minus line sums. For two lines of sum one the common axis has eight or nine points off J. The six remaining rays require 47 or 48 points respectively, whereas the local 213 aligned two-panel tests give upper bounds 43 or 44 respectively. If just one line has sum one, the 468 quotient configurations force at its deficient point an axis of size eight off J, a second panel with the other three banks of sizes 9,9,8, and six remaining banks each of size eight. The complete second-panel search at 3022a8d, with the solid bound and the same fixed axis, rejects every such extension. That search does not put a maximum of 46 on any unrelated hyperplane; even its 31 final cases are rejected by local conflict bounds after fixing one point. These cases exhaust the lines of sum one. This contradiction proves that every solid has width at most eight.

## 2. Every 19-cut has widths 48,43,42,42

We first spell out the crossing consequence used here. For any actual 19-cut, the widths sum to 175, so its largest member has width ≥44. With the solid bound eight this member lies inside a Hill 56-cap (hill44 in add49445). The cut in the parent has size 20 since the parent widths are 11 and 20; keep the actual nineteen points, **not** their auxiliary completion. The local lemma of 214d7cec3210e05c0e0932c12b3f656564011760 applies to each width-43 member: it needs that actual punctured section in the same chart, internal cut bound nineteen, and solid bound eight. Its extension by exchanging 24-subsets applies to larger members. Consequently every member of width ≥43 has its off-cut labels in a signed translate of the same A of size 36, in one chart of the common cut.

Three such members are impossible. If all four qualify, the four losses from 36 total 144−(118−19)=45, below the signed119 four-bank lower bound 48. Otherwise let w≤42 be the fourth width. The three individual losses are ≤12 and sum to 108−(99−(w−19))=w−10≤32. The fourth bank is nonempty, since w≥175−3·48=31. Exactly as in the local crossing application of 214d7ce, signed119 covers all signs and translations, for individual losses up to 13 in Δ and 12 in Γ. Γ has no first cover of size at most 32. In Δ all first covers of size u≤32 have u=30,31,32; even with 32−u further deletions the three matching tests forbid any fourth label. This is the local part of signed119 (SHA-256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b), also bundled as crossing.tar.gz at 214d7ce. The fourth bank's positivity, not a bound of 46, is what is needed here.

If this pencil had all widths ≤46, avoiding three widths ≥43 leaves just (46,46,42,41) and (46,45,42,42): the two smaller widths are at most 42 and the two larger must sum to at least 91. Apply only the **local** puncture46 lemma (SHA-256 eb9bdaa074061e29b413022fd660abe2b698ab31958113f78232ba7d5f4301e9), as in c1cca1edf560da89e161c2891263e87070e6de32. On the two larger members absorb signs and shifts by independent transverse lifts; the two deletion budgets are (9,9) or (9,10). If their sum is b, the two remaining sizes off K are (23,22) or (23,23), both at least b+4 in each case. The lemma forbids this in either order. Neither the global 119-cap application nor a global maximum of 46 is assumed.

Finally, in a pencil with a 47 or 48, 7b6a8df gives the possibilities (47,43,43,42), (48,43,43,41), (48,43,42,42). The first two have three members of width ≥43. Thus every 19-cut has the third profile, as asserted.

The **one-section saturation** in cover45, SHA-256 252b8ef3a9c58a16a64a862810255f6f263113a4de0cff36585124e77cf9ce3d, gives a cut of width ≥19 inside every section of width ≥46 with solid bound eight. Otherwise take 45 of its points: the covering certificate supplies an 18-cut through each extra point in that section, contradicting the assumed internal upper bound of eighteen. It follows that widths 46 and 47 are absent and every 48 contains a true 19-cut. Since 3022a8d independently establishes h≥47, here h=48.

## 3. The ambient Gram matrix

Let H be any width-48 hyperplane and choose linear coordinates with H at infinity. Write its cap points as (u,0) and the 70 exterior cap points as (x,1). Take a single affine translation to make Σx=0; this is possible since 70=1 in F₃. For each normal p of a true 19-cut of H the three exterior evaluation counts are 24,23,23 in some order, by §2. Their first moment is zero; the singleton excess over 23 therefore occurs at evaluation 0. Over F₃ one gets

    Σ_x (p·x)² = 46 = 1,     Σ_u (p·u)² = 48−19 = −1.

The quadratic evaluation rows (p_i p_j)_{i≤j} at these actual cuts span dimension 21. For the exact finite input use balance119 at add49445486c2b428dcb3683525174fd72d747e7, specifically the **local** width-48 roster and rank in verify.py, function lift(), from the physical 20-cut chart with first direction punctured. The preceding choice of an actual 19-cut and the flag transfers of 214d7ce give this chart, with the width-48 member equal to 19 directions and 29 of the remaining 36 labels. Its seven deletions must hit every still intact parent 20-cut, by the internal cut bound nineteen. The function roster(cuts,7,1) lists all such masks (12 in Δ, none in Γ). For each, lift tests the rank on exactly the normals of width 19, not on an enlarged union with other widths. No earlier size-119 exterior moment or 19-pencil total is being imported.

Therefore the two quadratic forms cancel identically, and polarization in odd characteristic gives Σxxᵀ+Σuuᵀ=0. Since Σx=0, the full Gram matrix in these coordinates is diag(0,0,0,0,0,0,1). It is independent of the signs of point representatives and transforms by congruence under an ambient change of coordinates. In the original coordinates there is a nonzero vector z, unique up to sign, with

    S = Σ_{v∈X} vvᵀ = zzᵀ.

For **every** hyperplane normal n its width is 118−(n·z)² modulo three. Hence every width-48 normal satisfies n·z=±1. In particular z lies outside every such hyperplane, the same projective point for them all. This does not say whether z belongs to the cap. The width-43 member of each 19-pencil contains z, the two width-42 members do not.

## Rechecking the local ranks

At commit add49445486c2b428dcb3683525174fd72d747e7, take research/theory-2026-12-12/pg63-size119-requires-nine-solid/pg63-n119-requires-nine.tar.gz (SHA-256 d25279b320fbc8a031d96946f4772d323205f92bece54b6c5850d0777ee639d5). Extract components/balance119.tar.gz (SHA-256 63db7b45406dc95c92e25531ed9d6181f33457f7ee233d5325adc2a29f3fa755) in an empty directory. There run

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

The K19 Delta and Gamma lines have first numeric fields 12 and 0. The RANKS line contains ((48,21),12). Only this portion of that component's replay is needed here; its other searches and other width hypotheses are not premises. The other named archives cover45, hill44, signed119 and puncture46 are also components of the same outer archive.

This is a reduction under **h≤48**, not an exclusion of h=48 or a conclusion about h≥49.
