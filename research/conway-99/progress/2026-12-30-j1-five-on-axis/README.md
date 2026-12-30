# Five two-by-two trace marks per 022, including the shared blind-negative bank

Zhang, Yongxian

Fix the native Hoffman C and the rank-38 J=1 region of the [two-pin matching theorem](https://github.com/mxym/math/commit/52f17574883d306c7e174c577669c8db7e68d6a6). Here all true 018s balance on C, and distinct signed products have absolute value 0,1,2,3,4,7. Consider on an unoriented actual 022 axis only the marks where both sources are of type two, have the same two positive sites I on C and have disjoint negative C pairs. Then the axis has **at most five such marks**, improving the nine-mark bound for this subclass. With at least four, the two sets of parents form two actual positive-seven cliques under a consistent labeling. This statement does not improve the general cap for all other 022 marks to five.

Choose a sign δ for the axis. Order each marked pair so fᵢ−gᵢ=δ, preserving both on C with the marked key positive. Their C traces are respectively 1_{Iᵢ}−1_E and 1_{Iᵢ}−1_F, with E,F the two negative and positive pairs of δ on C, fixed over every mark. The keys Iᵢ are disjoint from E∪F and pairwise disjoint, by the cited actual-axis matching/inverse. Each key has one marked pair. All lines across different marks are distinct, including up to reversal: their positive C pairs are disjoint and lie outside E∪F.

As fᵢ·δ=11 and gᵢ·δ=−11, two different marks satisfy
~~~
fᵢ·fⱼ=gᵢ·gⱼ=s,        fᵢ·gⱼ=gᵢ·fⱼ=s−11.
~~~
The spectrum leaves only s=7,4. In any four marks let b be the number of cross pairs at the smaller value 4, set V=E∪F, and form
~~~
w=Σfᵢ−2δ = Σ(fᵢ+gᵢ)/2,        Y=w+D_V.
~~~
The half-sum is integral by its first expression. On C it equals +1 at the eight key ends of the four disjoint marks and −2 at V. The neutral w has squared norm 68−6b. The four C-stations have D_V²=116 and D_V·w=−56. Therefore the charge-four Y has cost 72−6b and twelve +1 entries on C. Signed mass −44 and integrality give Y²≥44+2·12=68. It follows b=0. This works on every four marks, so all cross pairs have s=7 in any family of size at least four.

If six marks existed, the six residues fᵢ in the [physical six-dimensional space](https://github.com/mxym/math/commit/496479144e65d3424c61a3079fe35b120991255f) would be a basis: their Gram has diagonal 18≡4 and off-diagonal 7≡0 modulo seven. The residue of δ has inner product 11≡4 with each. Thus it equals Σfᵢ, whereas its required squared norm is 22≡1, not 6·4≡3. This excludes all six. At five the same calculation leaves δ−Σfᵢ perpendicular to their span and of norm 22−5·4≡2. These six mutually orthogonal vectors give a basis, so every neutral field h must satisfy the further equality
~~~
4(h·h) ≡ Σᵢ(h·fᵢ)²+2(h·δ−Σᵢ h·fᵢ)²   (mod 7).
~~~
Five is an upper bound, not an existence assertion.

In particular apply this to the [fixed-C blind-negative slots](https://github.com/mxym/math/commit/b862c27668fe7bcf2154ab29417832e8b7f1c623). Their pairs have exactly two common C positives and disjoint C negative pairs (the seven shared sites are all put to use already); they give distinct marks, even over both orientations. Thus with L22,2 the number of true unoriented 022 axes with two C sites on each shore, the simultaneous actual supplies there refine to
~~~
u₂+3u₃ ≤ min(5 L22,2, 27 G333[12]),       u₃ ≤ G337[12,2].
~~~
If R counts all other product-seven key marks and L22 is the entire actual stock, the uniform ten-per-axis bank and this subclass bank give, without double counting, E₇=R+u₂+3u₃≤10L22 and E₇≤R+5L22,2. The [whole-pencil lower bound](https://github.com/mxym/math/commit/de080e81db81da276e0100258445aef25c4ef1e1) is 108+4(n₀+n₃). No lower bound on u₂ or u₃ alone, nor a contradiction for all J=1, follows.

Run `python3 -IB verify.py` for the finite four-mark arithmetic and basis identity.
