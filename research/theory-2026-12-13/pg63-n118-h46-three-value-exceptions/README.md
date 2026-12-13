# Width 46: a three-value test, its exceptions, and a triangle

Author: Zhang, Yongxian.

## Conditional conclusion

Take a 118-cap in PG(6,3), with all hyperplanes of width at most 46. Fix a width-46 hyperplane H satisfying **each** of the following local hypotheses.

* H is one of the punctured-Hill sections below. In particular it has a true 19-cut and no larger cut. A cut is the intersection with a four-space inside H; its width counts actual cap points.
* For **every** true 19-cut of H the pencil has widths 46,43,43,43. A single such pencil is not enough.
* The normals of all the true 19-cuts span the six-dimensional dual of H.

Let b count the distinct true 18-cuts of H on which at least one other member of the pencil has width 44. This counts **cuts**, not hyperplanes. Then:

1. **b cannot equal one.**
2. If b=0, either the outside quadratic Q_X (defined below) is 0 or Q_L, or H belongs to the short exception list and Q_X is one of six listed forms for this presentation.
3. In the latter, nonproportional case there is a triangle of three actual cap points in H. Of the 22 true 19-cuts, exactly 21 contain two of them and one contains all three. Each of the 39 true 18-cuts contains exactly one. The ambient Gram polynomial splits into two independent linear factors, at least one from an actual cap point. Every hyperplane through either factor point has width 1 modulo three. Any other width-46 hyperplane whose own outside sum vanishes meets H in at most 17 cap points.

The exception list gives local algebraic possibilities, **not** realizations by 72 outside points. Neither the balance hypothesis on all 19-cuts nor the absence of width-44 companions is inferred from any earlier marked-case calculation. This is not an exclusion of the two unmarked patterns or a new overall cap bound.

## Domain and counts

Use the same two charts and coordinates as *Rank census and unavoidable quadratic null vector for a width-46 section*. The result is directly about the explicit domains here. For the transfer from H having no nine-point solid, a distinguished 19-cut and no twenty-cut, use only the local punctured 44-section classifier of *Common-cut entry and the middle reduction* in mxym/math add49445486c2b428dcb3683525174fd72d747e7 (component SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9). It fixes the cut as a 20-list with its first direction q absent; every 25-subset of the 27 exterior labels is contained in a signed translate of the associated 36-list A. Consecutive such subsets under single exchange share 24 points; distinct signed translates overlap in at most 20 in Δ and 10 in Γ. Hence the full bank lies in one signed translate, absorbed by changing transverse generator.

Over F₃ normalize projective vectors to first nonzero coordinate one, in lexicographic order. The Hill list consists of the 40 vectors on the ten three-coordinate supports in normal.py plus the 16 full-support vectors having an even number of entries 1. Use norming forms 000001 (Δ) and 000111 (Γ); drop the first nonzero coordinate position of the form, normalizing kernel points projectively after the deletion and scaling nonkernel evaluations to one before deletion. This gives sorted K and A of sizes 20 and 36. Write B for (k,0) and (a,1), k∈K and a∈A. The omitted list L consists of (q,0), q=K[0], and nine of the affine labels, positions marked by a 36-bit mask starting at bit zero. The actual section is B minus L. Its puncture is not a point of the cap.

Of the 364 projective normals in H, 56 meet B in 11 points and 308 in 20. For no twenty-cut, each of the latter not incident with the puncture must hit the nine deleted affine labels. This gives 198 required masks. Exactly one and two hits in L give all true 19- and 18-cuts. Use the checked q-stabilizing chart groups of sizes 8 and 36 from normal.py. Each affine permutation has the form a↦Ma+t with M additive, invertible, preserving K and q projectively. Thus the lift (x,z)↦(Mx+zt,z) preserves the full chart projectively. Additivity is checked on all generating steps; identity and closure are checked on the permutations. Only integer-minimum masks in these orbits are retained. This preserves all evaluations up to the induced changes of coordinates, including the distinguished quadratic, and the truth of the test below. It need not preserve the particular chosen complementary basis.

