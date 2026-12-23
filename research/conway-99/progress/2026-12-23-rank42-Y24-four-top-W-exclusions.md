# Four complete upper inventory layers from a localized Hoffman price

Zhang, Yongxian.

Scope: rank-42 no-Fano M51/Y24 phase of the preceding fixed-Hoffman theorem (404b4ca3738aad66b8b1adaf28ca32cb6c88b485). The pairs (t,W)=(0,616),(2,612),(3,611),(4,610) are impossible for *every* auxiliary inventory E,R,T. The five allowed W intervals accordingly shrink to [556,614], [557,613], [558,610], [559,609], [558,608], without implying that every remaining value is realized.

For each genuine 22-coclique C write c=−1_C, h_C and l_C for the genuine native 123 high/low counts at angles 11/−3. Let B be the overlap-one graph on the 51 cocliques. The overlap-eight degree is 50−d_C, where d_C is degree in B; each distinct pair has overlap 1 or 8. Set e=|E(B)|=1275−T and e0=1339−2W+3t+R. Substituting E=2(W−360−3t)−R in the established T≤656+3t+E gives e≥e0. The preceding nonnegative price decomposition further requires 38R+56(e−e0)≤308298−500W−797t−17(4−t).

**Local, not merely signed, low-flag budget.** In the low-flag transfer (858e3c5b43a30b1bde78b431c5cec939b103e317 and the strengthened inverse bound), label its map by the actual C: w=f+c has w·c=19. The off-baseline part uses ≤3 inverse flags per residual w, hence ≤3R in total. The baseline overlaps can only be the negative-edge translates w=f0+D_u+D_v with f0 a genuine native 123 and uv a negative edge. The coclique test reads 19=f0·c+D_u·c+D_v·c, where the first term is ≤11 and each station term is ≤4 (equality outside C). Thus f0·c=11 and u,v are outside C. The high partner c−f0 is integral of charge 1 and norm 23, with +1 at u,v. It is genuine: it cannot be a station D_x, since a station has only one positive coordinate, and that is +3. The existing native 123 edge lemma gives at most one positive edge. Hence for fixed (f0,C) the edge uv, then w and f, are uniquely determined. This high-flag payment never changes C. With b_C=max(0,l_C−h_C), this proves Σ b_C≤3R. This strengthens the merely signed Σ(l_C−h_C)≤3R, which alone would not suffice.

Subtract the previous per-C price lower bound p_C≥4−t from the exact host equality and use q_C=50−d_C. Then b_C≥f(d_C) with f(d)=max(0,ceil((84d+36(W+t)−22542)/18)). Put m=4 for the (0,616) layer and m=5 for each other layer. Directly for d=0,…,50, f(d)≥c(d−m)_+ with c=3 or 4 respectively. Thus X=Σ(d−m)_+≤floor(3R/c), Y=Σ(m−d)_+=51m+X−2e. This already contradicts e≥e0 for both (0,616) and (4,610). For (3,611) this leaves only R=0,2; for (2,612) only R=0,2,4,6,8,10. R is even because E is even.

**A spectral degree-sequence test.** The real centered coclique Gram is 7(2I−B)+(28/9)J: its diagonal is 154/9, off diagonal −35/9 or 28/9 for overlaps 1 or 8. Hence λ₂(B)≤2 by the min-max principle, and ρ=λ₁≥μ=average(d)>2. With σ²=average(d²)−μ², testing the positive semidefinite (B−ρI)(B−2I) on the ones gives ρ≤μ+σ²/(μ−2). Set L=min(max(d), μ+σ²/(μ−2)). Since B is nonnegative symmetric, its eigenvalues lie in [−L,L]. The polynomial P=(x+L)(x−2)(x+2)² is nonpositive on [−L,2] and increasing for x≥2. Consequently tr P(B)≤P(L). Since tr B³≥0, tr B²=Σd, and tr B⁴≥2Σd²−Σd (square the nonnegative integer off-diagonal entries of B²), this implies
   2Σd²+(2L−5)Σd−8Ln ≤ 2L(L−2)(L+2)².
The same inequality holds with the very same L after deleting isolated vertices, since only zero eigenvalues have been deleted.

The short exact standard-library verifier lists the partitions of X as positive excesses above m and of Y as positive deficits below m, uses all the preceding integral constraints, then tests the polynomial with exact fractions. For (2,612) the six even residual stocks give 141,113,113,91,33,7 histograms before the spectral test and only one after it: R=2, degree 6 once, 5 forty-eight times, 0 twice, L=31/6. Removing those two isolates makes the same inequality false. For (3,611) the 4+1 histograms all fail immediately. No graph drawn from a random-degree model or unverified numerical spectrum is used.

Run python verify.py (standard library only).

Independent standard-library replay reproduced the complete counts in every residual-R sector, including the only intermediate histogram at t=2,R=2 and zero upon deletion of its two isolates.
