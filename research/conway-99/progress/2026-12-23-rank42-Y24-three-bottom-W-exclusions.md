# Three whole lower inventory layers via an optimized frame and forced native 028 directions

Zhang, Yongxian.

Scope: the same rank-42 no-Fano M51/Y24 chart as 3040df545778d80852d8c776b5b5c9584549996d and d4c34b5eeb0b6e694e44c12d438da4a7c0bda580. The pairs (t,W)=(0,556),(1,557),(4,558) are excluded for every auxiliary inventory. Combining with those results, the five necessary W intervals are [558,614], [559,611], [558,610], [559,609], [560,608], always W≡t (mod 2). None of the five phases is entirely excluded.

**Optimizing Cauchy.** In the shell order 123,125,230,232,333,335,444, let G denote the vector of ordinary centered field sums (averaged over the eight signed grades when appropriate), with G123=V. The universal fixed-station chart gives two exact identities u·G=v·G=0, where
u=(−1,5,−1,1,−3,3,0), v=(−4,2,2,1,0,0,3).
The verifier directly checks rational row membership for both pointed raw-coordinate identities and their charge shifts in the same 143-atom, rank-129 public source used for the nine-shell theorem. Thus e0+xu+yv represents V for any real x,y (e0 selects 123).

Put w=(2,8,4,2,12,6,12), and after removing 99 station columns of zero centroid and covariance 49I put n=(F,(W+t)/2+1,(3W+5t)/4−7,4,2−t/2,3,t), F=W−99. Define q=min_{x,y}Σ(n_i/w_i)(e0_i+xu_i+yv_i)^2. This is just a 2×2 positive quadratic (formula and determinant checked in code). In direction S=Σ_C(2/9−1_C), whose norm² is D=14T−9044, the seven charged shells' combined weighted second moment is at least (S·V)^2/q by Cauchy applied to each individual field, with the signed-grade uniform masses. The exact nine-shell frame including neutral 022 (weight 4) and 028 (weight 1) has total energy 14(W+t)D. Hence the full 028 energy cannot exceed
   14(W+t)D − [7(34F−9R)/3]^2 /q,
using the established positive S·V lower bound. All E are nonnegative even with E≤F, R=2(W−360−3t)−E≥0; T≤656+3t+E and the published host-price slack applies. The verifier loops every integer T,E. For t0/W556 and t4/W558 every resulting energy cap is already negative. For t1/W557 exactly E=388,R=0,T=1047 remains, and the energy cap divided by 98 is strictly between 106 and 107.

**Two disjoint physical energy sources.** Write a_x for the number of the 51 actual Hoffman cocliques containing station x, and let h_f,l_f count high/low hosts of the genuine native 123 field f. For each of its six positive stations x, g=f−D_x has charge zero, norm 28, and −2 at x, the only coordinate that can equal −2 since elsewhere D_x is zero or −1. It uniquely determines x and then f. Its projection on S is 7(h_f−l_f+a_x), because S·f°=238/3+7(h_f−l_f) and S·D_x°=7(34/3−a_x). This uses each oriented g just once, not twice.

Each unordered pair of cocliques meeting in 8 contributes the two oppositely oriented *unit* native 028s ±(c_i−c_j). No oriented difference repeats: its 14 selected stations on either shore determine the unique 22-coclique containing them by the overlap≤8 condition. The squared S-projection is 49(d_i−d_j)^2 since the vector of S-projections of the cocliques is the row-sum vector of 7(2I−B)+(28/9)J, with B the overlap-one graph and d_i its degrees. Therefore
   49 Σ_{f, x positive for f}(h_f−l_f+a_x)^2 + 98 Σ_{ij edge of complement B}(d_i−d_j)^2 ≤ total 028 energy.
There is no collision between the two summands, because the second uses unit fields only. The present last exclusion already follows from the second one alone; no unverified assumption on positive-shore occupancies is needed.

For that last inventory e(B)=1275−1047=228, Σd=456, μ=456/51. The local price from 8d04f6d0, with R=0, forces max degree Δ≤29, and average degree forces Δ≥9. If Δ=9 the deficits from 9 partition 3. With lows of deficits v, each has at least (number of nines)−(9−v) nonneighbors among the nines. Their mixed complement pairs give ≥120 in all three partitions. For 10≤Δ≤29, put z=d−μ1. Then
   Σ_{complement edges}(d_i−d_j)^2 ≥ [51−Δ−min(Δ,107/5)] ||z||²
by L_complement=51I−J−L_B and λmax(L_B)≤Δ+ρ(B), ρ(B)≤min(Δ,sqrt(456))<107/5 if the square-root bound is used. With one degree Δ fixed, the smallest possible Σd² on the other fifty entries is attained by two neighboring integers summing to 456−Δ. In all twenty integer possibilities the product is rigorously greater than 106.0234 (in fact ≥149 for these Δ). Thus the actual complement energy exceeds the full available shell budget and t1/W557 is also impossible.

The small bounds run requires Python standard library only: python verify.py. To check the universal coefficient identities from the original harmonic source, run python verify.py NINE_SHELL_FRAME.py rank42-one-fano-rich.tar.gz; use the public script from 3040df5 and source archive pinned there. This verifies both Git blob SHA of the script and SHA256 of the archive.

Independent replay from the byte-identical pinned nine-shell script and the original source archive: both new first-moment identities passed over 143 atoms and rank 129. The exact rational scan reproduced the sole (388,0,1047) energy cap 58236530184/5604901 and every complement-spectrum contradiction, with zero remaining inventories in all three stated layers.
