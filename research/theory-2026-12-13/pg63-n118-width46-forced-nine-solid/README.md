# A 43-section at a punctured Hill cut; a forced nine-point solid at width at most 46

Author: Zhang, Yongxian.

## Two consequences at size 118

In PG(6,3), let X be a 118-point cap (no three collinear), and call the size of an intersection with X its width. A solid is a projective three-space. If every hyperplane has width at most 46, then:

1. **Some solid has width nine.**
2. **The Gram S = Σ_{x∈X} xxᵀ over F₃ is nonzero.**

No balance condition on a 19-pencil is assumed. These are conditional restrictions at size 118, not a proof of nonexistence. We first prove the new local lemma and then give all the joins to the previous results. The local check needs no external files; the two consequences also use the indicated published geometric results.

## Local lemma

Take the standard Hill cap of size 56 in PG(5,3), and any 20-point four-space section of it. In the five-dimensional vector space V for this cut, let K be its 20 directions with any one point removed. Choose an affine complement so the remaining Hill labels are A⊂V of size 36.

Now take **any** 43-cap with K as its actual four-space section in these coordinates. Suppose every four-space of the 43-cap has width ≤19 and every solid has width ≤8. Then for the 24 exterior labels L we have

    L ⊂ t + ε A,     t∈V, ε∈{1,−1}.

Only the prescribed coordinates on K matter; changing the transverse generator is absorbed by a shift and a sign. In particular in PG(6,3) we may apply the lemma to an adjacent hyperplane after a common identification on the cut. We do **not** assume the adjacent 43-cap lies in a Hill cap. The deleted twentieth point remains absent.

### Two charts and the actual puncture

The Hill points have six trits with first nonzero trit 1, support 123,124,245,345,135,146,156,236,256,346, or full support with an even count of ones. The verifier checks this 56-cap, all 364 hyperplane widths (308 of size 20 and 56 of size 11), and four nonsingular six-dimensional matrices on every point. Applying them to the cuts of indices 0,2,8 (zero-based, normalized normals in lexicographic order) reaches all 308 size-20 cuts.

For each chart normalize the off-cut points to normal evaluation 1 and drop the normal's first nonzero coordinate. For the cut points just drop that coordinate and projectively normalize. The second list in maps.json gives 60 records [source, target, missing source direction, M, ε, t]. For each of the three source cuts and all twenty choices of puncture, directly check that M is nonsingular, maps the whole 20-set onto the indicated one, sends the puncture to the lexicographically first target direction and satisfies MA_source=t+εA_target as sets. Sources 0 and 2 map to 0 (Δ), and 8 maps to 8 (Γ). Only actual transformations are needed, not completeness of a proposed automorphism group. The resulting common identification extends by choosing transverse generators. Thus the two fixed physical inputs cover all flags.

### Complete search on one chart

In the coordinates V=F₃⁴⊕⟨d⟩ use the fifth trit as coefficient of d. On the fixed 19-set this splits off a solid with eight points J at coefficient 0; its other eleven points are u+d, u∈U. For the 24 affine points in the 43-cap write the three banks as

    b+e,    c+e+d,    z+e−d       (b∈B, c∈C, z∈D),

where e is the transverse vector. The actual bound 19 on four-spaces gives |B|,|C|,|D|≤11 since each joins the same eight points. Replacing e by ±e+r d+v, v∈F₃⁴, permutes the three coefficient positions arbitrarily and translates all three label sets with a common sign. It preserves the family of all signed translates of A. Thus arrange

    8≤b=|B|≤11,   ceil((24−b)/2)≤|C|≤b,   |D|=24−b−|C|.

We may translate B to contain zero and use its least mask among such translations. No independent shift is used on C or D. Index F₃⁴ by 27x₁+9x₂+3x₃+x₄; a five-label has the additional term 81x₅.

