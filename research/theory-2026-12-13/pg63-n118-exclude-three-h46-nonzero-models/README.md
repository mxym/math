# Exclusion of three balanced width-46 models with nonzero exterior sum

Author: Zhang, Yongxian.

## Statement and dependencies

Let X be a putative 118-cap in PG(6,3), with all hyperplane widths ≤46 and all four-space widths ≤19. Assume every hyperplane of width ≥45 has at most eight cap points in any solid and **every** pencil through a 19-point four-space has widths 46,43,43,43. Put a width-46 hyperplane H at infinity and write the remaining 72 points as (x,1). Suppose their sum T=Σx is nonzero.

Under these hypotheses H **cannot be any of the three models** of mxym/math bb4c686e98ef462296001ee55142e3e71d99908f: Δ mask 9196161154, Γ mask 10813063441 or Γ mask 17735882888. Equivalently, under the width, solid and balance hypotheses these models force T=0. This makes no assertion about the other low-rank models or unbalanced pencils, and does not lower the overall upper bound. All incidence sizes refer to the actual cap.

By cb468a8bd4347fab154fecd62c67af3d30d4e01a there are at least six true 18-cuts of H with a width-44 companion, and the other two companion widths there are 39 and 43 or 40 and 42. By cf732d2b2e56e1a2a91fdbcfdee26b98bb137152 each such width-44 companion contains a nine-point solid. Only one is needed. We do not need the further common-point or two-solid restrictions.

Fix this companion G and the common four-space K=H∩G. The actual 18-set in K has no nine-point solid because K lies in H. All four-spaces in G have width ≤18: a 19-cut cannot be incident with a width-44 hyperplane under the assumed balance. This **local** fact is central to the catalogue filter and does not ban 19-cuts elsewhere.

## Single-bank input and coverage

A solid J containing at least nine points cannot lie in a 19-cut, since the latter has an incident width-46 hyperplane. The thirteen four-spaces through J therefore have total 118+12|X∩J|≤13·18, so |X∩J|≤9. Fix a nine-point solid in G. Its four four-spaces **inside G** have total 44+3·9=71, hence widths 18,18,18,17. Choose a least intrinsic marked type of the three incident 18-cuts for this one J. This is a catalogue flag; it need not be the actual common cut K.

We import only the enumeration of physical marked 44-point sets in §§2–3 of legacy/README.md in the force119 archive identified below. To see applicability, use the local flag coordinates (x,s,t) with x in F₃⁴, J at s=t=0, and the chosen 18-cut at t=0. The three other stripes, at t=1, have sizes 9,9,8. Affine permutations of s put the short stripe last; a translation of x centers the first. The other two size-nine stripes have marked type at least the chosen type, exactly the condition of the single-bank enumeration. Its exclusion of larger cuts carrying nine-point solids is automatic here. The local enumeration is independent of the ambient size and needs no claim about a global least flag. No earlier ambient companion search or width-45 extension bound is used.

The full input is 118,436 physical rows **before** the later smaller-flag witness deletions, not projective isomorphism classes. Its binary SHA256 is 51f10862b180c1529c8f9a7cbc86afcc83465ad2fa77d02876fb3fece3b06103. We use all these rows. For comparison only we also track the nested 31,466 retained after those deletions. No conclusion depends on their completeness, and counts on these domains are not added.

The full mode checks the archive and the physical bytes, both original bank receipts including their actual exits and the per-type row hashes. It reconstructs the 120 flag types with the unchanged Python geometry prefix of banks.py, checks the row addresses of the nested list and its data hashes, and recomputes all 364 four-space sizes on each physical row. The resulting census is:

| Domain | Maximum 20 | Maximum 19 | Maximum 18 |
|---|---:|---:|---:|
| All 118,436 | 67,156 | 51,218 | 62 |
| Retained 31,466, for comparison | 18,660 | 12,770 | 36 |

For each of the 62 rows we examine every 18-cut and test all distinct second normals for a nine-point solid. Only 24 rows have a clean 18-cut, precisely 26 per row, or 624 incidences. The other 38 have no possible common K. Within the comparison list the corresponding result is four out of 36 rows.

## Two actual sections and the common coordinate change

The atlas is the same as in cb468a8b. Undoing the first and third Hill charts gives the same actual 46-set; its ninety true 18-cuts are covered by 36,36,18 images of representatives (0,2), (0,6), (0,11). The second actual 46-set gives ninety images of (1,1). The embedded atlas and maps check invertibility, all actual points, and the cut normals of these transports. No right placement is removed by this step.

All four target 18-sets have the same spectrum of solid sizes (size:frequency)

    0:1  2:9  4:18  5:18  6:12  7:36  8:27.

Of the 624 clean incidences, 600 instead have

    1:2  2:8  3:2  4:14  5:20  6:11  7:38  8:26.

This leaves exactly one incidence for each of the 24 rows. Within the retained domain the (type,row,normal) addresses are (36,2946,49), (36,3187,62), (36,11222,50), (36,12391,62). All addresses are in VERIFICATION.txt. Equal spectra are **not** used as isomorphism certificates.

