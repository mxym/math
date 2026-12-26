# At true price 212, the complete radial-184 face is excluded

Zhang, Yongxian

On the rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) face: **E=212 implies radial C≥198**. In particular both radial prices 170 and 184 are impossible at this physical price. This does not prove C≥198 when E is larger. The cases (E,C)=(212,198),(212,212) and the overall face remain open.

By the [preceding 34-site result](https://github.com/mxym/math/commit/e3545f1b8008a1060a5be57d7de6048569a04a9b), C=184 would require real rank five and exactly 34 support sites, of which two i,j have Δ_i=Δ_j=s, the unique nonnative charge-one norm-23 field. We prove that no 34-site rank-five possibility for E=212 can have that repeated pair, **without assuming C=184 or any angular histogram**.

## The full 34-site quintic mother

Use the [physical rank-five machinery](https://github.com/mxym/math/commit/e89e0e35704db85d6be83c09f91aa3cc5c16761b), with tr(B²)=457. With k positive and 5−k negative eigenvalues of LG=B²−49I, the ceilings for detG from the cited determinant/real-signature inequalities are 3,428,628, 2,762,886, 1,930,898, 1,294,774, 199,758. Run the same full primitive projected-basis search up to 3,428,628. Its coarse upper bounds on projected lengths follow from a₁≥22, a_{j+1}≥3a_j/4 as in the parent enumeration, comfortably within its five diagonal loop ceilings. No price-198 numerical candidate catalogue is imported.

Only short-vector rules already valid on ≤35 sites are used, with two strengthened support restrictions: 022 product nine requires a 35-point union (unit 026 difference with no opposite signs), and any two distinct unit fields of norms a,b∈{22,26,30,32} need a+b≤2n−8. Indeed equal binary supports would give two nonzero integral neutral half-sum/difference with combined square <44; otherwise their parity difference has weight ≥8. Here n=34. At angle eight two 022s overlap in ten sites including one opposite pair, have union 34, and their difference is a nonunit 028 d_p−s. The three-large-angle complement test and the actual 028 mutual products are the same published geometry. Integral Smith images of α=a²−49 and the ordinary quintic coefficient tests likewise remain unchanged. The exhaustive necessary counts, before assuming a repeated site:

* 1,008 ternary → 13,617 quaternary → 173,949 quinary projected frames on 815 determinants; minimum preliminary detG=1,778,112.
* 3,017,108 arithmetic quintics → 1,477 real → 10 with the right inertia on six determinants.
* 1,129 matching labelled frames → 97 signed-permutation classes; the full shell and Smith checks yield **55 Gram/spectrum pairs**. All actually have t=det B=0; zero determinant was not assumed.

## Two identical true s columns cannot occur in any of the 55

Let D₀=3I−A and h_graph=d_i−d_j=D₀(e_i−e_j). Because Δ_i=Δ_j, K(e_i−e_j)=−7 h_graph. Thus h_graph belongs to the physical saturated rank-five frame H and equals H h for an integral column h. The two column norms are 42 when i,j are nonadjacent, 56 when adjacent, because D₀²=7D₀+2J. Write G=HᵀH and x=Hᵀe_i, y=Hᵀe_j. Then

    Gh=7(x−y),   x·h=3+A_ij,   y·h=−(3+A_ij).

The second and third are simply the two endpoint entries of the difference. Reversing the endpoint labels allows a lexicographically positive h. The inverse-Gram bound h_i²≤56 (G⁻¹)_ii covers every candidate. On all 55 frames together, exactly **68** integral h have the right square and Gh≡0 mod7.

Build an outer domain for both endpoint rows, with both signs. For every tested field v=H z, its coordinate bound is |v_i|≤||v||²/14 since both d_i±v are true charge-one fields of square ≥23. The known unit shells 22/26/30/32 have stronger bound one. Apply this to the basis and all z∈[−2,2]^5 of tested square at most 78. Also xᵀG⁻¹x≤4/9, the diagonal of the full −4 spectral projector; likewise y. These are only rejection tests, so a bounded box of extra fields loses no completeness. No division by approximate roots is used. For every h and every surviving row x with x·h=3+A_ij, form y=x−Gh/7 and test it in the *same complete signed row domain* with y·h=−(3+A_ij). **Zero pairs occur.** This contradicts the mandatory two equal s columns and closes the whole radial-184 layer at E=212.

Run `python3 -I -B verify.py` (NumPy, integer arithmetic).
Independent cold replay PASS: 1008/13617/173949 frames over 815 determinants; 3,017,108/1477/10 spectral cases; 1129 labelled/97 orbit/55 pairs; 68 actual station differences tested and zero physical row pairs. Exit status 0.
