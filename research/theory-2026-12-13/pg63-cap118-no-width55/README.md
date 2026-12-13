# A 43-section on a punctured Hill cut, allowing 20-cuts; no hyperplane of width 55 at size 118

Author: Zhang, Yongxian.

Let X be a 118-cap in PG(6,3), and call its intersection sizes widths. Then the maximum hyperplane width belongs to **{52,53,54}**. This is a necessary condition, not an exclusion of size 118.

The new local computation strengthens the 43-point lemma in mxym/math 214d7cec3210e05c0e0932c12b3f656564011760 by **removing** its internal cut bound nineteen. It includes 12-point first banks, empty final banks and width-20 four-spaces. Its inputs use a common coordinate system on the given punctured cut.

## Local lemma

Take the standard Hill cap of size 56 in PG(5,3), and any 20-point four-space section of it. In the five-dimensional vector space V for this cut, let K be its 20 directions with any one point removed. Choose an affine complement so the remaining Hill labels are A⊂V of size 36.

Now take **any** 43-cap with K as its actual four-space section in these coordinates. Suppose every solid has width ≤8. We allow other four-spaces of width 20. The elementary cut bound twenty for caps with this solid bound follows from commoncut at mxym/math add49445486c2b428dcb3683525174fd72d747e7 (it uses only the solid bound in the individual cut). Then for the 24 exterior labels L we have

    L ⊂ t + ε A,     t∈V, ε∈{1,−1}.

Only the prescribed coordinates on K matter; changing the transverse generator is absorbed by a shift and a sign. In particular in PG(6,3) we may apply the lemma to an adjacent hyperplane after a common identification on the cut. We do **not** assume the adjacent 43-cap lies in a Hill cap. The deleted twentieth point remains absent.

### Two charts and the actual puncture

The Hill points have six trits with first nonzero trit 1, support 123,124,245,345,135,146,156,236,256,346, or full support with an even count of ones. The verifier checks this 56-cap, all 364 hyperplane widths (308 of size 20 and 56 of size 11), and four nonsingular six-dimensional matrices on every point. Applying them to the cuts of indices 0,2,8 (zero-based, normalized normals in lexicographic order) reaches all 308 size-20 cuts.

For each chart normalize the off-cut points to normal evaluation 1 and drop the normal's first nonzero coordinate. For the cut points just drop that coordinate and projectively normalize. The second list in maps.json gives 60 records [source, target, missing source direction, M, ε, t]. For each of the three source cuts and all twenty choices of puncture, directly check that M is nonsingular, maps the whole 20-set onto the indicated one, sends the puncture to the lexicographically first target direction and satisfies MA_source=t+εA_target as sets. Sources 0 and 2 map to 0 (Δ), and 8 maps to 8 (Γ). Only actual transformations are needed, not completeness of a proposed automorphism group. The resulting common identification extends by choosing transverse generators. Thus the two fixed physical inputs cover all flags.

### Complete search on one chart

In the coordinates V=F₃⁴⊕⟨d⟩ use the fifth trit as coefficient of d. On the fixed 19-set this splits off a solid with eight points J at coefficient 0; its other eleven points are u+d, u∈U. For the 24 affine points in the 43-cap write the three banks as

    b+e,    c+e+d,    z+e−d       (b∈B, c∈C, z∈D),

where e is the transverse vector. The actual bound 20 on four-spaces gives |B|,|C|,|D|≤12 since each joins the same eight points. Replacing e by ±e+r d+v, v∈F₃⁴, permutes the three coefficient positions arbitrarily and translates all three label sets with a common sign. It preserves the family of all signed translates of A. Thus arrange

    8≤b=|B|≤12,   ceil((24−b)/2)≤|C|≤b,   |D|=24−b−|C|.

We may translate B to contain zero and use its least mask among such translations. No independent shift is used on C or D. Index F₃⁴ by 27x₁+9x₂+3x₃+x₄; a five-label has the additional term 81x₅.