1. Within a bank forbid pair differences in ±J and triples summing to zero. Generate B by inserting labels in increasing order from zero. For each of the 40 projective normals p in four coordinates put m=|J∩ker p|. A bank Y has counts f_Y(s)=#{y∈Y:p·y=s}. Disallow m+f_B(s)>8, a true solid violation. The same test for the other banks comes later.
2. Forbid C∩(B+U), D∩(B−U), and for each selected c forbid (c+U)∪(−c−B) on D. These are all actual collinearities, by subtracting transverse representatives or summing the three. Enumerate C and D recursively. At each insertion remove labels conflicting with the chosen one by a forbidden difference or completing a zero triple with a previous choice. When the greedy partition into cliques of forbidden differences has fewer parts than the number of further labels needed, a continuation is impossible. Every point chosen inside a part narrows the candidates for that part by intersecting their conflict sets, so each part really is a clique.
3. Generate all 2·3·81 signed translates of the 36-set A. Keep those whose bank at coefficient zero contains B. After fixing C, if any of these parents also contains C at the correct positions, take the **first** one F. Any counterexample must choose at least one label in the current D-pool outside F's third bank. If no parent contains both banks the forced set is the entire current pool. Branch on the least chosen forced label, excluding earlier forced labels only. The recursion may still use earlier *nonforced* labels. Since |D|≥2 this covers every desired nonparent case, even if multiple parents were available. At each complete leaf check against every remaining parent, not just F.
4. For a nonparent test the C,D single-bank solid bounds as in step 1. Of the 364 four-space normals the 360 nonzero on the original four coordinates have actual widths

       m+f_U(i)+f_B(j)+f_C(i+j)+f_D(j−i),     i,j∈F₃.

   Require widths ≤19. The other four correspond to J with one bank. For each line of four normals with independent four-coordinate restrictions on a generating pair, sum the four widths; it must be ≤43+3·8 by counting the common solid. To enumerate lines take two of the 360 normals with independent restrictions, form the two other ones by sum and difference with sign renormalization, and retain the pair iff the two new indices are both larger. This visits 130·81 lines. Every rejection is necessary; exhaustiveness of extra pruning tests is not needed to exclude counterexamples.

### Counts

| Chart | b | Raw B through zero | B after shifts and solid filter | B,C prefixes entering D | Nonparent leaves | Through width tests | Through line tests |
|---|---:|---:|---:|---:|---:|---:|---:|
| Δ | 8 | 1,302,488 | 110,437 | 3,122,152 | 6,418,989 | 3,411,240 | 0 |
| Δ | 9 | 727,488 | 14,368 | 1,590,194 | 6,953,750 | 4,023,532 | 0 |
| Δ | 10 | 262,200 | 792 | 969,500 | 4,672,625 | 2,899,541 | 0 |
| Δ | 11 | 68,992 | 144 | 174,496 | 1,162,378 | 796,610 | 0 |
| Γ | 8 | 1,251,568 | 112,750 | 6,602,051 | 8,610,521 | 5,817,861 | 0 |
| Γ | 9 | 695,700 | 25,632 | 1,962,691 | 7,568,376 | 5,031,920 | 0 |
| Γ | 10 | 188,040 | 1,584 | 1,027,978 | 3,395,372 | 2,180,215 | 0 |
| Γ | 11 | 27,456 | 288 | 192,313 | 602,635 | 381,997 | 0 |

The native log distinguishes all D leaves reached (after first-parent branching) and those not in any parent. Those counts coincide here. A surviving nonparent would print OPEN with its full triple and terminate with failure. Both charts reached END with process exit zero. The independent script reconstructs each WIT as a physical 43-cap in six coordinates, verifies noncontainment, and locates a four-space or solid violation without using the four-coordinate masks. For each chart it also checks an explicit 24-label positive example satisfying both geometric bounds inside A.

### Larger sections along the same cut

Any exterior of size ≥24 with the same hypotheses is also in a single such parent. Every 24-subset is covered by the lemma since the hypotheses are hereditary. Distinct signed translates of A overlap in at most 20 labels for Δ and 10 for Γ: the verifier compares A with all 485 others, enough by applying the inverse common sign and translation. Two 24-subsets differing by one exchange thus have the very same parent because they share 23 points. The exchange graph is connected.

## Application to 118: a forced solid of width nine

The following commits are in mxym/math. Only the stated conclusions are imported.

