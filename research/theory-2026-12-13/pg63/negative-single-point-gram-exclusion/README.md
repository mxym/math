# Excluding the negative Gram of one actual point under balanced 19-pencils

Author: Zhang, Yongxian.

## Claim

Let X be a 118-cap in PG(6,3) with hyperplane maximum ≤46, four-space maximum ≤19, every 19-pencil of widths 46,43,43,43, and every solid in a hyperplane of size at least 45 meeting X in at most eight points. For any actual cap point [a],

    Σ_{x∈X} xxᵀ ≠ −aaᵀ  over F₃.

Nonzero representative signs are immaterial. Together with 682bc5f450a8d5f9d9b5510065863269a45422f4 this excludes both rank-one signs on an **actual point**, not forms on arbitrary external points and not the entire 118 problem.

## Forcing the width pair

Suppose the Gram is −aaᵀ. A hyperplane with normal n and width w has w≡118+(n·a)² mod 3. By the two low-section results 977bec411913bbafca5c80ba271e1417ec586772 and 92162703444d8415f28a9fb41fb99e075b82ef40 every 118-cap has a four-space of size at least 19: if all had at most 18 points, the first result would require a solid of size at least nine and the second would forbid it. Thus there is a hyperplane H of width 46. All width-46 and width-43 hyperplanes contain a. Every size-19 four-space therefore contains a by pencil balance.

We use **H itself**, including a, inside a Hill 56-cap. This follows from the local theorem for ≥44 points with the eight-point solid bound in add49445486c2b428dcb3683525174fd72d747e7, component hill44 (SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490). The local theorem allows a 19-cut. The 45-subset U=(X∩H)∖{a} has four-space maximum ≤18. The two-spectrum theorem 1d44672d654a9d98e9f58776f1d36d38206d8190 shows that its 18-cuts either have normals spanning the full six-space or intersect in a unique point of U. In either case some 18-cut K avoids a, and is still exactly 18 in X. Below we make a particular such choice **before** considering the right section.

On K the other three widths sum to 118+3·18−46=126. All three hyperplanes avoid a, as a belongs to H but not K. The three widths are each 2 modulo three, hence ≤44. Their sorted possibilities are (44,41,41) and (44,44,38). Choose a width-44 hyperplane G on K. It has no 19-cut by pencil balance. Any solid of size j inside G gives 44+3j≤4·18 by its four-space pencil in G, hence j≤9. If any such solid had nine points, the marked-44/clean-46 theorem of 9c49ea31a1be2b985644e2912ab9472818efc830 applies directly: H has four-spaces ≤19 and solids ≤8, G has four-spaces ≤18 and a nine-point solid, and the intersection has size 18. That theorem forces a remaining width at least 47, impossible here. See research/theory-2026-12-13/pg63-marked44-clean-h46-pencil/marked26public.tar.gz (SHA-256 57e450d86f4ca2c3022a3b368cfcdadfb7cae31870155481c6e05bdec4bc2014).

Only **now** do we know that G has all solids ≤8. Apply the same local Hill theorem to G. With 18 on K, the two remaining banks have total

    118−18−28−26 = 46,

with ordered targets (23,23), (26,20) or (20,26). Here 28 counts the entire H outside K, including a. For a necessary conflict test we later ignore all restrictions contributed by a; this removes no point of either remaining bank and does not change their true total.

## Covering all marked left sections by four choices

Use the fixed Hill ordering and projective normals of 1d44672d. In its 56-point parent, let s be the 11-bit deletion set defining U and let j be the index of the actual a. The preceding argument gives j in s. Every eligible U lies in the complete list of 56+10,080 subsets of that theorem. It suffices to cover all (s,j), even if some extensions are unusable. The script cover.py checks the four parent generators as projectivities and acts on s and j **together**, hence on the full marked section H. For each of the following roots choose K to have normal index zero (000001); its two missing parent points have indices 2 and k. Every displayed j has nonzero normal evaluation. Each orbit transports this choice of K along with the entire marked section, so the choice in each orbit is a genuine 18-cut avoiding a. The action extends by completing a basis in the ambient space.

| k | Left list index | s as bit mask | j representatives | Orbit sizes in that order |
|---:|---:|---:|---|---|
| 3 | 0 | 5631836097675308 | 5,16 | 56,560 |
| 6 | 0 | 240572697172 | 4,9,11,37 | 20160,5040,20160,5040 |
| 12 | 0 | 7696718764070 | 41 | 5040 |
| 12 | 4 | 45042696464896004 | 18,23,35,41,42 | 5040,20160,20160,5040,5040 |

