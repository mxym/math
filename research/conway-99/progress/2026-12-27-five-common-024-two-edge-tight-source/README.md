# One two-positive-edge tight 125 excludes all five-common-positive 024 partners at its signed square

Zhang, Yongxian

At every rank, fix a genuine 125 field y with exactly two clean signed square keys and two positive edges. Fix either key. There is **no** genuine 125 y' with the four signs of this key in the same places, exactly five common positive sites with y, and squared distance 24 from y. The second field need not be tight. Its two common negative gates need not be isolated. This closes the entire two-positive-edge-source stratum of the five-common-positive 024 problem, not all 024 pairs.

A doubled coordinate of F=y−y' would, after a suitably signed station translation, yield a charge-one field of square at most 24+23−28=19, below its minimum 21. Thus F is a unit neutral 024. Denote its positive shore by I=A∪E and negative shore by J=A'∪D. The two-element sets A,A' are the private positives of y,y', and the ten-element sets D,E are their respective private negatives. There are five common positives K and eight common negatives M. The positive-overlap inequality in the [125 reconstruction proof](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c) rules out any internal edge of K at squared distance 24: with five common positives and one common positive edge, the squared distance is at most 22. As the two positive edges of y form a matching and K is independent, its complement A contains exactly one endpoint of each edge, hence A is independent too.

Write e for the equal numbers of internal edges on I and J. A signed site's opposite degree is four plus its same-shore degree. Let d be the same-shore degree on their union, and J2=Σ binom(d,2). At an exterior site x let h(x) be the number of neighbors in either shore. The usual degree and pair-witness counts of a 024 give

    Σ_out h=120−4e,    Σ_out binom(h,2)=60−9e−J2,
    Σ_out [1−h+binom(h,2)]=15−5e−J2.

For instance, when counting unordered I-pair witnesses throughout the graph, their total is 12·11−e. Inside I the same-shore pairs debit Σ_{I} binom(d,2) and inside J the debit is Σ_J binom(4+d,2). This gives the second formula. The bracketed integer is nonnegative, at least h−2 at a common positive, and at least 1−h at a common negative. Write T=Σ_K h−Σ_M h. Then

    T ≤ 2·5−8+15−5e−J2 = 17−5e−J2.

Conversely summing Ay=−4y−2·1 over I gives T=24−8·2+e(D)+e(E)−e(A)−e(A')=8+e(D)+e(E)−e(A'). Indeed the interior neutral degrees yield 2e−Σ_A d−Σ_{A'}d, exactly that difference of four edge counts. Always e(A')≤1, so e≤2. If e=2, both inequalities force T=7, e(A')=1, e(D)=e(E)=0 and J2=0. In particular J must be a matching of two edges. The positive pair A' is already one edge, and its complement D in J is independent; hence a second edge disjoint from A' cannot exist. Thus **e≤1**, without any tightness hypothesis on y'.

Consequently e(D)≤1. Counting opposite-shore incidences at A,

    e(A,D) ≤ e(A,J) = 8+Σ_A d ≤ 8+e ≤ 9,

because A is independent. One final old-only counting bound uses c(i)=|N(i)∩K|. The [common-positive witness proof](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c) has total slack 4−a−a' when K is an independent five-set, m=8 and its private-edge incidence bonuses are a and a' respectively if the private pairs are independent. Here the old a=2 exhausts two units, even if the new private pair A' is an edge (then only actual new K-to-A' incidences are counted). Explicitly, the old and new negative K-incidences together total at least 60+2. The linear witness bounds available for both shores total 36+8+5·4=64. In the single-counted D and the double-counted M, the already spent slack is

    Σ_D (c−1)(c−2)/2 + Σ_M (c−2)(c−3)/2 ≤ 2.

Other stations only use nonnegative slack. This stated inequality does not assume a'=0, or treat the new matching as incident to K.

The checker regenerates the [complete 371 tight signed 25-boards](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785), selects the 308 with two positive edges, either marked square, each independent five-set K containing its positive diagonal, and every ten-element D among the old negatives missing its two gates. There are 4,932,928 cuts. The displayed old-only slack leaves 49,638; at most one edge internal to D leaves 40,989. The possible sorted D-degrees of the two private positives of y and their counts are

| degree pair | (3,7) | (4,6) | (4,7) | (5,5) | (5,6) | (5,7) | (6,6) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cuts | 263 | 4,182 | 3,627 | 4,479 | 19,385 | 4,058 | 4,995 |

Every sum is at least 10, contradicting the necessary upper bound 9. These are finite input cuts, not counts of realizable graphs. A partner that does not respect both old gate signs is outside this theorem. Run `node verify.cjs ..` from this directory; no packages or numeric solver.