* The solid bound of nine is 9c7b21213266e25a8e82eb2ea91e4128d77532de; the property P that every four-space through a nine-solid has width at most 18 is 159e902e6994813f1d06b7287a688b1244bc9c62.
* The large-section reductions 977bec411913bbafca5c80ba271e1417ec586772 and 92162703444d8415f28a9fb41fb99e075b82ef40 yield a four-space of width at least 19. For the no-nine case the first suffices.
* Under P, maximum hyperplane width ≤46 and no nine-solid within a hyperplane of width ≥45, the reductions cda3c9acc690f7497e090f2ac5d1fc4cdfeef8d2, 5066cf2628e2afea27e4f4df004278ee8605b3c6, c1cca1edf560da89e161c2891263e87070e6de32 give maximum four-space width ≤19 and six remaining 19-pencil spectra. Here we need just their common property: **the third largest width is ≥43**. At most two reach 44, and the two potential exceptions (46,46,42,41), (46,45,42,42) are excluded by the puncture argument of c1cca1ed. Larger four-spaces than twenty are already impossible by P and the local nineteen-point completion with solid bound eight in commoncut.
* From add49445486c2b428dcb3683525174fd72d747e7 we use the local containment of a section of size at least 44 with solid bound eight in a Hill parent (hill44, SHA256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490), and the local signed crossing bounds in signed119. The latter archive is included unchanged as crossing.tar.gz (SHA256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b). No ambient size-119 total is used.

Suppose every solid of X had width at most eight. Then all these hypotheses hold. Choose a true width-19 four-space K. The four incident widths sum to 118+3·19=175, so the maximum is at least 44. Embed this largest section in its Hill parent. Its parent cut must be a 20-cut (only 11 and 20 occur); identify it with a chart, keeping the actual puncture fixed as proved above. The linear coordinate change on this section extends to the full ambient vector space by completing a basis. Every other incident width ≥43 now gives an exterior in a signed translate of the **same** 36-label set, by the new lemma and its extension. No independent reidentification on K is used.

There are 118−19=99 actual exterior points. If all four widths are ≥43, the four signed parent copies have total loss 144−99=45, contradicting the local four-bank bound ≥48. Otherwise three widths are ≥43 and the fourth width w is at most 42. The first three losses are each ≤36−24=12 and have sum

    108−(99−(w−19)) = w−10 ≤32.

The fourth bank has size w−19>0, since w≥175−3·46=37. To spell out the reuse of signed119: its three-bank search covers all actual signs and shifts, with individual limits 13 in Δ and 12 in Γ. Any actual deletion set contains a first-cover leaf, of size u≤32. Γ has no such leaf. The Δ leaves have sizes 30,31,32; even allowing 32−u further deletions their three matching tests leave no possible fourth label. This is sufficient here; equivalently the fourth bank needs at least u−9 points since the exterior total is 99. Both cases contradict the crossing bounds. Thus there must be a nine-point solid.

## Application to 118: Gram zero is impossible at this width limit

Suppose S=0. Every hyperplane width is 1 modulo three by w(n)≡118−nᵀSn. In particular no hyperplane has width 45. No width-46 hyperplane can contain a nine-solid: its four four-spaces on that solid would each have width ≤18 by P, but their widths would sum to 46+3·9=73. Thus the maximum four-space width ≤19 reduction above applies **before** concluding absence of nine-solids. Now c9729be8fb1d93dea4840dcdbb4af959d56c1cf8 applies: under P and that four-space bound, through each nine-solid there must be a hyperplane of width not congruent to 1. This contradicts the nine-solid just forced. This argument makes no assertion for maximum hyperplane width greater than 46.

## Reproduction

From the extracted directory run with assertions enabled:

    python3 -B -S verify.py
    python3 -B -S verify.py --full

The first checks hashes, both exit receipts, the physical inputs, 308 and 60 flag coverage, overlaps, and the ten independent controls. The second additionally compiles test24.cpp (GNU C++17, POPCNT, unsigned 128-bit integers), reruns both native domains with limit zero and compares both logs byte for byte. ROW gives b, through-zero count, shifted/filter count, size assignments, B,C prefixes, entered D leaves, nonparent leaves, survivors to the line check, and final survivors. The original runs used one CPU, about 67 CPU seconds combined. Positive limits are diagnostics only.

To rerun the earlier signed crossing module separately, extract crossing.tar.gz into another empty directory and run python3 -B -S -u verify.py there (Linux, GNU C++17, Python 3.10+); use --short for that module's hashes and logs only. The other cited upstream classifications are not regenerated by this package.
