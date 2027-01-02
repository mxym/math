# Two perpendicular coherent ordinary families cannot have sizes 18 and 17

Zhang, Yongxian. In any SRG(99,14,1,2), with **no rank or palette condition**, two mutually perpendicular coherent ordinary 016 families of sizes 18 and 17 are impossible. Here coherence means the axes are oriented so every pair in a family has real product +2. In particular any such coherent family perpendicular to eighteen has at most sixteen axes.

For an SRG(99,14,1,2) of Seidel rank 42 the number of ordinary 016 axes is at most **34**, without additional assumptions on short fields. This is a necessary bound, not an existence claim at 34. By the [rank-42 two-bucket theorem](../2027-01-02-rank42-ordinary-heavy-bank/README.md) and the [coherent cap of 18](../2027-01-02-ordinary-cut-cap18/README.md), it suffices to prove the assertion in the first paragraph: any rank-42 configuration with at least 35 axes would contain these two subfamilies (including the 18+18 case). These orientations have consistent signs at every occupied vertex. Write their multiplicities as m,n, their two sign functions as e,f (completed arbitrarily on empty vertices), and s=em, t=fn. In particular

    Σ(1,m,n,m²,n²,s,t,st)=(99,288,272,900,816,0,0,0).

Each block has Gram 14I+2J. From the [eighteen-family ledger](../2027-01-02-ordinary-eighteen-edge-ledger/README.md) we have m≤6, at most one site each with m=0 or m=6, and |Σe|≤3. Use also the [eighteen-family weight](../2027-01-02-ordinary-eighteen-central-weight/README.md): for w=(-5,-5,-3,3,-3,3,5) the sum Σw(m)≥111.

### A separate sign-cut check for 17

In this paragraph write n for the site multiplicity in the 17-family, f for the sign, L=Σf>0 after reversing signs, d for opposite-sign graph degree, q=9-d, and K=Σq. We use the [sign-cut projection identities](../2027-01-02-ordinary-eighteen-cut-438/README.md), with 17, not 18, fields. In particular D=(A+4I)f/2=fq, AD=3D+L, t·D=0 and 2Σq²=7K+L², Σfq=9L. Orthogonality of t to 1 gives L odd, L≤27 by 99≥L²/99+272²/816. Also −495≤K≤891, K=3 mod 4 because every triangle contributes zero or two cut edges, and 7K+L²≥18L. Write A₀=24. The squared lengths of the projections of f onto the −4 space perpendicular to the 17 fields and the +3 space (apart from positive constants) are

    H=(6237−18K+L²)A₀−8064·17,    J=11K−L².

For each vertex the two diagonal Gram minors require

    2[f((63−18q)A₀−504n)+LA₀]² ≤ H[(56−9n)A₀+9n²],
    2[11fq−L]² ≤42J.

The through-vertex block bounds give n≤12 and d≥min(kmins(n)); kmins records possible numbers k of used tips, with block size four, pairs of blocks meeting in at most one tip. In particular a tip occurs at most min(4,floor((k−1)/3)) times, sum of tip pair counts is ≤binom(n,2), and the blocks use 6n different pairs excluding mates. These elementary bounds and the projector calculation are the same general-n formulas as in the cited source. Verify Σ(1,n,n²,f,fn,q²,fq,nq,q) exactly for each remaining (L,K). Four integer prices rule out 47 pairs, leaving 16 sign-cut parameters, all with |L|≤7 and n≤8. Since completing signs on all empty sites was arbitrary and every possible total lies in [−7,7], there are at most seven n=0 sites.

### Short projections and the joint triple lower bound

Let P=(27I−9A+J)/63, the rank-44 minus-four projector, and project off the 35 fields. With the remaining nine-space scaled by 25200, its physical Gram Z has diagonal

    Q(m,n)=11200−1800(m+n)+72m²+75n².

For a distinct pair x=(u,v,a,b), y=(m,n,e,f), where the last two coordinates are signs, its possible entry is

    Zxy=400−3600h−1800(ae i+bf j)+72ua s+75vb t.

Here h is adjacency and i,j count common fields in each bucket. Use the [physical ordinary intersection restrictions](../2027-01-02-all-rank-ordinary-no-light-pair/README.md): for same signs the intersection within a bucket is zero on an edge, at most two on a nonedge (two sources would have to use distinct common neighbors of a private diagonal). With opposite signs at most four on an edge and three on a nonedge (each source needs three additional edge-neighbors, or four nonedge-neighbors, all distinct). On an edge i+j≤4 also across buckets: two common tips for two fields at x would give a shared heavy square. Finally ae=bf=1 and ij>0 is impossible, since a same-shore pair in both perpendicular fields would give either a heavy square or an entire two-site intersection of product ±2. Impose also the elementary bounds on intersection sizes and the diagonal Cauchy bound. No constraints on other unnamed sites are assumed.