| Domain | Δ | Γ |
|---|---:|---:|
| Physical flagged sections | 6,953,764 | 6,974,740 |
| Chart representatives | 869,515 | 193,863 |
| Linear rank deficient (outside the claim) | 17 | 5 |
| Linear rank 6, quadratic rank 20 (only proportional forms) | 454,919 | 101,527 |
| Linear rank 6, quadratic rank below 20 | 414,579 | 92,331 |
| Nonzero projective quotient classes tested | 3,009,048 | 671,904 |
| Exceptional representatives | 70 | 16 |
| Exceptional physical flagged sections, **total per chart** | 528 | 528 |
| Nonproportional zero-hit forms on representatives | 420 | 96 |

The number 528 is the sum of the exceptional orbit sizes in each chart, not the size of each orbit. It is checked by explicitly taking disjoint unions of the images. Counts here are for distinguished cuts and a prescribed group, not isomorphism counts of unmarked caps. The 86 representatives exhibit five different distributions of the number of 19-cuts through an actual cap point. Thus they include **at least** five projectively inequivalent sections, without asserting there are just five.

## Moment test

Put H at infinity and write the 72 outside points as (x,1), with T=Σx and Q_X(p)=Σ(p·x)². For the omitted list put Q_L(p)=Σ_{u∈L}(p·u)². Since B has weights 36 and 45, its Gram polynomial vanishes; thus Q_L(p)=k−1 modulo three at a true k-cut. In particular Q_L vanishes on the 19-cut normals W, and is −1 on the 18-cut normals V. The included earlier census counts at least 25 normals in V for every representative.

At any p∈W, balance gives the three exterior counts n_t=#{x:p·x=t} all equal to 24. Consequently p·T=Q_X(p)=0. Linear rank six forces T=0, and Q_X belongs to U, the space of homogeneous quadratics vanishing on W. The 22 deficient-rank representatives are **set aside**, not excluded: T need not vanish there. For all the other representatives and any p, n₁−n₂=p·T=0 in F₃; since 72 is a multiple of three, all counts are congruent to −Q_X(p).

At p∈V a companion has width 44 iff one count is 26. This implies Q_X(p)=1. Conversely if Q_X(p)=1 the three counts are 2 modulo three and each is at most 28. Without a 26 they would each be at most 23, impossible. Hence b counts exactly the evaluations equal to one on V.

A proportional form λQ_L gives b=0 for λ=0,1 and b=|V| for λ=2. For the other forms, let r denote the rank of the 21 quadratic evaluation columns restricted to W, with monomials p_i p_j ordered by increasing i then j≤i. Vanishing also at the first element of V selects a unique complementary space modulo Q_L. Its dimension is d=20−r. For r=20 no further test is needed. Otherwise consider each projective nonzero ψ of this complement, using first nonzero free coefficient one. The actual forms above it are

    Q = s ψ + a Q_L,       s=1,2;   a=0,1,2.

If c_j counts evaluations of ψ equal to j on V, the number of occurrences of t on Q is c_{s(t+a)} (indices modulo three). In particular the six counts of ones are c₁,c₂,c₀,c₂,c₁,c₀. The shift a is a coordinate on the coset; it is the proportional scalar λ **only in the zero quotient class**. A missing value one for one representative is not automatically a missing one for its translates. All 3,680,952 projective quotient classes were checked this way. None of the 22,085,712 signed translates has count one; 516 have count zero. Every exceptional representative has rank r=18 and six such translates.

## Structure checked separately

For each exceptional mask, factors.py reconstructs W and V from all actual coordinates, verifies ordinary linear and quadratic ranks 6 and 18 and the evaluations of Q_L, and solves anew by ordinary ternary row reduction with the extra constraint at V[0]. In particular it checks the **rank hypothesis** that implies T=0 under balance, not the existence of unknown outside points. It directly evaluates the four projective quotient representatives and each of their six translates. It obtains precisely the exceptional native rows, then checks all 516 exceptional forms Q. Both Q and Q−Q_L are nonzero scalar multiples of products (p·v)(p·w) with v,w independent. The identities are checked on all 364 projective inputs. In one product both points are in H's actual 46-set, and in the other exactly one is. The three actual points in the two products are distinct and identical as a set for all six exceptions of this mask. They are exactly the three points incident with 15 true 19-cuts and 13 true 18-cuts. The fourth factor point lies on eight true 19-cuts and no true 18-cut.