1. Within a bank forbid pair differences in ±J and triples summing to zero. Generate B by inserting labels in increasing order from zero. For each of the 40 projective normals p in four coordinates put m=|J∩ker p|. A bank Y has counts f_Y(s)=#{y∈Y:p·y=s}. Disallow m+f_B(s)>8, a true solid violation. The same test for the other banks comes later.
2. Forbid C∩(B+U), D∩(B−U), and for each selected c forbid (c+U)∪(−c−B) on D. These are all actual collinearities, by subtracting transverse representatives or summing the three. Enumerate C and D recursively. At each insertion remove labels conflicting with the chosen one by a forbidden difference or completing a zero triple with a previous choice. When the greedy partition into cliques of forbidden differences has fewer parts than the number of further labels needed, a continuation is impossible. Every point chosen inside a part narrows the candidates for that part by intersecting their conflict sets, so each part really is a clique.
3. Generate all 2·3·81 signed translates of the 36-set A. Keep those whose bank at coefficient zero contains B. After fixing C, if |D|=0 we pass the empty D directly to the leaf test; the only such sizes are 12,12,0. For |D|>0, if any of these parents also contains C at the correct positions, take the **first** one F. Any counterexample must choose at least one label in the current D-pool outside F's third bank. If no parent contains both banks the forced set is the entire current pool. Branch on the least chosen forced label, excluding earlier forced labels only. The recursion may still use earlier *nonforced* labels. Thus for all |D|≥1 this covers every desired nonparent case, even if multiple parents were available. At each complete leaf check against every remaining parent, not just F.
4. For a nonparent test the C,D single-bank solid bounds as in step 1. Of the 364 four-space normals the 360 nonzero on the original four coordinates have actual widths

       m+f_U(i)+f_B(j)+f_C(i+j)+f_D(j−i),     i,j∈F₃.

   Require widths ≤20. The other four correspond to J with one bank. For each line of four normals with independent four-coordinate restrictions on a generating pair, sum the four widths; it must be ≤43+3·8 by counting the common solid. To enumerate lines take two of the 360 normals with independent restrictions, form the two other ones by sum and difference with sign renormalization, and retain the pair iff the two new indices are both larger. This visits 130·81 lines. Every rejection is necessary; exhaustiveness of extra pruning tests is not needed to exclude counterexamples.


### Verification and scope

The result is zero nonparent survivors. Each row below is: first-bank size, through-zero first masks, first masks after shifts and the solid test, B,C prefixes entering the D step, entered D leaves, nonparent leaves, survivors after single-bank solid and width checks, survivors after line tests.

| Chart | b | Raw | Retained | Prefixes | Leaves | Nonparent | Width | Line |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Δ|8|1302488|110437|3122152|6418989|6418989|5195601|0|
|Δ|9|727488|14368|1590194|6953750|6953750|5623013|0|
|Δ|10|262200|792|969500|4672625|4672625|4013311|0|
|Δ|11|68992|144|174496|1162378|1162378|1039658|0|
|Δ|12|11808|12|25474|238595|238589|227481|0|
|Γ|8|1251568|112750|6602051|8610521|8610521|8040825|0|
|Γ|9|695700|25632|1962691|7568376|7568376|6755041|0|
|Γ|10|188040|1584|1027978|3395372|3395372|2903233|0|
|Γ|11|27456|288|192313|602635|602635|488456|0|
|Γ|12|3312|24|25279|73796|73790|61883|0|

ROW in the logs additionally includes the number of size assignments between the retained and prefix columns. A failure prints OPEN and exits nonzero. For an independent check of the b=12, D-empty case, verify.py directly constructs **six** different normalized triples in each chart of sizes 12,12,0 that belong to parents, checking all actual four-space and solid bounds. Each has two specific four-space sections of width 20. All six necessarily reach the empty-D leaf by the stated exhaustive rules. They account for the whole discrepancy. Over all b the checker also reconstructs the ten first nonparent WIT controls, validates the physical 43-caps and finds the solid violations in the true six-dimensional coordinates.