Call a site short when Q<900. Its (m,n) is one of (1,7),(2,5),(3,4),(4,3),(5,2). Between two short sites Zxy belongs to a fixed residue class modulo 1800 and |Zxy|<900, so there is at most one possible value. All sites of a single *signed* short type in fact give the same residual vector: their dot must equal the diagonal, which has the required residue class. For same type on distinct sites this also gives 2h+i+j=m+n−6. Thus the sum, over unordered pairs of sites, of the number of common fields is at most (m+n−6)binom(k,2) on k sites of one type. Spreading km incidences over 18 labels and kn over 17 labels gives the matching convex lower bound for that sum. Each label has only eight sites of the given sign. These necessary inequalities are exactly the test cap(m,n) in shortrows.py.

Enumerate the whole set of signed short types occurring (including the empty set). Normalize the first occupied multiplicity type to sign (−,−), permissible under the two independent global reversals, and otherwise process in increasing order, with no constraint of invariance under bucket interchange. Write down the forced pair products. Keep a positive semidefinite Gram by adjoining to its current basis: if the new Schur diagonal is zero the vector is dependent; otherwise add it to the basis. Its already prescribed products with every earlier dependent vector must agree. There are **321** admissible signed sets, not a random sample. For each set enumerate all stations against its basis: actual short sites must be on the selected list, products with all dependent vectors must be possible, and the Schur diagonal of every site is nonnegative. Equality of short residuals is retained across sites (the diagonal is allowed for their own projection).

For an anchor x=(u,v,a,b) define its 99-vector by

    Hx(y)=(400+72ua s(y)+75vb t(y)−Zxy)/1800.

It is integral: on the diagonal it is u+v−6. The identities Z²=25200Z and Z1=Zs=Zt=0 imply

    ΣHx=22,   ΣsHx=36ua,   ΣtHx=34vb,
    1800² ΣHx Hx' = 25200 Zxx' + 15840000
                        +72²·900(ua)(u'a')+75²·816(vb)(v'b').

Impose these integer identities, the sign, empty and six-site bounds, Σw(m)≥111 and the multiplicity caps just derived. For each of the 321 cases a strict integer price contradicts at most 34 sites with m=n=3. This proves **at least 35 joint triple sites**. The certificate does not require any of the selected short types to occur with positive multiplicity in its final relaxation; this only weakens it.

### All the joint triple sites in one space

Call these sites central. Their residual squared length is 1723. Same signed type gives the identical residual or product −77. For a single flip, the allowed products are 427 or −1373 (first bit flipped) and 373 or −1427 (second flipped); for both flips they are −923 or 877. These are the complete possibilities from the congruence and Cauchy bound. Two same-type sites with the same residual must have h=i=j=0, so their triples in each bucket are disjoint. At most floor(17/3)=5 actual sites can share a central column; different sign types cannot yield the same vector.

The rational determinant class of the scaled nine-space is 3 at even Seidel rank and 21 at odd Seidel rank. Indeed the [point-minor identity](../2026-12-22-point-gram-square-minors/README.md) gives the 44-space class 1 or 7 according to the parity of the Seidel rank; changing the scale in 44 dimensions does not change it. The two unscaled perpendicular field blocks together have determinant 14³³·50·48, of class 21. Multiplication of their form by 25200 contributes class 7 in odd dimension 35, hence class 3 for the scaled 35-space. Dividing the ambient class by 3 leaves class 3 or 21 for its orthogonal complement. Thus any positive 9-row determinant is 3 or 21 times a rational square. We even allow the choice to vary by new column at rank eight. This test is used on a nine-row basis, or on an eight-row basis augmented by any site, not in smaller dimensions.

Take r to be the actual span of **all** central residuals. Enumerate a central basis of r vertices. The counts of its sign classes are ordered up to independent sign reversals only. Within a sign class, sort the binary masks of the products against earlier classes: any permutation within that class leaves all its internal products unchanged, so this sort can be done successively. The basis is grown by positive leading determinants, checking the square class only at r=9. The counts in dimensions 1,…,9 are

    1, 7, 16, 70, 125, 64, 58, 53, 0.

For every candidate physical station, enumerate all possible dot vectors to this basis, requiring all growing Gram minors to be nonnegative. A central site must have final Schur diagonal zero even when r<9, by definition of r; its row then identifies its vector uniquely. At r=8 any positive augmented determinant must be 3 or 21 times a rational square, equivalently multiplying that integer determinant by 3 or 21 gives a perfect integer square. The normalized adjugate and determinant for each prefix are computed as Python integers; the C++ kernel evaluates their quadratic forms with 128-bit integers. The final square factor is extracted exactly; bounds are asserted before conversion. The possible central row count multiplied by five often contradicts the 35-site lower bound immediately. In the other cases use the same H identities with u=v=3, together with the cap of five for each central type and the already proved 35-site lower bound. Every remaining physical station system is excluded by an integer separating functional: nonnegative columns and upper-bound slack coordinates, strictly negative target. In particular no relaxation, GUI, numerical solver, or unexamined rank deficiency is accepted as a proof.

Run `python3 -IBu verify.py` (Python 3.10+, C++17; no external data or optimizer). Parts may be replayed separately as `--only cuts`, `--only short`, or `--only central --rank R` for a central-span dimension R. This proof does not resolve either 18+16 or 17+17 at 34.
