# A square-marked 226 avoids Fano angle seven; the unique minimum-price extension of a tight 21-set

Zhang, Yongxian

**All ranks.** If a true 226 field g has nonadjacent positive pair H and is negative on their two common neighbors P, every neutral signed unit field f of square 14 whose support misses P and H satisfies |g·f|≤6. This theorem is independent of marker absences and of any 337 family.

Use the [all-rank square decomposition](https://github.com/mxym/math/commit/ca838597d814bd4bc5ba2cbeeaa4d7fa62e2af7b). Away from the corners there are the four caps M, the 20 vertices A seeing P only, the eight negative G and twelve zero Z seeing H only, and ten negative T and 41 zero D0 seeing neither. The exterior negatives of g are M∪G∪T. In particular every A has three exterior negative neighbors, since its four negative neighbors include one of P. Each D0 has four negative neighbors, all exterior. For L=M∪G, the [nine physical degree profiles](https://github.com/mxym/math/commit/be52d3da0e7bc5ea2f5b15470568908e2739d62a) give every D0 point degree at least one into L, with at most one of degree one. These profiles hold for every such square-marked 226 at all ranks.

Write F+,F− for the two shores of f, each of size seven. Each is independent, every site on it sees four opposite sites, and any exterior site has at most one neighbor on each shore. Indeed the eigenvalue −4 forces at least four opposite adjacencies per site. By μ≤2 every pair of points in one shore has at most two common neighbors; hence the 7·C(4,2)=2·C(7,2) already used in the opposite shore attain the whole budget. Equality forces all cross-degrees four, same-shore degree zero and saturation of every pair. On any exterior point the two shore degrees are equal by Af=−4f.

Orient to g·f=7 if the assertion fails. Since the four corners are absent, F− would lie in the exterior negatives of g and F+ would avoid them. The four opposite neighbors of every F+ therefore exclude A (which has only three exterior negative neighbors). No point of F+ touches P: caps are negative, and A is excluded. Equality of shore degrees at P excludes its neighbors from F− as well. We obtain F−⊂G∪T and F+⊂Z∪D0. The two exterior H-sites can each see at most one point of each shore, so |F−∩G|=|F+∩Z|≤2. There are at least five F+ points in D0. Each of these has all four negative neighbors already in F−, so all its neighbors in L belong to F−∩G. The five points need at least 1+4·2=9 incidences but at most two G sites have degree four to F+, giving at most eight. This contradiction is rank-free.

**Tight 21 extension.** At rank 38 with no genuine 024 or 026, let 21 true 337 fields b_i have the same positive pair P and weighted short-pair count Q=4. Add a further distinct actual field b on P. Its additional score ΔQ is at least two. If it is exactly two then:

* b has the same oriented native residue as one of the three groups of size three;
* its exchanges with that group are 14,14,21; with all other 18 original sources they are exactly 19;
* for the genuine opposite-square 226 g of the original family its common negative support with b has K=15; precisely eight of these are on L, seven are in T and b has no negative on Z;
* b marks at least three of the four caps M. If it marks exactly three, every inequality in the last counting argument below is attained.

This applies to **both** possible placements (000;022) and (000;112) of the original four short pairs. It is a necessary condition on a 22-set containing such a 21-subset, not an exclusion of the last case or of a complete positive-pair fiber.

The [tight-family theorem](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4) and the [leaf gate](https://github.com/mxym/math/commit/ac6cd687495b0b63d7d3b79a20cc7a2b88f43b3b) give orthogonal norm-five native directions u_j over the field of seven elements with multiplicities n=(3,3,3,4,4,4); no short pairs occur within the three-groups. Write w_j for the least residue of r_i−19 at any original source i of group j, where r_i is the exchange with b. It is −u·u_j for the centered norm-five direction u of b. Orthogonality gives Σw_j²=25=4 mod 7. Since r_i≤25, the individual shortage q_i=max(0,ceil((19−r_i)/7)) satisfies r_i−19=w_j−7q_i. The radius bound also follows from the sixteen b-marks on the 24 exterior sites M∪A: any two share at least eight there, plus their two shared negative hats H.

With D=3I−A_graph and D_X=D1_X, the opposite field g=9D_P+D_H−5·1−Σ b_i has g·b=397−Σ(37−r_i)=19+Σ(r_i−19). Since g·b=K−4, this gives the exact integer identity

    7 ΔQ = 23 + Σ n_j w_j − K.

The opposite-square theorem gives K≤16. Even the sole possibility at ΔQ≤1, Σ n_j w_j=0, violates the norm residue. If ΔQ=2 then Σ n_j w_j≤7, and the only allowed profile has one digit 2 in a three-group. Thus its residue is exactly that same oriented old direction (−5=2 mod7), and K=15. The all-rank square table gives ℓ=8. At the other 18 fields the only radii with residue 19 and weighted cost at most two are 19,12,5. A difference at 12 would be a genuine 024, and at 5 would have neutral square 10 below the minimum 14. Thus all 18 exchanges are 19. In the chosen triple the two shortage units could only give (14,14,21) or (7,21,21). Each old triple member has K=8; a radius-seven difference would be a true Fano avoiding P,H with g-product 15−8=7, just excluded.

**A cap-use obstruction independent of rank.** In fact any opposite genuine 337 with K=15, ℓ=8 marks a≥3 cap sites; for K=16, ℓ=8 it marks all four (see the calculation). It marks 8−a members of G, K−8 of T, and 16−a of A. Let A0 be the 4+a unmarked A. A marked T has four neighbors in A but at most two negative neighbors altogether, so sends at least two edges to A0. A marked G has two neighbors in A, one neighbor in H (marked), and its mate in G. It sends at least one edge to A0, plus a second if its mate is marked. The matching on G has at least 8−2a marked sites with marked mate. The 4+a sites of A0 see at most three exterior g-negative neighbors each. Hence

    2(K−8) + (8−a) + (8−2a) ≤ 3(4+a).

For K=15 this says a≥3; for K=16 it says a≥4. The necessary row counts used here are exactly the five rows recorded in the nine-profile theorem.

Replay: `python -I verify.py` (standard library).