All 111,496 pairs are reached, with 10,136 distinct eligible s and every one having all eleven j. The starting masks are checked against every four-space and the published flag list. The log contains orbit sizes and ordered traversal hashes. Once transported to a representative, ignoring a leaves the same 27-point bank for all j on a fixed row. There is no analogous reduction of the right bank by its own choice of K.

## Every right bank in the same coordinates

Write K₀ for the actual 18 points, D for the full 20 on the parent cut and A for the 36 affine labels of that parent, normalizing the last coordinate to one. The second Hill parent on G has 20 directions on K since the only other parent width is 11. The two missing directions are unique by the above local theorem or the direct tests in 2db5593d4e13f0815ca68272076e45c6ec20d687. Thus both use the same D. Only K₀ is part of the actual cap on K.

Use the relative gluing result of 2db5593d: transport the right parent together with its marked pair of missing directions into one of the 13 parent flags. The possible source charts have normal indices 0,2,8. For fixed target chart 0, the full linear D-identifications up to overall sign number 160,160,0 respectively, as part of the 1,360 maps checked in that result. Every such map brings the entire source 36-set to u+εA. The other global sign gives the negated translate; both signs are covered. If the original right transverse vector is sent to f+v, replace the right generator by ε(f+v+u). This only reparametrizes the right labels and possibly exchanges the two other rays, both of which are retained. The transformation extends linearly on the full right hyperplane and preserves all intersection sizes. Hence the right 26 labels are an arbitrary qualifying subset of the **same** A, and the right section in these coordinates lies in the target Hill parent. This argument uses the assertion for the entire parent, not an assumption that 45-point bank lists classify 44-subsets.

For each k enumerate every such right subset. The two holes 2,k are fixed; choose ten more deletions among the other 36 positions. Every 20-cut must lose at least two points and this suffices for maximum 18. The existing delete.cpp is changed only by setting the additional deletion target to 10 instead of 9 in generate.cpp. On the first deficient cut branch on the least additional deleted bit on that cut, excluding earlier bits of the cut and retaining all other available positions. A cut already satisfied stays satisfied. Reject an insufficient remaining pool or an unmet demand exceeding the remaining budget. With no deficient cut the recursion takes arbitrary remaining bits in order. Thus all masks are generated without duplication, with the original 308-cut checks repeated in Python.

## Joint certificate

Take the relaxed left bank P of size 27 from U, and a right bank B of size 26. In seven coordinates their points are (p,1,0) and (b,0,1). The pools in the other rays are

    C = F₃⁵ ∖ (P+B)    in (1,1),
    Z = F₃⁵ ∖ (P−B)    in (1,−1).

Inside a bank join two labels whose difference has direction in K₀. Across banks join c,z when −c−z lies in P or z−c lies in B. These are actual collinearities with fixed points. Thus a partition into cliques is an upper bound on the **joint** size. No threshold for an individual bank is used.

| k | Left index | Complete right masks | Maximum parts |
|---:|---:|---:|---:|
| 3 | 0 | 772 | 41 |
| 6 | 0 | 1,170 | 41 |
| 12 | 0 | 1,373 | 41 |
| 12 | 4 | 1,373 | 42 |

All 4,688 pairs have bound ≤42, short of 46. The two k=12 rows reuse the same complete right list with different left banks. Every cert file records [right deletion mask, size of C, size of Z, lists of clique indices] using the lexicographic C list followed by Z. The independent direct.py forms the two pools by direct seven-coordinate secants, then checks their sizes, the partition and a fixed collinear point for every pair in each clique. It also verifies two actual single-bank 20-point positive controls in the relaxed problem (rows 192 and 1259, zero-based). These are not full ambient solutions.

## Reproduction

Use Python 3.10+ with assertions. The short check verifies the orbit cover and every certificate against the stored bank lists. The full check also regenerates those lists with GNU C++17 and POPCNT, and compares all entries and logs.

    sha256sum -c SHA256SUMS
    python3 -B -S cover.py > cov && cmp cov cover.log
    python3 -B -S direct.py > pts && cmp pts direct.log

    g++ -O3 -mpopcnt -std=c++17 generate.cpp -o generate
    python3 -B -S -u bank.py > replay && cmp replay bank.log
    sha256sum -c SHA256SUMS

The solver code joint.py and the original 45-subset inputs (verify.py, verify.log, delete.cpp) are unchanged from 2db5593d. The older full gluing and marked-44 computations are cited, not claimed as reruns.
