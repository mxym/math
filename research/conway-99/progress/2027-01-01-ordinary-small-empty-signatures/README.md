# Induced empty sets, forced zero squares and their complete small signature census

Zhang, Yongxian

Let E be the n physical stations belonging to no ordinary 016 line of a putative station-rank-38 SRG(99,14,1,2). No palette is restricted. Fix the actual induced graph H on E. Around a physical station x set R=N(x)∩E, b=|R| and t_E=e(H[R]); the latter edges are precisely the mate pairs within R. For each remote empty y (neither x nor adjacent to x) its empty common-neighbor count is |R∩N_H(y)|. Write n₀,n₁,n₂ for the counts with respectively zero, one and two empty common neighbors.

In the terminology of the [half-square theorem](../2027-01-01-ordinary-half-square-transfer/README.md), a **zero square** is an induced square that has neither a full ordinary line nor a three-corner half. Any square containing two or more empty corners is zero. We count precisely the squares certified zero in this way, without saying that these are all zero squares.

* At nonempty x their number is binom(b,2)−t_E+n₁. At empty x it is 12b−binom(b,2)+t_E+n₀.
* If H has e edges, w induced three-vertex paths, and c induced four-cycles, there are exactly L=binom(n,2)+11e−2w+3c such squares. Summing their **empty** corners gives Z=2(binom(n,2)+11e)−3w+4c.
* Consequently at an empty x its external-height-two count obeys 2z_x≤84−12b+binom(b,2)−t_E−n₀, and globally 2Σ_{x∈E}z_x≤84n−Z.

**Proof.** The two common neighbors of any remote y are nonmate tips at x and label a unique induced square. At a nonempty x either both tips are empty, giving binom(b,2)−t_E regardless of y, or exactly one is empty and y is also empty, giving n₁. At an empty x, first count nonmate pairs with at least one empty tip: each empty tip participates in twelve and the pairs with both tips empty were counted twice. Among squares with neither tip empty, exactly n₀ have a remote empty. Each of x's 2z_x half-squares missing x is distinct, and none contains another empty. For the global census a physical edge lies on twelve induced squares, one for each exclusive neighbor of either endpoint; a nonedge lies on just one. Three selected corners belong to one square precisely if they induce a path; four do so precisely if they induce a cycle. For 0≤r≤4, the indicator r≥2 is binom(r,2)−2binom(r,3)+3binom(r,4); multiplying the indicator by r gives 2binom(r,2)−3binom(r,3)+4binom(r,4). Sum over squares by their r empty points.

## A nonempty station: an extra debit and an exact global middle count

Write m,k,j,s,U,O,I,z for the variables of the [half-square theorem](../2027-01-01-ordinary-half-square-transfer/README.md). Among the 14−k unused tips there are b empty and d=14−k−b nonempty. Let t_ED denote the number of mate pairs with one tip in each of these two sets. Define

    B=binom(14−k,2)−(7−k+j),     Δ=max(0,n₁−bd+t_ED).

Of the n₁ squares having empty opposite and exactly one empty wing, at most bd−t_ED have the other wing unused. The others are zero squares outside the B double-unused slots. In B every square is zero except possibly a single half missing x, counted by R*. Thus there are at least B−R*+Δ zero squares through x. With R_h, P, X denoting single-half roles (hole, middle, endpoint at x),

    R_h+P ≤ U−B+R*−Δ,             P≤U−B−Δ,
    O−I ≤ m−2z+U−B−R*−Δ,          O≤m+U−B−Δ.

Here the deduction uses only that a zero square consumes an uncovered remote at x, as do the singleton middle and missing roles; their remote labels are all distinct. The second inequality uses R_h≥R*. Together with the height transfer theorem this subtracts Δ in its corresponding cap on z. If only counts are known, taking t_ED=0 is safe. For the directed traffic O₀ to empty tips, let t_EA be the number of empty-active mate pairs at x. There are at most bk−t_EA eligible empty-active labels and at least Δ of these labels give empty opposite points, hence

    O₀ ≤ bk−t_EA−Δ,     O₀ ≥ max(0, bk−t_EA−(U−B)).

The second bound charges all missing empty-active labels against U−B. These are genuine incoming/outgoing counts, not bounds on distinct fields in the whole graph.

Let P^E_x count single halves having their middle at the nonempty x and their missing corner in E. The two wings must be nonempty active tips at x, so P^E_x≤n₀. Each nonempty uncovered opposite point occurs in at most one of the middle or missing roles at x. Moreover x cannot be the missing corner of a single half having an empty opposite point: that opposite is its occupied middle. From the [uncovered degree](../2027-01-01-ordinary-half-square-transfer/README.md), U'_x=U−n+b at a nonempty station. Thus

    R_h+P ≤ U'_x+P^E_x,    O₀ ≤ X = m−2z+R_h+P,
    Σ_{x not in E} P^E_x = 2Σ_{e in E} z_e = (1/2) Σ_{x not in E} O₀(x).

The sums follow by assigning each half at an empty hole to its unique nonempty middle; its two endpoint-to-hole edges are both unused. There are no double halves at empty stations. Keeping the integer P^E_x optional does not change any earlier price.

## Complete n≤5 interface

The standard-library module `empty.py` includes all possible induced H up to vertex relabeling after excluding only excess internal common-neighbor counts. For each fixed labelled representative H it yields every *integer necessary census* for counts v_R of nonempty sites with each E-neighborhood R; it does not assert graph realizability. It imposes that for a candidate vertex with signature R, its common neighbors in E with each empty point respect λ=1 or μ=2, and that each pair inside R has residual capacity after its known common neighbors in H. It keeps the exact physical sums

    Σ_R v_R=99−n,        Σ_{R contains a}v_R=14−deg_H(a),
    Σ_{R contains a,b}v_R=2−[a~b]−|N_H(a)∩N_H(b)|.

Enumerate v_R for |R|≥3 between zero and the minimum remaining pair capacity, consuming all the pairs of R. Once these values are set, the pair-only populations are uniquely determined by the residual pair counts, then the singleton and empty-signature populations by the other two displayed moments. Only negative populations or forbidden signatures are discarded. The populations are ordered by the ordinary binary masks on the n labelled vertices; signatures related by an automorphism of H are *not* silently merged.

| n | induced graph candidates | integer censuses across their representatives |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 4 | 7 |
| 4 | 9 | 69 |
| 5 | 21 | 2415 |

Run `python3 -IB verify.py`. It regenerates the tables, tests all single and pair moments and, on every candidate, directly checks that the nonempty and empty local forbidden-square counts together are **exactly 4L**. As a reusable interface, `allrows(n)` yields (H,tuple of v_R); `signature(n,H,R)` returns (b,t_E,(n₀,n₁,n₂)) for a nonempty vertex. For an empty vertex a use `signature(n,H,rows(n,H)[a],a)`. The proof and checking code do not use any relaxation or solver for the whole 99-star price.

The independent coefficient recurrence in regression.py orders the larger signatures differently and counts their capacity-bounded multiplicities by cached coefficient recursion. For n≤5 the residual singleton count at any point cannot be negative: at most 2(n−1) pair-capacity incidences can be charged there, while its required nonempty degree is at least 14−(n−1). The unused-signature count is nonnegative since n+14n<99. Thus pair-feasible large-signature assignments already have unique nonnegative lower fills. The checker compares the two counts separately on every H.
