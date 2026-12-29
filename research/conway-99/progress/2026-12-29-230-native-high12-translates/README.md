# Three literal forbidden 127 translates cover the missing native-anchor columns

Zhang, Yongxian. In the same rank-38 four-family one-high, twelve-odd native-anchor chart as the [second quotient batch](../2026-12-29-230-native-high12-second-quotient/README.md), four more representatives are impossible: (population,index)=(1,1),(1,7),(1,8),(3,20). Charts 1:1 and 1:7 need no extra column deletion. Across the remaining two charts only three actual-root/block-type columns require a new argument; each forces an actual forbidden integral charge-one cost-27 field. The four charts do not occur in the 99 base, three reflected, ten first-quotient or nine second-quotient exclusions, leaving 62 (35/22/5). The enclosing five-splitting case and the four-marker support are not excluded.

Write H=(z,δ₁,...,δ₅), with charge vector (4,0,...,0), and let Q be the 6×6 Gram matrix of their [native residuals](../2026-12-29-230-native-anchor-projection/README.md). For any integer w whose entries sum to an even integer, X=H w/2 is an integral field because all six coordinates have the same parity at every station. Fix an exterior station v and its four anchor neighbors B. Write dᵥ=(3I−Adj)eᵥ and F=X+dᵥ. Its residual squared norm is
~~~
 n=wᵀQw/4+126+21 w·g(v),
~~~
where g(v) is the six-vector of residual coordinates at v. Indeed the projection formula gives ||ℒ(dᵥ)||²=126 (charge one, norm 23, sum on C = −4, squared sum on C =4). For a residual h, h·ℒ(dᵥ)=3h·dᵥ=21h(v), since it is neutral and zero on C. For any original integral field f put μ_f=(3q_f−Σ_C f)/7; thus μ_F=μ_X+1.

**Explicit inverse translate.** Let σ=±1. Choose a target charge q and integer μ and actual integer coordinates x_i on C satisfying
~~~
 x_i ≡ σ(F_i+μ_F)−μ mod 3,         Σ_C x_i=3q−7μ.
~~~
There is an integral field of charge q with these coordinates and residual σℒ(F). Indeed solve 4t−7b=μ−σμ_F over the integers. For c=−1_C take
~~~
 f' = σF + tc + b·1 + Σ_{i∈C} [(x_i−σF_i+t−b)/3]d_i .
~~~
The brackets are integers by the displayed congruence, and the value on coordinate i is x_i because C is independent. Summing the charges (2 for c, −9 for 1, one per d_i) gives q by 4t−7b=μ−σμ_F and the prescribed sum. Directly from the native residual formula ℒ(c)=ℒ(1)=ℒ(d_i)=0 for i∈C. Hence the exact cost k of f' satisfies
~~~
 9k = n + 21(Σ_C x_i²−μ²) + 18q² .
~~~
The checker uses an explicit integer representative in each prescribed residue and integer steps of ±3 until the correct sum is attained. No assertion of optimality for those coordinates is needed.

All three exceptions force q=1,k=27. The [four-family classification](../2026-12-29-second-main-unique-four-family/README.md) rules out even a nonunit field of that charge/cost: a positive double shifts to a missing neutral 018 (higher values are below the minimum); a negative double shifts to missing unit-only 226 (larger absolute values are below its charge floor). A unit 127 is absent by the support. No numerical or relaxed feasibility result is used here.

Reproduce with `python3 -IBu replay.py` from a full checkout, or pass `--base /path/to/230-native-high12-clusters`. The edge-price checker is the previously published literal one, except that on any negative original-column coefficient it now requires the supplied explicit field construction for that exact role and block. It checks 44,357 original columns, 1,763 edge types and 8,742 auxiliary variables; minimum strict gap 3,665,843,672. All negative original columns must be individually accounted for and every supplied exception used.
