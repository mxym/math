# Excluding the positive Gram of one actual point under balanced 19-pencils

Author: Zhang, Yongxian.

## Application

Let X be a 118-cap in PG(6,3) with hyperplane maximum ≤46, projective four-space maximum ≤19, every 19-pencil of widths 46,43,43,43 and every solid in a hyperplane of size ≥45 containing at most eight cap points. Use nonzero projective representatives over F₃. Write S=Σ xxᵀ for the Gram, independent of the representative signs.

**Then S cannot be aaᵀ for any actual point [a] of X.** This does not exclude −aaᵀ or an arbitrary rank-one form represented by a point outside X. It is not a general exclusion of an ambient rank, an entire family of 46-sections or a new overall cap bound.

In particular, under the same hypotheses use any one of the seven marked H sections of mxym/math 54327b674f07d0fec0295313ab3e830462b330ca at infinity. These have Gram aaᵀ+bbᵀ for two actual points with representatives in F₃⁶. If the 72 exterior labels (x,1) satisfy Σx=0, their quadratic form Q_X(p)=Σ(p·x)² cannot equal −(p·b)², or symmetrically −(p·a)². Indeed the bottom-right block of S equals 72=0 in F₃ and the off-diagonal blocks vanish. The equality of quadratic forms identifies the symmetric matrices since the characteristic is odd. After including H the ambient form would be that of the other point, viewed in seven coordinates. With Q_X=0 one recovers the distinct two-point exclusion of cce669ec6b6682e89c27d3b674f384032365a01d.

## Generalized 117-point lemma

Let Y be a 117-cap with a point [b] in Y. Assume:

* Gram(Y)=λbbᵀ for some λ∈F₃, and every four-space has size ≤18;
* every hyperplane through b has width ≤45 in Y, and any such of width 45 meets each solid in at most eight points.

Then there is **no** width-45 hyperplane G through b with Gram(G)=rbbᵀ, for r=0 or 1. In the zero case b is simply a selected point of G, not a common point of all its 18-cuts.

To see the difference from the transfer lemma cce669ec, place G at infinity, b=(b₀,0), and write the 72 exterior points as (x,1). The two Gram identities give

    Σx=0,       Σxxᵀ=(λ−r)b₀b₀ᵀ.

Hence after projection modulo b₀ the 72 labels have both moments zero, and they are distinct because direction b is forbidden by the cap. The origin is allowed. Every hyperplane through b has width divisible by three. These are all the required numerical consequences, for any λ. By the Hill containment input add49445486c2b428dcb3683525174fd72d747e7 (hill44 SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490) and 1d44672d654a9d98e9f58776f1d36d38206d8190 all such 45-caps are in the two stated local types, with an actual point in the nonzero case.

At each 18-cut **through b** in G the other widths are 42,42,42 by the two-bank bound 2db5593d4e13f0815ca68272076e45c6ec20d687. Indeed a second 45 there would meet all its hypotheses but the other rays would have to hold 117−18−27−27=45>42 points outside the cut. The remaining widths are at most 42, divisible by three, and sum to 126. For r=0 only 44 of G's 110 such cuts contain the selected b, and only those 44 are used. The tests in cce669ec use exclusively the quotient normals associated with cuts through b. In particular the even and odd moment tests need only the projected moments, and the Gram test at a full phase uses the **other full section's** Gram, either zero or the square of a real intersection point. It does not impose r=1 on G.

For r=1 we now have exactly the transfer proof cce669ec. For r=0 the projected input is actually isomorphic to one of the earlier two inputs, as proved next.

## Genuine quotient identification

In the numbering of 1d44672d the first type has the 56 possibilities given by deleting one 11-cut of the fixed Hill cap. Mark any of its remaining 45 points. The script verifies the four generators as projectivities of the 56 points and traverses the whole orbit of the marked pair

    deletion mask 18304704040009921, point b₀=001102 (Hill index 1).

Its 2,520 members are checked for equality with all 56·45 pairs. Such projectivities induce invertible quotient maps and extend to the ambient space by completing a basis. The target chart is deletion mask 6912543368 in 651c016bef8f82ce820c6bd5ae49490380fa7a41, marking its distinguished rank-one point.

In each chart, for the marked point c with first nonzero coordinate k equal to one, use coordinates xⱼ−xₖcⱼ for j≠k on the quotient. Write p as a column normal and y as a column label. Apply the following matrices to source normals and labels respectively, with rows displayed:

    N = 00212     M = 00211
        20000         22000
        00012         00121
        12000         02000
        00220         00022

The check NᵀM=I gives inverse maps Mᵀ and Nᵀ respectively. The script checks that M sends the 45 projected point labels as a multiset to the target labels up to **individual projective signs**. There is one zero and there are 44 distinct nonzero projective directions. All LABEL lines in the log give source and target indices within their respective ordered 45-lists and the actual signs.

For each of the 121 projective normals p the script also compares the entire projected intersection multiset on p against that on Np. It checks

    { (−(q·x)²)_{q} : x in projected source intersection }
      = { (−((Nq)·x′)²)_{q} : x′ in projected target intersection }

as multisets, using all 121 normalized q on the source side. These are 1,881 point incidences (44·18+66·15+11·9). They include the all-zero candidate at the point b. The sign of each actual projected point is immaterial to these evaluations. No possible Gram point is gained or lost.

For the **exterior** labels apply the one linear map M without any separate sign choices. Thus (Np)·(My)=p·y holds simultaneously. If Np is negated to recover the target projective convention, its residue indices are negated at the same time. Lines, their cell incidences and widths are transported by this single transformation. The edge graph, even and odd restrictions, Gram tests, synchronized phases and inversion of b54c9edf5eb18c0560638f8fa52ccd8624f10833, 651c016b, 75f20c625e376ff669b10d0a4f9d6fc94b1d636e and fa7dc7ed4c8094e5c69e912554e4d337afa7b81b therefore use exactly the target data, including the residual profiles. As in cce669ec no origin exclusion is needed. This is a transport of necessary projected tests, **not** a claimed isomorphism of the two underlying 45-caps. It completes the lemma.

## Proof of the application

The two low-section results 977bec411913bbafca5c80ba271e1417ec586772 and 92162703444d8415f28a9fb41fb99e075b82ef40 imply that every 118-cap has a four-space of size at least 19: otherwise the former forces a solid of size at least nine and the latter excludes it. Thus under the displayed hypotheses a width-46 hyperplane H exists.

Suppose S=aaᵀ with a an actual point. Its evaluation at a hyperplane normal is 118 minus the width modulo three. Thus every width-46 or width-43 hyperplane contains a. Every size-19 four-space contains a by the pencil condition. Delete a once to obtain Y. Then Y has size 117, Gram zero and four-space maximum ≤18. Every hyperplane has width divisible by three in Y, hence at most 45. Any width-45 section of Y inherits the solid bound from a 45- or 46-section of X.

In particular G=Y∩H has size 45, and the two-spectrum classification applies. If its Gram is ttᵀ choose b=t, an actual point. If its Gram is zero choose any b∈G. Both alternatives violate the generalized lemma with λ=0. This proves the claim.

## Reproduction

    sha256sum -c SHA256SUMS
    python3 -B -S transfer.py > replay && cmp replay transfer.log

Use Python 3.10+ with assertions. The three earlier input sources verify.py, fourier.py and check.py are byte-identical to those in 651c016b. The script verifies the quotient transfer only; the finite exclusions from the cited works are reused, not re-enumerated.
