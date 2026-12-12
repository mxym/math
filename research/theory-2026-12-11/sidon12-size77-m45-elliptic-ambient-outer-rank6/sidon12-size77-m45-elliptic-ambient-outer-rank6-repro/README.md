# Elliptic ambient maximum-45 candidates require exterior rank at least six at every width45 cut

**Zhang, Yongxian.** 2026-12-12. Independently reviewed research note.

## Main theorem and scope

Let S be a hypothetical 77-point binary Sidon set in F₂¹² of maximum affine eleven-section 45. Center by the XOR of all its points. At a true 45-point section let B be its exterior bank of width32, expressed in the common eleven-dimensional base coordinates.

Assume the **ambient** quadratic phase has zero restriction to its radical and elliptic nondegenerate type. Then **every actual width45 section** has exterior polar rank at least six: restrict to V₀=ker(u↦u·g) at nonradical normals, g=XOR(B)≠0, and use the whole eleven-frequency space at radical normals.

The accompanying A6/B4R full-containment exclusion remains an independent narrower result: if a nonradical cut has actual exterior restricted rank four and nonzero radical restriction, and actual interior restricted rank six, the two physical polar images have common dimension 1, 2 or 3. It is independent of the ambient sign and independent of all low-rank exterior arguments.

There is no unconditional lower rank-four assertion for every nonradical cut. The rank-two nonzero-radical type at an existing genuine g-pair (ε=1) is not excluded here for nonelliptic ambient forms. The following proof applies that type's mixed certificate only under the ambient elliptic premise.

These are necessary structural restrictions, not elimination of m45 or of a 77-point set. The global interval is not improved in this packet.

## Exact implication chain

At a nonradical cut, the actual width45 bank A is odd and the centered signed width cap gives |W_A|+|W_B|≤13. Therefore nonprincipal |W_B|≤12. The two opposite banks have the same nonzero horizontal XOR before normalization. A common physical recentering by that XOR makes A's XOR zero and preserves B's nonzero XOR. The cited fixed ambient-rank theorem gives rank(q_S)≥8 for this m45 branch. The full phase becomes q_A(u)+q_B(u)+v h(u) with h(u)=u·g, so its total sign sum is twice the sign sum of (q_A+q_B)|h=0. Thus it is elliptic with zero radical restriction precisely if p_T=wt((q_A+q_B)|h=0)>512. All of these are properties of the genuine global point set and its real banks.

- Define ε=η_B(g) as the true possible g-pair flag. The actual triple sum identity is Σ_{b∈B}τ_B(b+g)=4T_B(g)+30ε: the genuine triples containing b and the two endpoints of the g-pair are a separate case. The corrected pure analytic rank-zero/two note proves that at ε=0 all rank0 and rank2 types are impossible, and at ε=1 rank0 and hyperbolic rank2 with zero radical restriction are still impossible. Their corrected bounds are respectively 64+6ε versus 5(31−2ε), and 48+6ε versus 3(28−2ε). In the rank2/E and rank2/R ε=1 cases, use two fixed true A45/B32 mixed moment certificates under the stated geometry, including the genuine η_B(g)=1. E is excluded for the entire rank-floor weight range [448,576] and R only under the ambient-elliptic weight interval [528,576]. The exact gaps are 99,155,852 and 95,970,221. Both are already strict by integer arithmetic, and neither uses the disputed counting step. See rank-zero-two-proof.md and the sibling mixed child.
- Rank4 of q_B with zero radical restriction has two signs. The hyperbolic sign is intrinsically eliminated by two strict integer moment combinations. For the elliptic sign, the older verified relative alignment has 28 strict integer certificates; among these the 12 q_T-weight certificates force p_T=448 immediately. Its last true common-line case is eliminated by another five exact full-coordinate certificates. Under the ambient ellipse premise the twelve q_T-weight certificates already exclude this type; the complete 28+5 chain is included as a separately scoped rank-four result.
- If rank4 of q_B has nonzero radical restriction, the prior fixed inner-rank theorem (published f34ec11edc254536a5ccd116196d529fe7c4d164) gives restricted interior rank≥6 and excludes disjoint images at interior rank6. The reflected full-containment endpoint at interior rank6 is now eliminated by 52 exact certificates, giving the independent common-dimension result. The 209 real-phase profile certificates for A rank6 and overlap dimensions1–3 then exclude p_T>512. The 407 higher-interior-rank certificates cover all actual ranks8,10 and all possible intersection dimensions, also excluding p_T>512. A polar alternating rank has no other case. Thus the remaining rank4 type is incompatible with ambient ellipse.
- If the actual section normal is radical, B instead has XOR zero; the earlier independently fixed theorem at 44f86fd5bb93ddf0ae3337339759db30bcb6697c already proves the exterior polar rank is at least six on the entire true eleven-frequency space. This theorem's scope already allows every actual radical H45 and does not depend on the all-C21-radical hypothesis.

The pinned global upper bound77 is used only for actual inclusion-maximality in the joint Fourier constraints, never as the conclusion under appeal. The full rank-six and high-rank component proofs distinguish actual phase-kernel support intersections, true dual Gram pairing and the complete certified profile applications. In particular, their local symmetry averages only combine actual necessary rows.

## Fixed checkers

The following sibling directories have complete exact standard-library checkers, certificates, SHA256SUMS, and actual fixed-byte verification logs:

- sidon12-size77-m45-nonradical-exterior-B32-rank4H-repro: 2 exact combinations.
- sidon12-size77-m45-nonradical-B32-rank4E-relative-repro: 28 exact combinations.
- sidon12-size77-m45-nonradical-B32-rank4E-closed-repro: 5 exact combinations.
- sidon12-size77-m45-nonradical-B4R-A6-no-full-containment-repro: 52 exact combinations.
- sidon12-size77-m45-nonradical-B4R-A6-no-elliptic-ambient-repro: 209 exact combinations.
- sidon12-size77-m45-nonradical-B4R-high-inner-no-elliptic-ambient-repro: 407 exact combinations.

- sidon12-size77-m45-nonradical-rank2-epsilon1-mixed-repro: 2 exact ε=1 mixed combinations, with the distinct E/R scopes above.

Read the corrected analytic proof as well as the fixed published dependencies above. To verify the seven finite components, put the specified sibling directories next to this directory, then execute run-all.py here. MASTER-SHA256SUMS.txt binds all numerical source and certificate bytes relative to the common parent. The program first checks those fixed hashes, then executes the actual component scripts with Python assertions enabled. No numerical package, network input, or external solver is needed.

See the [scoped independent audit](AUDIT.md).