For each survivor drop the first nonzero coordinate of the cut normal after scaling the exterior points to normal value 1. This gives a projective 18-set X₀ and 26 actual affine labels B in F₃⁵. The fixed target on H similarly gives K₀ and 28 labels U. A linear placement M of X₀ onto K₀ must preserve the **unique** disjoint solid of each. Let a and b be their respective defining normals. Since bM is proportional to a, there is exactly one global choice of sign of M for which bM=a. Normalize each point of X₀ or K₀ to value 1 on a or b respectively. In this convention M acts on the oriented sets without any independent column signs.

For each pair in the oriented set record the number of unordered pairs with the same projective difference direction. These numbers and their multisets at each point are preserved under M. Choose five independent oriented source points. Try every independent ordered image consistent with these necessary counts. It determines M uniquely. Test all 18 oriented images, rank five, and equality on the original projective sets. The numbers of matrices on the four respective representatives are **16,16,0,16 for each incidence**. There are 1,152 actual ordered placements, 192 in the retained comparison list.

## One of the two opposite banks is too small

Choose a transverse generator e of H modulo K and a generator f of G modulo K. In actual labels the first two banks are U on e and M B on f. To see that no affine choices have been lost, extend a common-space identification to G by sending its local last basis vector to any vector transverse to K in G. Use that image as f. A shear of f by a vector in K translates the labels of the two other banks by opposite offsets, preserving all their internal difference conditions. A change of overall sign is absorbed by reversing f and interchanging the two remaining rays. Thus it suffices to keep both signs in the **same** placement. This argument does not assume either bank has additional symmetry.

The remaining banks on e+f and e−f must be contained respectively in

    C₊ = F₃⁵ ∖ (U + M B),        C₋ = F₃⁵ ∖ (U − M B).

Indeed every excluded label is produced by a real pair in the first two banks. Each remaining bank needs at least 21 points: its two quotas are 39−18=21 and 43−18=25, or 40−18=22 and 42−18=24, in either order. Even the coarser bound 118+3·18−46−44=82 for the two widths together and maximum width 46 would require at least 18 per bank.

Choose the smaller of C₊ and C₋. Pair distinct labels whose difference has projective direction in **the actual K₀**. They cannot both occur, as their line would contain that actual cap point. Every displayed pair list is disjoint, so if there are m pairs in a list of size n at most n−m points are available. The program directly checks the labels of every edge and disjointness. The upper bounds range from **13 to 17** on the 1,152 placements. No maximum matching algorithm, coloring assertion or failed large search is required. This rules out all the placements, proving the conditional result.

As a positive control, in every placement the larger list does contain 21 labels avoiding both internal zero-sum triples and all forbidden differences. In **576** cases this is C₊, including **96** of the 192 retained cases. Thus testing only the sum bank would not suffice. The verifier constructs and checks each such control directly. It is never a joint solution or a 118-cap.

For example, number five-tuples by the integer with those five ternary digits, most significant digit first. At (36,2946,49), target (0,2), the following are rows of M and the actual data:

    M = [[0,0,1,2,0],[1,2,1,1,2],[2,0,0,0,0],[2,2,1,1,0],[1,1,2,0,1]]
    K₀ = [28,29,82,83,111,114,117,125,126,130,138,141,144,148,149,153,160,161]
    U  = [13,15,21,22,24,25,29,30,33,37,56,57,60,64,83,88,90,99,122,134,152,164,169,171,180,206,230,242]
    MB = [0,12,16,30,36,62,73,76,78,84,90,108,143,152,157,159,169,178,185,186,205,217,220,221,227,230]
    C₊ control = [3,8,9,10,17,23,27,28,35,39,44,47,50,78,79,81,117,118,131,186,213]
    C₋ disjoint pairs = [[19,109],[36,93],[42,222],[54,114],[77,156],[79,97],[91,239],[94,193],[108,233]]

Here |C₊|=37, |C₋|=24. The nine pairs leave at most 15 points in C₋.

## Reproduction and evidence boundary

Use CPython 3.10+ with assertions enabled. From an empty extraction directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full ../force119.tar.gz

The first Python command consumes the 62 recorded geometries and recomputes every remaining step. The second performs those checks **and** reconstructs the census on 118,436 rows. For that command take pg63-cap-upper-118.tar.gz at mxym/math commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95, extract pg63-n119-no-nine.tar.gz from it, and from the latter extract components/force119.tar.gz, SHA256 f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e. The physical rows themselves are a cited earlier enumeration: this command does not repeat the original native generation of those rows, the ambient joins or the earlier six-companion and marking proofs.

rows.json records [type, row, 44 projective point indices, clean 18-cut normal indices, number of other 18-cuts, retained bit]. Projective indices are zero-based in the lexicographically ordered list of six-vectors with first nonzero entry 1. alignments.json records [type, row, normal, retained bit, target chart, target normal, M, |C₊|, |C₋|, sign of smaller list, disjoint pairs, 21-label control on larger list]. The ordered list, generated entirely afresh at replay, is checked byte for byte. MARKED 0 in the log means the whole domain; MARKED 1 means the retained subdomain.

[Original archive](exclude14.tar.gz), SHA-256 `a40cc0011287287b240164a39b21bdbe5574f13ba6e421d43ea4cd0b555032aa`. The [separate full replay](root-replay.log), using the pinned force119 input, independently checked the census on all 118,436 recorded physical rows, then regenerated and verified every alignment and matching bound. This was not a rerun of the older native row enumeration.
