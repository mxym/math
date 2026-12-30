# Density of occupied 121 triangles at both ends of the native 018 interval

Zhang, Yongxian

Assume rank 38, at least one genuine 018, no ordinary 016 and no genuine 020, 024, 026 or 226, and exactly one native Hoffman 22-coclique C. Let N count the unoriented genuine 018s, and g count positive-charge genuine 121 fields (two on each occupied physical edge). Then the following simultaneous inequalities hold:
~~~
g+2N ≥ 5166,    g+5N ≥ 11127,    g+8N ≥ 17058,    g−8N ≥ −15506.
~~~
Consequently **if there is no triangle meeting C with all three edges occupied, then 2044 ≤ N ≤ 2073**. This is 30 of the [previous 120 possible sizes](../2026-12-30-first-native-hoffman-dichotomy/), not an exclusion of those 30 or of the other sizes without the stated triangle condition. At N≤2000 at least 44 distinct triangles meeting C must be full, and at N=1959 every edge of the entire graph must be occupied and **all 154 triangles meeting C are full**. More generally, on this end of the interval:
~~~
N                1959  1960  1961  1962  1963  1964  1965
g at least       1386  1380  1372  1364  1358  1350  1342
missing edges ≤     0     3     7    11    14    18    22
~~~
In particular at least four C-points have all fourteen incident crossing edges occupied when N≤1964: each missing crossing edge can spoil fullness at just one C-point, and there are at most 18 missing edges overall. These bounds concern the necessary edge occupancy of a physical graph; no graph is constructed.

**Exact price and parity.** The four stored nonnegative combinations are verified in every one of the original 221 rational coordinates. Use the first native dichotomy's complete original definitions and its nonempty-branch hypotheses, including 1959≤N and g≥1076. Extra tangent inequalities are merely (N−j)²≥0 with N²=N+2Σ aᵢ for the true 018 pair inventory. The absence of 016,020,024 kills the two 018 angles 8,6 and the displayed physical boxes containing one of those costs; it does not kill the raw nonunit 026 shell. The root cost-26 interactions used in the inherited cone are justified by the [six-family table](../2026-12-29-short-pair-026-ledger/) and the dichotomy's specific argument, not by declaring every raw 026 impossible. For even slopes both g and the left side are even by the [no-024 edge reflection theorem](../2026-12-30-first-native-hoffman-dichotomy/). The seven-entry table uses the slope-eight certificate with just its N≥1959 term separated out as shown in the checker; all other terms keep their original signs.

**Transfer to triangle counts.** The 231 physical triangles partition all the edges; as C is independent exactly 154 meet C and 77 are exterior. If b of the former are full, at most 3·77+2·154+b=539+b edges are occupied. Thus b≥g/2−539. This is the physical count from the [inner-link theorem](../2026-12-30-hoffman-inner-triangle-frame/); the price does not introduce independent per-triangle variables.

**Replay.** From a checkout with the cited upstream sources, run `python3 -IB verify.py`. For a detached copy pass, in order, the upstream first-native-hoffman-dichotomy verify.py (keep finite.py, overlap.py and forms.txt beside it), the original atlas.zip, base verifier, three-stock check.py, station archive, and signed 337 flags generator. The checker pins the upstream model code, reconstructs its rows up to its certificate loop, and skips only loading that earlier paper's unrelated certificate dump. No LP software, optimization cutoff or saved cone is used.
