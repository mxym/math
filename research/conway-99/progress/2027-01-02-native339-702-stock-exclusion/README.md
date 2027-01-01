# Four original-inventory prices exclude the whole 702 boundary

**Zhang, Yongxian.** Let N count unoriented genuine 018 axes, F unoriented Fano axes. Assume rank 38, no ordinary 016 and no genuine 026, 121 or 230. At F=1 **N=702 is impossible**. The rank-38 L+226 spectrum, for which F≤1, consequently has N≥703. No individual case from the seven-frame catalogue needs to be ruled out: the inputs here bound how often a frame could occur and the four original inventory prices contradict the resulting necessary integer bins. This is a lower bound and not a nonexistence proof for the spectrum.

The [446 cap-deficit bound](../2027-01-02-native446-cap-deficit/README.md) gives N≥705 if F=0. Its exact tables, together with the [genuine-123 path-surplus bound](../2027-01-02-native123-path-surplus/README.md), require T=H=0 at F=1,N=702: T counts genuine original 123, H original Hoffman 22-sets. There are then 32 integer bins, all with U=323 (genuine unoriented original 028). Of them 20 have Δ=42 and I+Q≤48; the other 12 have Δ=44. Here I is the number of genuine original 339 with independent positive triple, Q the number of genuine original 446, and Δ the original 137 surplus. They are *integer stocks*, not arbitrary coordinates of the real 221 relaxation.

**Proof at the boundary.** At U=323,F=1,N=702 the following four exact inequalities hold together (the first three were normalized at Δ=42, the fourth at Δ=44 and I=48):
```
 I+Q ≥ 1691969/35231 + (96/719)(Δ−42),
   I ≥ 2249/49 + (Δ−42),
  −I ≥ −135350/2793 + (5/114)(Δ−42),
  −Q ≥ −2082/5831 + (5/119)(Δ−44) + (114/119)(I−48).
```
For Δ=42 the first right-hand side is strictly larger than 48, excluding the 20 bins. For Δ=44 the middle two inequalities give I=48. The first inequality still requires Q≥1, whereas the fourth gives Q≤2082/5831<1. Both cases are impossible. No assumption Q=0, auxiliary edge parity or numerical infeasibility appears in this argument.

**Reconstruction of the four full-domain planes.** The four JSON files supply 95+49+49+43 multipliers. The verifier rebuilds each source inequality and equality on all 221 affine coefficients and removes the discovery-only fixing rows by retaining their signed multipliers. In particular the F≤1 inequality used for discovery of the first support is retained as a variable F term, not applied for F>1. All remaining inequality multipliers are nonnegative. Coordinates shown in `planes.py` in order are (1,2F−2,U−323,N−702,Δ−42,I−48). The E=0 reduction follows from T=0. The only extra 137 equality beyond the zero-th moment is its second positive moment. In the [137 histogram](../2027-01-02-native137-double-defect/README.md), let hᵢ be the number with i positive singles, i=8,...,13. With R=693a486, V=8316a2837, K genuine original 236s, and the same d,M as there, these are V, 2R−2V, 28U−2R+V, M, K+2d−2M, Δ−2d+M. Thus 4158a63+693a786=Σ binom(i,2)hᵢ by counting unordered positive-single pairs of the same original 137. Both these rows are exact on T=H=0; they do not equate genuine and raw populations.

Run `python3 -IB verify.py ARCHIVE ../2027-01-01-native236-odd-stock/rows.py` with the pinned rank38-four-families.zip, and `python3 -IB census.py ../2027-01-02-native446-cap-deficit/census.py ../2027-01-02-native339-no-three-leaf-prisms/census.py ../2027-01-02-native339-gram-interval/census.py`. All checks use Python's standard library. The cap-deficit and preceding integer censuses are hash-pinned. For each proposed integer (F,N,U,Δ,Q) the new census intersects its I interval with the first three rounded planes and applies the fourth at the smallest remaining I, its weakest value. No projected survivor is asserted to realize a graph.

Across F=0,...,8 the complete census gives N at least **705,703,700,698,696,693,691,688,686** (whole four-absence domain). Relative to the 446 cap result the two strictly new boundary exclusions are (F,N)=(1,702) and (6,690).
