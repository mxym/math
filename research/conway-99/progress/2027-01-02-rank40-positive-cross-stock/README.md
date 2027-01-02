# Rank 40: two simultaneous lower bounds with arbitrary 337 and 228 populations

Zhang, Yongxian

Work on the original rank-40 chart of a hypothetical SRG(99,14,1,2). Write Nabc for the graph-wide genuine signed-unit population on that label (both neutral orientations, positive charge once). If **raw 016,020,026 are absent**, then
~~~
 44731349 N127 + 112544019 N226 + 95559940 N230 ≥ 95376710007,
  1266963 N125 +    626438 N127 +  6492252 N226 ≥  1841629104.
~~~
No bound or absence is imposed on 337 or 228. Thus if N127=N226=0 one needs **both N125≥1454 and N230≥999**. In particular the support among the twelve tracked labels is not contained in either {018,024,125,228,337} or {018,024,228,230,337}. This is not an exclusion with 125 and 230 both allowed. Earlier near-face and [125 population](../2026-12-24-rank40-pop125/) results already handle various proper subfaces; we do not count those again.

**Stock coordinates.** Append the fourteen actual pair/box coordinates from the [rank-40 018 palette theorem](../2026-12-24-rank40-018-palettes/) to the 139 original coordinates. N=G018/2 is an unoriented line count. The first eight added coordinates count unordered distinct 018 pairs at absolute scalar products 0,1,2,3,4,6,7,8: these exhaust the possibilities without raw 016 or 026. c3,c4 distinguish projected proportional pairs at three and four, T0,T1 mixed 020/024/028 boxes, U0,U1 complementary 022/022/028 boxes. Raw 026=0 implies genuine 121=026=0. No absence is imposed on unlisted shells, notably 022,028,333,335.

Use the previously proved stock and integer-square rows, including all 337 contributions: in the old zero-337 expression for L022 add B/2, B=N337. Thus stock22/6 adds 20B and the local cap 10L022−E7 adds 5B. Here E8 and T0,T1 vanish because their 020 is absent; no 337-dependent zero atom is used. On the short 024 axes the remaining cap is E6≤2L024. The other non-chart rows are the native/nonnative 028 pair bounds and the tangent inequality (N−t)²≥0 from the same 018 palette theorem. Every color equality is unrestricted.

**A finite Gram test retaining collisions.** For the rank-40 form diag(1,1,1,3) over F7, enumerate the 175 norm-four points modulo sign. Pick representatives only to label columns. Form an integer matrix whose row at X has its entry T(X,Z) depending on whether Z=±X, and otherwise on X·Z modulo 7. The diagonal is assigned its own coefficient, different from independent pairs at the same finite product. The parity p=0 or 1 makes this a well-defined even or signed kernel upon changing representatives. The small integer entries are given in angular.py. The matrix TTᵀ divided by its positive common diagonal is a Gram matrix K. Witt extension shows the normalized entry for independent X,Y depends only on their product, including degenerate planes; both proportional cases are calculated separately. On real normalized 018 vectors use the kernels 1, t/18 and (44(t/18)²−1)/43 in matching parity. These are Gram matrices of constants, vectors or centered symmetric squares in dimension 44. The entrywise product is a Gram matrix of tensors. Its sum over physical axes, with repetitions of finite classes allowed, is nonnegative. In that sum keep the actual proportional correction c3 for residue −X and c4 for +X; all other products use the independent value. In particular the computation neither assumes distinct finite images nor replaces the signed scalar product by an unsigned one before changing both signs consistently.

**Exact prices.** The two supplied certificates have respectively the displayed maximal supports. Each is a nonnegative combination of 23 valid inequalities and a signed combination of 15 equalities, equal to (0,…,0,−1) in all 153 coordinates. Keep the three raw absences, but release the charged absence equalities by moving them to the other side of each identity. Their exact coefficients give the two displayed rows. The two bounds must both hold; they are not disjoint ledgers to be added.

**Optional removal of raw 020 absence.** Normalize the preceding two left sides so the right side is 1. With only raw 016,026 absent, add respectively
~~~
 (610088831/254337893352)G020 + (1395368975/1017351573408)G024,
 (180111/5729512768)G020 + (552975/467715328)G024
~~~
to those normalized left sides. Indeed these are directly the corrections from the [020-release proof](../2026-12-24-rank40-pop125/): if J counts the 020/022/030 boxes and T=T0+T1, then E7≤10L022+J/4, J≤3E8/2+3T, E8≤4L020+T, E6≤8L024, T≤15L024. L020=G020/2 and L024=G024/2. Write i,e for the positive/equality prices, j=i(22cap)/4, v=−e(E8)+3j/2>0. The needed G020 and G024 correction coefficients are −e(abs:020)+2v and [6i(24cap)+15(v+max(−e(T0),−e(T1))+3j)]/2 respectively. All other used rows remain valid when 020 is freed.

Run `python3 -IB verify.py` after restoring the two gzips of the [original three-station chart](../2026-12-21-rank40-42-original-three-station/). Alternatively pass that directory and the path to the published rank40-pop125 verify.py, in that order. Only the Python standard library is needed; the three source objects are SHA-256 checked. No optimizer or inferred zero price is part of the replay.