For a larger member with solid bound eight, retain the nineteen directions and any 24 affine labels. These labels are in a signed parent. Different signed parents have overlap at most 20 in Delta and 10 in Gamma by the literal test, while one-label exchanges share 23 points. Connectedness of the exchange graph therefore gives a single signed parent for the entire bank. This last extension does not require that all four-space widths be at most nineteen.

## Exclusion of a 55

Use mxym/math 6bdf9d318cfc8b77e4abdde30f68d61b268818d6 for the solid bound eight and maximum width at least 52, and dbf4d5e5e8bd754592e55d71c354d247de6a65ba for maximum width at most 55. Suppose H has width 55. The local Hill containment at add49445486c2b428dcb3683525174fd72d747e7 places H in a 56-point Hill cap B, with one point u absent. Put H at infinity; the n=63 remaining cap points give distinct affine vectors L in F₃⁶. For each projective normal p of H let

    E(p)=|∑_{v∈L} ω^(p·v)|²,     ω=exp(2πi/3).

Sum once per pair ±p and let E20 refer to the **parent** 20-cut normals, not just the actual 20-cuts of H. Parseval gives E20+E11 = (729n−n²)/2 = 20,979. The two signed representatives of each point of B give 112 directions, with Fourier values 4 on the parent 20-cuts and −23 on the 11-cuts, as in dbf4d5e5. Inversion counts a nonnegative number of ordered affine differences in these directions. It is not assumed to be zero; the direction u is absent from H. Thus

    112n² + 8 E20 − 46 E11 ≥ 0,
    E20 ≥ [23·20,979−56·63²]/27 = 9,639.

For each 20-cut in B, we cap the size of every affine bucket {v∈L:p·v=i} by c, giving E(p)≤(3c−63)² by the triangle inequality on deficits from c. There are three cases.

* Of the 252 Delta cuts of B, 90 pass through u, leaving 162 intact. On an intact Delta cut the three companions are at most 43 by 439091f0e39dec87f5ff8bc831d27db9673be92f and cannot equal 43 by c94f2d71dd0e4b50194f9213b4312c035bc2cb29 and the solid bound. Thus c=22.
* Of the 56 Gamma cuts, 20 pass through u. On the 36 intact ones use only the ceiling 43, giving c=23.
* The 110 passing through u are actual 19-cuts. By 7237e9652988783c4aedfa0d4dd2bd7654dd584b no companion can exceed 43, and width 43 is impossible if its 24 labels lie in a signed translate of the same 36-set. In the very same chart on the punctured Hill cut, the new local lemma gives precisely this containment, **even if the companion itself contains 20-cuts**. Hence the other widths are at most 42 and c=23 here too.

All incidence numbers are also directly checked for every u by verify.py, distinguishing Delta and Gamma by maximum secant count 6 and 10 respectively in the parent cut (the chart identification above). Consequently

    E20 ≤ 162·9 + 36·36 + 110·36 = 6,714,

contrary to the lower bound. This closes width 55 without assuming any particular behavior of the deleted direction in the affine difference counts.

## Reproduction

With assertions enabled, Linux x86-64, Python 3.10+ and GNU C++17 with POPCNT:

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py
    python3 -B -S verify.py --full

The short checker verifies the geometry, controls, arithmetic, and both native output/exit records. Full mode compiles w20t.cpp with -O3 -mpopcnt and independently replays each chart with argument 0 (no diagnostic limit), requiring stdout identical to both originals. The original run used one core for 80.71 CPU seconds combined. The older classifications and the U36 exclusion are external geometric inputs, not rerun by this command.

## Archived verifier

```
printf '%s  %s\n' a6b498271a6b9b375862195da7e03d091a00b6c26227ae293dd3fe716ecc1359 w20final.tar.gz | sha256sum -c
mkdir width55-replay
tar -xzf w20final.tar.gz -C width55-replay
cd width55-replay
sha256sum -c SHA256SUMS
python3 -B -S verify.py --full
```