The three actual pairs all occur as the two-actual-point product. Every normal in W makes all three pair products vanish, so every 19-cut contains at least two of the special points. Total incidence 45=2·22+1 gives the 21+1 split. A normal in V cannot contain two of the three points: choose a decomposition in which they belong to different products, forcing Q and Q−Q_L to vanish together, contrary to Q_L=−1. Incidence 39=3·13 gives exactly one on each 18-cut. Both counts are also checked directly.

Let S be the ambient sum of the 118 column outer products. Its polynomial at (p,t) is Q_X(p)−Q_L(p), since the cross term uses T=0 and there are 72 exterior points. In a nonproportional exception the two factors of this difference correspond to distinct projective points (v,0),(w,0) in the hyperplane H, at least one in the cap. A hyperplane with either factor point has zero weight modulo three and so width 1 modulo three. More strongly, the radical of S consists of the normals vanishing on **both** points, by polarization of a split product in characteristic three. For any other width-46 hyperplane H′ with outside sum T′=0 in its own affine coordinates, its normal lies in the radical: in those coordinates the last Gram column is (T′,72)=0. Such H′ must contain both points. Its intersection cannot be a 19-cut by balance and cannot be an 18-cut since none contains both factors. This proves the stated bound 17. The additional T′ condition follows, for instance, if H′ also has balanced pencils and full linear rank; it is not silently assumed for all other sections.

## Audit and replay

With CPython 3.10+ and assertions enabled; the native run uses GNU C++17 on x86-64 with POPCNT. No external files or libraries are needed.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short command checks the receipts and weighted exceptional coverage, rebuilds the two input tables, and rechecks the exceptional forms, products and triangle directly. Full mode also rebuilds gate.cpp and compares fresh stdout, class ledgers and their six-shift histograms with the records. The original zero-exit controls are block9-0.log and block9-1.log (Δ 29589920 and Γ 44576838); the full domains are block0-0.log and block0-1.log. Γ 1594503 is additionally required in the exception file. VERIFICATION.txt records the check with --ledgers on the original binary outputs (recreated by --full). The two rank logs and census.cpp are previous rank-census inputs for comparison, **not** fresh reruns. To repeat those separately compile g++ -std=c++17 -mpopcnt -O3 census.cpp -o census, then run python3 -B -S -u normal.py 0 0 and python3 -B -S -u normal.py 1 0.

In gate.cpp the recursion selects an unhit required mask if one exists, otherwise uses all available positions. It branches on the least eventually selected available position of the chosen mask, forbidding earlier alternatives. Thus every satisfying deletion mask occurs exactly once. Orbit weights use group order divided by stabilizer order; the sum must equal the physical count. Ternary entries are encoded by disjoint bit sets for one and two. In a sum, the one positions come from (0,1),(1,0),(2,2) and the twos from (0,2),(2,0),(1,1). Echelon reduction normalizes the lowest pivot to one. After including the extra evaluation on the first 18-cut, each remaining evaluation row reduces to its expression in the free coordinates. Their linear combinations are evaluated as two bit sets across all of V. The recursive first-nonzero-one choice visits exactly (3^d−1)/2 projective representatives per mask.

The binary ledgers, regenerated rather than distributed, have their SHA256 in ledgers.sha256. Each record is a five-byte little-endian mask then one byte r, followed by triples (c₀,c₁,c₂), one byte each, for the lexicographically ordered length-d ternary vectors with first nonzero trit one. The logs show all zero-producing CLASS rows with mask, r, base-three code of this vector, the three counts and the six shifted hit counts; SHIFT gives complete hit histograms. DEFICIENT rows are explicitly outside the claim. In exceptions.json the lists cuts19 and cuts18 use zero-based lexicographic projective indices. The two-dimensional classes give code, literal ψ, the string of its V evaluations, counts, and six shifted hit counts. Each escape gives code, s, a, literal Q, and the two factorizations for Q and Q−Q_L, each as [point index, point index, scalar, number of actual cap factors].

## Separate replay

[Original archive](trivalue118.tar.gz), SHA-256 `53154c142e02c64cbd3b5dde6cbbd2101a468908d81c1b4431ff6d92fd425cdb`. Extract it to follow references to the included sources and raw certificate files. [Separate full replay](root-replay.log) regenerated and checked the full class ledgers and all exceptional forms.
