# An exact triangle partition for every 337 field

Zhang, Yongxian · 20 December 2026

Take a signed-unit field of type 337 on a hypothetical SRG(99,14,1,2); thus its two positive sites P, 35 negatives N and 62 zeros Z satisfy A b = −4b − 6·1. No assumption on Seidel rank or graph symmetry is needed. Write θ for the number of all-negative triangles and t for the number of triangles of type PZZ.

**Theorem.** The number of all-zero triangles is exactly **31 − θ − t**. In particular every 337 has at least 17 all-zero triangles. If no oriented signed-unit 026 exists in the graph (or in the fixed maximal extension in which the 337 is eligible), then t=0 and 0≤θ≤7: it has between 24 and 31 all-zero triangles, with exactly 31 in the triangle-free-negative branch.

## Proof

By the [unit transfers](2026-12-20-unit-26-37-transport.md) the two positives are nonadjacent. For a vertex x outside P put a=d_P(x). If x is negative then d_N(x)=2+a; if zero then d_N(x)=6+a and d_Z(x)=8−2a. Each positive has ten negative and four zero neighbors. Hence
```
e(N)= (2·35+20)/2 = 45,
e(Z)= (8·62−2·8)/2 = 240,
e(N,Z)=12·35−2·20 = 380.
```
Every edge occurs in just one triangle. The neighborhood of a positive is seven disjoint pairs. If t_p of those pairs contain two zeros, exactly 3+t_p contain two negatives and 4−2t_p are mixed. Sum over the two positives to obtain the P rows below. The 45 negative-negative edges give the ZNN row. The 380 mixed negative-zero edges then give NZZ, and the 240 zero-zero edges give ZZZ. The entire partition is
```
PNN = 6+t,       PNZ = 8−2t,         PZZ = t,
NNN = θ,         ZNN = 39−t−3θ,     NZZ = 147+2t+3θ,
ZZZ = 31−t−θ.
```
The rows sum to 231. Each positive has t_p≤2; the [negative-triangle bound](2026-12-20-337-negative-triangles.md) gives θ≤10, proving the unconditional lower bound. Without 026, the unit transfers give t=0 and the stronger negative-triangle bound gives θ≤7, including θ=0.

## Coupled populations

Sum over all 337 fields, or just those eligible in one fixed maximal extension. Let B count these fields, Θ their NNN incidences, and Z₃ their ZZZ incidences. The unit transfers identify the total of t exactly with the number E₀ of incidences of a zero-capped negative edge on an oriented unit 026. Thus Z₃+Θ+E₀=31B. In particular, if U counts the oriented unit 026 fields, E₀≤4U because either sign has at most four edges. The published bound 2Θ≤14B+3H, with H the number of marked positives supporting a PZZ triangle, gives the stronger joint inequality 2Z₃≥48B−2E₀−3H≥48B−5E₀≥48B−20U; here H≤E₀ since each counted positive supports at least one of those triangles. These are incidence counts, not counts of distinct triangles in the unmarked graph. No family is ruled out by these identities alone.

## A root triangle missed even by the positive neighborhoods

Suppose unit 026 is absent. Every 337 has at least
```
max(7−θ, 2θ−8) ≥ 2
```
all-zero triangles anticomplete to both positives. To see this, the eight zeros adjacent to a positive are distinct (there are no common zeros). For each such site, its unique positive neighbor is paired with a negative in its neighborhood matching, since PZZ is absent. The remaining pairs use six zeros and six negatives. The number of all-zero triangles through this site therefore equals the number of negative-negative edges capped there, and is at most three. The total number of all-zero triangles meeting the eight sites is at most their total count with multiplicity, at most min(24,39−3θ). Subtract from 31−θ. The displayed bound has minimum two over the integers 0≤θ≤7. In the case θ=0 it gives at least seven such triangles.

Thus one may always choose a root triangle consisting of zeros, with both positives among its sixty far vertices. Each of its three twelve-site wings contains exactly six negatives and six zeros: a zero root site misses both positives and must see six negatives. The far vertices consequently consist of two positives, seventeen negatives and forty-one zeros. This is a compulsory marked-root reduction, not an elimination of these remaining labelings.
