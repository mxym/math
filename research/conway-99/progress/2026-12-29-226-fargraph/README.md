# The actual sixty-vertex graph from simultaneous one-cap fields

Zhang, Yongxian

Fix an actual root triangle of an SRG(99,14,1,2), in any rank and with any marker support. On its 36 wing tips let Γ be the cubic graph, t its component count, L=3I−Γ, and on its 60 far sites let H be the actual induced adjacency. Every far vertex has two neighbors per wing and eight other far neighbors. Order its three *simultaneous* nonmate-pair labels to get the wing incidence Y; let C be its 36×60 matrix of wing-centered columns u=y−1/6. Write E for the actual orthogonal −4 projector, and P for the residual projector after the 39 triangle/wing station projections; P is supported on the 60 far sites and has rank k=7+t. These facts, the necessary signed near and weight-ten far states of a one-cap 226, and the pointwise Schur calculation are [proved here](https://github.com/mxym/math/commit/bf79c228b571440c34d05adfe23fbc7bda78f33e).

**Adjacency, including all cross terms.** Define the rational symmetric matrix
~~~
T0 = 3I + J/12 − Cᵀ L⁺ C .
~~~
Then exactly H=T0−7P. Indeed 63E=27I+J−9 Adj, with all indices of the far block carrying the same pole-column (1,1,1). The subtracted Gram from the pole/wing-mean block for *every* pair v,w is 1/4; the wing-contrast subtraction is 9 u_vᵀL⁺u_w (the contrast block is 9L and the columns are −9u). The real remaining Schur block is therefore 9(T0−H)=63P. The inverse is zero on component constants; equivalently solve the invertible restriction of L there. In particular this formula does not invert Γ or a singular contrast Gram as if it had full rank.

For several actual one-cap fields at the ordered pole anchor let Z_iv=g_i(v)−a_iv be their actual centered far residuals, with g_i the ten negative bits and a the single common three-wing prediction. The residual Gram is R=ZZᵀ, of rank r≤k. The rows of Z belong to the range of P. Put
~~~
T = T0 − 7 Zᵀ R⁺ Z ;              D = T−H .
~~~
D is seven times an orthogonal projection of rank k−r, since the term just removed is exactly the orthogonal projection onto the span of these rows. Hence D²=7D, HD=DH=−4D, tr D=7(k−r). All entries of T are rational: all defining Gram matrices are rational and a nonsingular principal basis suffices for each definite-range bilinear form. Important uses on the *same sixty labels*:

* Full residual span (r=k): H=T. Each off-diagonal entry must be an integer in {0,1}, diagonal zero, each far degree eight. For each distinct v,w one must have (H²)_vw=2−H_vw−|y_v∩y_w|. Thus recovery is unmarked and simultaneous, not just a radius at each site.
* One missing dimension (r=k−1): T_vv≥0 and Σ T_vv=7; all its nonzero diagonal entries have the same positive rational square class. Indeed for a pivot o with T_oo>0, the entire defect satisfies D_vw=D_ov D_ow/T_oo, and D_ov=T_ov−H_ov is rational. Equivalently each site has one *shared* sign σ_v and all pairs must satisfy H_vw=T_vw−σ_v σ_w sqrt(T_vv T_ww), with zero correction if a diagonal vanishes. Signs are not per-pair decisions. A pivot determines every required square and leaves at most two signs per row. Either case is necessary, not a proof that a completion exists.
* At any remaining rank one still has the exact row tariff Σ_(w~v in H) T_vw=8−4T_vv (from HD=−4D and (H²)_vv=8), and the pointwise inequality (T_vw−H_vw)²≤T_vv T_ww. Consequently exactly eight allowed neighbors from the sixty-vertex table must realize the stated rational sum; no such sum is valid evidence unless taken on simultaneous far profiles. Globally T²+T=H²+H=12I+2J−YᵀY, since HD=−4D and D²=7D. For all pairs these identities strengthen the single-site tests.

**Characteristic polynomial.** The 60-vertex H is regular of degree eight and has exactly eighteen eigenvalues equal to 3 and exactly 7+t equal to −4. Its entire polynomial is
~~~
det(xI−H) = (x−8)(x−3)^18(x+4)^7 det((x+1)I+Γ)/(x+1)^2 .
~~~
Let V consist of the 36 wing vectors of sum zero on each wing. The three wing constants have Γ spectrum 3,0,0. By the mixed wing/far block of Adj²=12I−Adj+2J, YH=2J−(I+Γ)Y. Thus on YᵀV the eigenvalues are −1−λ for λ in the spectrum of Γ except for eigenvalue 3 with multiplicity t and two copies of 0. Indeed YYᵀ|V=(3I−Γ)(4I+Γ)|V, and 4I+Γ is positive definite since Γ is cubic with eigenvalues in [−3,3]. The removed 3's include the constant and all the wing-centered component constants. Hence dim(YᵀV)=34−t, and it is orthogonal to the constant far vector. The orthogonal complement of both is ker Y, dimension 25+t, because Yᵀ sends all three wing-indicator rows to multiples of the constant. On ker Y, H²+H=12I, and the eigenvalues are −4,3. The −4 eigenspace there is precisely the 7+t dimensional range P: extend by zeros on the 39-deck to see both directions. The other eigenvalue has multiplicity 18. None of the transmitted −1−λ equals 3 or −4 since λ≥−3 and the λ=3 part was removed. This proves the polynomial including all multiplicities.

In particular the number of triangles contained wholly in the far graph is 32−tri(Γ), where tri(Γ) counts physical tip-only triangles (the fixed points of the cross permutation in the usual labeling). This follows from the trace of H³, or directly: an individual far vertex with c edges among its six tip neighbors lies in 1+c far triangles, by its local matching; Σ c=36−3tri(Γ) since the 18 interior mate edges already have their caps at the poles, while among the 36 cross edges exactly 3tri(Γ) have tip caps. This agrees with the spectrum.

Run `python3 -IB verify.py` for exact integer/fraction checks of pair polarizations, the two characteristic polynomials and their moments on example frames, and a rank-one rational sign test. The templates are not completed graphs. No full anchor exclusion follows merely from the formulas.
