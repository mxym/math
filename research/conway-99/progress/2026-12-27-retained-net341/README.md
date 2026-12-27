# A 10,220-cover demand after deleting all common-key Fano contacts incident with tight 125s

Zhang, Yongxian

Write B(Y) for the signed square keys of a genuine 125 field Y that have two negative common neighbors of their positive diagonal and at least one isolated negative gate. Delete every (Y,Q) having *any* tight common-key Fano neighbor at Q, using the full-371 refund theorem. Write b'(Y) for the number of remaining keys and rho'(Y) for its negative entries at their four physical triangle caps. This is an incidence count: rho' counts actual retained keys only; shared or deleted keys are not charged repeatedly because they admit more than one Fano partner. The stage-one theorem gives b'≥2. This note does not assume a cap count is preserved by deleting a key.

For (a,h), the positive matching size and negative 3-path component count, put theta=4 when h=0 or (a,h)=(0,1); its other values at (1,1),(2,1),(1,2),(2,2) are 5,5,8,6 respectively. Define a precise post-deletion deficiency

    j(Y)=max(0,theta(a,h)−(2 b'(Y)−rho'(Y))).

**Different physical one-positive-edge genuine 341s cover the entire deficit.** Each such Y with j(Y)>0 owns at least j(Y) different actual negative K2 components uv that have a positive common neighbor and whose two positive sites blind to the edge are nonadjacent. Choose any j(Y) of them; write J*=sum_Y j(Y) for the number of different resulting fields. The population J* is a subinventory, not an assertion that every genuine 341 is usable, and not an extra source of payments to add to the older marks. The assertion is all-rank.

Indeed an isolated negative edge has three positive neighbors at either end. A positive common cap is unique, so the union consists of five of Y's seven positives. Z=Y+d_u+d_v has charge three, squared norm 41, and is genuinely signed-unit: u,v become +1, the cap becomes -1, and every ordinary negative outside uv misses both ends. The other two positives are precisely the two blind survivors. They miss both u,v; if they also miss each other, uv is the only positive edge of Z. Inverting this edge gives Y=Z−d_u−d_v. Thus the selected images never coincide, either within the same source or across different sources. The older [physical 341 inverse](https://github.com/mxym/math/commit/6655c7bbadeb223f143032760a7f9695e30b8713) is only being restricted, not counted a second time.

If the field has no deleted key, the [net-source theorem](https://github.com/mxym/math/commit/34690b6a1da0416b0245a3548df86cc8574b5406) proves the bound directly except for the three possible types T1, T2, T3. Their independent positive shore and one/two/three different positively capped isolated edges in that theorem suffice for the stated j(Y). The same reasoning covers real b=2, since two tight fields cannot share a key at distance 14. Notes about T3 count actual source fields, not the number of local support templates.

For every contact-bearing field reuse the complete 18,672 labelled receiver types from the full refund proof. Recover the entire 25-site board (not just b) from its packed canonical key. At each of its b keys compute p_k, the number of negative cap entries. It equals the count of negative-neighbor incidences of its gates to sites adjacent to the positive diagonal. For a path it may be two, not a binary paying flag. As a check, the number of nonzero p_k equals the original binary-paying count; physical p_k itself is used for the new price. The board also determines the exact number c(Y) of qualifying isolated negative edges described above.

Among all compatible choices of incoming labels, minimize the sum of 2−p_k over *undeleted* keys. Different possible source diagrams for a fixed label provide alternative whole-key lists, never a union unless simultaneous. Use the already proved facts that at least two keys are retained and that a single incoming Fano cannot take both keys from a three-key receiver. The minimum is a safe lower bound on 2b'−rho'. At all 18,672 types except one, this minimum plus c(Y) reaches theta. Among positive-edge or path types, only seven (a,h)=(1,0) templates, each with four distinct eligible one-positive-edge 341 images, and two (1,1) templates, each with two such images, can even fall short of theta without their 341 payment. Type counts are not source populations.

The one coarse exception has (a,h)=(0,0), b=6, two negative cap entries in all and one available capped edge. Only tight 25-board types 355 and 366 can contact this receiving type (the primary sweep verifies ownership). Retaining complete 32-point source patterns and applying the published exact two-Fano gluing test leaves thirty directed patterns; no compatible selection can erase four keys. Consequently b'≥3 there, so 2b'−rho'≥6−2=4 directly.

**Only on the two rank-38 fourth supports with 125 and without 230:** let tau'_Q be the minimum vertex-cover size of the distance-at-most-38 graph on the *retained* occupants at key Q. No Fano edge with a tight endpoint remains. The [eight-station bound](https://github.com/mxym/math/commit/f46c5d4d994c89fb427fb75778073b048e65a0a6) applied to this subfamily gives 2(n'_Q−tau'_Q)≤12+rho'_Q−e_Q, in which e_Q counts opposite-cap adjacencies of the physical key as before. Summing over all 4,158 keys, including empty ones, gives

    2 Σ_Q tau'_Q + J* ≥ 4A − 49,896 + M11 + M21 + 4M12 + 2M22 + 6 prism
                        ≥ 10,220 + M11 + M21 + 4M12 + 2M22 + 6 prism.

Mij counts genuine 125s with (a,h)=(i,j), A is the total genuine 125 population, and the number of unordered three-cross-edge prism pairs is counted as in the eight-station theorem. This is not the previous 10,220 formula with its tau merely replaced by tau': its correcting inventory also changes. No upper bound contradicting the required population is claimed. In particular J* may overlap earlier 341 inventories.

**Replay.** Place this folder next to the verified full-371 refund folder. Pass its path first and the repository's research/conway-99/progress path second:

    node verify-net.cjs ../2026-12-27-all-tight125-fano-refund .. 4

No additional LP or data file. The driver reuses the pinned 371 enumeration and can validate the coarse refund in the same sweep; only two earlier tight boards are re-enumerated for the fine exception. The full-371 theorem, including its own second-stage certificates, is a prerequisite, not reproved here.
