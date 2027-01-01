# A disjoint negative-triangle 026 inventory, with a one-owner correction

Zhang, Yongxian

Work at station rank 38, with no restrictions on the palette. Count genuine, physical, unoriented lines. Write F,N,T for the numbers of Fano, 018 and 026 lines. Let a,h count Fano pairs of absolute product one and four. Let ν count Fano triples with absolute products (2,2,4) and **negative** product of their three signed inner products. Write M₂ for Fano/ordinary-016 contacts of absolute product two, A₃ for Fano/018 contacts of absolute product three, and X₄ for ordinary-016/018 contacts of absolute product four. Then

    C = a + 2h + ν + M₂ + A₃ ≤ T.

For an oriented genuine 018 n let h₋(n) count strong pairs {u,v} satisfying (n·u)(u·v)(v·n)<0; this is independent of orientations. If N>0, let k=min(3,N). A further simultaneous bound is

    X₄ ≤ Σₙ h₋(n) + k(T−C),

where the sum takes each unoriented n once. In particular **if N=1** the strengthened inequality is T≥C+max(0,X₄−h₋(n)). It is safe to replace h₋(n) by h; the lost inventory need not be spent.

**The five first families.** The [mixed 026 bank](../2026-12-31-fano-016-026-bank/) constructs distinct targets inside each of the following classes: oriented red-pair sums, two aligned Hoffman endpoint differences per heavy pair, negative-triple sums, and the indicated mixed Fano/016 and Fano/018 differences. Its disjointness proof covers all class pairs except possibly negative triples versus M₂ on unrestricted palettes. All strong pairs here are [heavy](../2026-12-31-fano-four-no-cheap-edge/). Orient a triple to write Y=f+u+v, with f·u=f·v=−2 and u·v=−4; its sign can be reversed. The owner products against Y are 10,8,8. A different Fano giving an M₂ receipt at Y must have product of magnitude 12 with Y; all three summands must have absolute product four with this Fano. This would give a [triangle of strong pairs](../2026-12-31-fano-four-contact-triangle-free/) with u,v. This finishes the disjointness without assuming N=0.

**Which of these targets can X₄ reuse?** Orient n once, write an X₄ target Y=n+d with ordinary 016 d, n·d=−4, so n·Y=14. The [mixed owner theorem](../2026-12-31-026-mixed-owner-multiplicity/) proves Y is genuine, at most three splits are possible per axis, and distinct splits at one axis have distinct 018 parents as unoriented lines. The red, M₂ and A₃ targets have a Fano owner of absolute product 13,12,11 respectively with Y, whereas every Fano has absolute product at most 6+4=10 with n+d. Only the heavy and ν targets remain. Charge either to its unique strong pair.

Fix n and one strong pair. First its two heavy targets cannot both be used. With aligned owners u,v′ of product +4 the two oriented differences are E₊=Cᵤ⁺−Cᵥ′⁺ and E₋=Cᵤ⁻−Cᵥ′⁻, where Cᵢ⁺,Cᵢ⁻ are the two Fano Hoffman endpoints and 1_C is implicit. Both norms are 26, and E₊−E₋=u−v′ has norm 20; hence |E₊·E₋|=16. Two different targets Yᵢ=n+dᵢ oriented toward fixed n instead have Y₁·Y₂=10+d₁·d₂ ∈ [6,14], by the physical [ordinary angle bound](https://github.com/mxym/math/commit/bce96ee6a79bbb6c0ac0e139ce2a58f793a319e2). In fact a heavy contact with X₄ requires (n·u)(u·v′)(v′·n)<0: either of those endpoint differences has nonzero opposite owner products of magnitude five, while |d·u|,|d·v′|≤4.

Next suppose a ν target meets X₄. Use the negative orientation above, with Y=n+d. Since f·Y=10, the two bounds on mixed products force f·n=6 and f·d=4. Put v′=−v, so u·v′=4. Since d·Y=12 we have d·u+d·v=8, hence both are 4, and then u·n=v·n=4. In particular h₋(n) counts this pair, and these signs of u,v are fixed by n. Set e=n−u−v, so d=f−e and f·e=10. A second ν receipt for the same n and strong pair would require a different f′ with f′·e=10. But d·f′=f·f′−10≤−6, impossible for Fano/016. The same f cannot supply a different signed triple at fixed n·Y=14.

Finally, a ν collision rules out even a *single* heavy collision at that pair. With u,v′ as above, orient the two heavy targets as E₊ and −E₋, so in both cases their products with u and v are +5. Indeed u·Cᵤ⁺=7 and u·Cᵥ′⁺=9−7=2, and the signs reverse for the minus endpoints; similarly for v′. For f·u=−2 and f·v′=+2, the products of f with (Cᵤ⁺,Cᵤ⁻) are (−1,+1), and with (Cᵥ′⁺,Cᵥ′⁻) are (+1,−1). A blue pair overlaps on an edge, the signs agree or reverse on its two ends, and the blind intersection with the other support has one point of each sign, so contributes zero. Thus either oriented heavy target H satisfies f·H=−2. Its reverse cannot be n+d′ since u·(−H−n)=−9; nor can H itself, since f·(H−n)=−8. Both would violate the ordinary mixed bound. This proves that **the entire collection of two heavy targets and all negative triples charged to this strong pair recycles at most one X₄ receipt for this n**. Summing over n, all remaining X₄ receipts can use at most k per genuinely unspent target. This proves the formula.

**The mixed 653 endpoint.** If T+13N=653 and N=1, the [two-way price](../2027-01-01-ordinary-two-way-21-653/) forces T=640,F=26,h=13 and M₃+A₄≤2 (the residual allowance is 766 in units of 292). The [four-at-a-point identity](../2027-01-01-fano-four-at-a-point-26-total/) gives a perfect matching, zero support deficit on every axis, and blue degree 17−3=14, hence 182 blue pairs and a=130. Therefore

    M₂ + A₃ + ν + max(0, X₄−h₋(n)) ≤ 484,
    M₂ + A₃ + ν + X₄ ≤ 497.

Moreover any ν/X₄ collision needs two distinct contacts of n of absolute product four, namely u,v. At this endpoint this exhausts A₄, forces M₃=0, and selects at most one matching edge. It is not an exclusion of the endpoint. No 650-endpoint ordinary multiplicity or no-018 hypothesis is used.

    python3 -IB verify.py

The standard-library verifier checks the possible oriented mixed products, the endpoint signs in both orientations, and the arithmetic at 653. The geometric targets, their multiplicities, and the two global graph theorems are taken from the linked proofs.
