# Exclusion of W even with genuine 228 allowed: full genuine-123 refund

Zhang, Yongxian

**Theorem.** In the first rank-38 entrance (some genuine 018, no genuine 026), it is impossible that genuine 016,020,024,121 and 226 are all absent. There is no hypothesis on 228; in particular both the five-marker support **W** and its six-marker extension **W+228** are impossible. This is not a claim that the first entrance is empty. Together with the independently repaired [five-marker L](https://github.com/mxym/math/commit/c1e0e0805f1774661e194eda99df91797e1f4c26) and the [original support census](https://github.com/mxym/math/commit/2eca0c6a239eb2051626ce94a620cd89b6153f72), at least six of the twelve tracked families must occur in this entrance, and the particular six-marker W+228 is excluded as well.

**Correction and scope.** A genuine positive-charge 123 is not one of those twelve tracked families. We do not assert it is absent: a nonunit split 028 can have **one double** and produce a genuine 123; adjacent opposite doubles can also come from genuine 123s. No former upper bound on N, 018 alternating-square price, inferred 21F cover of all bad axes, or price deduced from that cover is used below. The local seven-against-seven incompatibility is retained; it used the actual neutral spectrum, not a 123 zero.

Let S0 count native genuine positive-charge 123s, Snn their nonnative counterparts and F the number of unoriented Fano axes. In the original coordinates,
~~~
S0 = C123−99,             Snn = 344(W123−C123)−14F.
~~~
Indeed the neutral residue norm of the charge-centered 123 vanishes. A nonzero isotropic residue occurs in 1/344 of the averaged maximal extensions; the centered raw global shell is therefore C123+344(W123−C123). This normalization applies to the isotropic shell (rather than the nonisotropic averaging formula); equivalently the 6-dimensional space has (7^3+1)(7²−1) nonzero isotropic vectors, and a maximal isotropic plane contains 7²−1 of them. A nonunit raw123 is either one of the 99 stations or d_x+s, where s is an oriented Fano with s(x)=−1. The +2 site x is unique and conversely all seven negative sites on each oriented Fano give such a field. A +3 forces a station; a −2 translates to a charge-two norm-22 field positive at that station, which violates mass equality. The rank-38 native Fano shelf is empty, not the global Fano shelf. Thus the stations account for the native correction and 14F for the nonnative one, as in the [extension and native 123 accounting](../2026-12-21-rank38-seven-types-force-226/README.md).

**Physical marking.** Denote by K=a7 the genuine unordered acute-angle-seven 018 pairs, by L22 the actual unoriented 022s, by U0 and U1 the numbers of actual (22,22,28) boxes with native and nonnative long 028 respectively. At each 022 root let m be its splitting count and d its number of native-long unordered splitting pairs. All pairs are of the stated box type, because 016,020,024 are absent; thus summing m,d,binom(m,2) gives K,2U0,2(U0+U1). Write b for the number of pairs with *nonnative* nonunit long axis and b_all those with nonunit long axis regardless of native status. By the [six positive root theorem](https://github.com/mxym/math/commit/d62d58c27754afb45d52075477c3fbc7d30faa79),
~~~
Σ b ≤ Bn := 126F+16Snn,         Σ b_all ≤ Bt := Bn+36S0.
~~~
These are counts of real 022 **ends**, not merely different 028 axes.

Delete at most d+b splittings to leave only distinct pairs with nonnative unit long 028 (one endpoint from every offending pair). Choose one largest remaining pure subset at each root, of size c≥m−d−b. The [seven-signature proof](https://github.com/mxym/math/commit/4e8c25a3689391bae941e7523e061a6fdc12339a) applies to the resulting set independently of its original Fano-budget argument: disjoint private sites make its 22-column Gram off-diagonal ±6, giving at most four in each switchably all-negative group; actual finite rank ≤3 then gives c≤6, and actual rank 4 or 5 has no radical and pure words are distinct, c≤7. The seven-case has the unique rank-five signed Gram. Nothing here invokes the absence of 228. If J roots have c=7, then J≥K−6L22−2U0−Bn. Each contributes 21 end marks on nonnative boxes. The [double-seven incompatibility](https://github.com/mxym/math/commit/b913e1cf6ec8c3a311f3e2a627844f6b14493c27) gives 21J≤U1: its only shelf assumptions were that 016,020,024 and raw026 are absent. The first three raw neutral shells are unit-only and the last requires 121 or genuine 026, both absent. This includes nonunit triple sums used in the 882-case exclusion and does not change when 228 is allowed. In particular
~~~
P := 21(K−6L22−2U0−Bn)−U1 ≤ 0.                     (1)
~~~
A native-long pair has already been deleted in d, so it is not charged to Bn a second time.

For the separate second-order inventory first delete b_all offending edges to leave h mutually private-disjoint splits. The underlying [graph packing proof](https://github.com/mxym/math/commit/131107e230febb23f67393d2e69ac6d15f33bcd2), without its old global Fano refund, gives h≤10. Further deleting ≤d gives h≤7+d. Then binom(h,2)−3h≤5d. By the [finite 022 ledger](https://github.com/mxym/math/commit/3a758da8eb553bb0eb66fd1f015acc54df10ee36), m≤16, so adding one splitter from h to m increases binom(m,2)−3m by at most 12. Hence
~~~
2(U0+U1) ≤ 3K+10U0+12Bt.                             (2)
~~~
Here the native payers have deliberately been conservatively budgeted at 36 ends per actual native 123; no four-dimensional nonnative argument is used for them.

**Exact contradiction.** With (2), but **without** (1) as a premise, the exact 221-coordinate certificate proves
~~~
P/1000 ≥ 22233155113713459/1220500283156000 .
~~~
Consequently the integer P is at least 18,217, contradicting (1). No integer interval for N was imposed. The other new rows with nonzero multipliers are c4≤3H and U0≤3H, H=C028/2; these follow from j≤3 on every native 028 including all double types by the [123-free cap](https://github.com/mxym/math/commit/9e3331da1fc0f1814bddd1fc5fd2856ae2f632a8). The inherited 2F≤4 row uses the Fano-angle exclusions from no024 and no020 and the obstruction to three orthogonal Fanos; it does not assume F=0 or absence of 228. The other priced rows are from the unrestricted first-entrance frame/overlap inventory and missing signed flags, not W's earlier 018/028 numerical windows.

**Replay** in the repository: `python3 -IB verify.py`. Alternatively pass the atlas zip, base verifier, stock verifier, station archive and 337 flag code as described in the [initial marker prices](../2026-12-29-five-marker-022-split-demand/README.md). The single strict certificate checks 114 nonzero rational multipliers on all 221 coordinates; the D=0..12 relaxed interval contains the forced D=0, and J runs over all 0..42. The six-root and double-seven physical enumerations are separately reproducible from the linked proofs.
