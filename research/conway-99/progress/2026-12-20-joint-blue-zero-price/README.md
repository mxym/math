# Joint marked-root price for all V, not only the V-free branch

Research progress, 2026-12-20. Zhang, Yongxian.

Use U,V, δ=U−V, σ=δ+4V/3−y, B=9(2n−2772−8g), h_cov, E and Z0 as in the [marked live-diagonal ledger](../2026-12-20-live-diagonal-prices/README.md). At each support root put v=v_x, r=u_x−v_x, s=v/3+r/4−1 and Δ=E_x+3v+r−8. Let F_x be the sum of φ(d_e) over the incident physical sides, where d_e counts U only, φ(0)=φ(2)=0, φ(1)=−1 and φ(d)=d−2(d mod 2) for d≥3. We prove without symmetry, saturation or a bound on V that
    7h_cov+28δ+93V−47σ ≤ 7B.
This extends the [V-free joint price](../2026-12-20-v0-joint-zero-price/README.md); it is a necessary condition for existence, not an existence decision by itself.

**Incidence account.** On a zero cell, eight U corner-side flags pair to another U sharing the side at an axis-mate, and on a one-flip cell two do. On a blue double-flip cell, the single U is opposite the V and has no paired corner-side flags. The flag total is 4δ+4Z0 since 4δ=Σr and unmatched U are precisely the zero- and one-flip contributions. At an edge with d U faces, each endpoint pairs a matching on those faces; when d=2 the same two U's may not pair at both ends. Thus relative to d flags each edge supplies at most φ(d) excess, just as in the earlier V-free proof. Summing and using Σd=4U gives
    8Z0 ≤ 8V+ΣF_x.

**Uniform local price.** At every support root
    19F_x−28Δ ≤ 152s − 112v/3.
For 178v+84r≥1128 this follows by F_x≤2(v+r), Δ≥3v+r−8. For the complement, 0≤v≤6 and r even with 0≤r≤12. Check all seven-axis support diagrams; the graph of support pairs chooses which four-cells have two touching flips (blue), one flip or zero flips. A blue cell has one U corner, a single two, a zero four. A cell's corners count in E_x exactly when its pair meets every selected pair. Choose the reversed axis of each single. On an axis with b blues, z zeros, h single reversals and p single preservations, put w=2z+h. The two U counts are w+i+2j and w+b−i+2(p−j) for 0≤i≤b, 0≤j≤p; their respective V counts are b−i and i. If w+b=1 and p=0, both total U+V sides are unit, forbidden on an odd physical line. Otherwise maximize the φ sum over i,j independently on each axis, a safe upper bound. The script enumerates all unlabeled support subsets (under seven-axis coordinate permutations), then every assignment of blue/zero/single labels and each reversal. This does not assume an automorphism of the full graph. Its upper maxima for the left side are:
    v=0: r=4:0, 6:0, 8:152, 10:154, 12:232.
    v=1: r=4:−38, 6:48, 8:78, 10:126.
    v=2: r=2:−112, 4:−18, 6:12, 8:98.
    v=3: r=0:−112, 2:−84, 4:−16, 6:70.
    v=4: r=0:−112, 2:−120, 4:−34.
    v=5: r=0:−186, 2:−138.
    v=6: r=0:−204.
The remaining positive bins within the analytic threshold had no allowed diagram. In particular the ordinary pure blue triangle B3 achieves equality at v=3,r=0. The implementation compares 3 times the price in integers throughout.

**Global account.** Every V corner is opposite a U corner in its cell, so every root with v>0 is counted in the U support. The point sums are Σv=4V, Σs=σ and ΣΔ=E+4V/3−4δ+8σ. Combining the two inequalities gives
    152Z0−28ΣΔ ≤ (8/3)V+152σ.
In the existing ledger [9E+19 max(0,E−8Z0)]/56 may always be bounded below by (28E−152Z0)/56. The latter is now at least 2δ−5V/7−47σ/7. Add h_cov+12V+2U and use U=δ+V to obtain the displayed theorem. The inequality is valid also if the replaced bracket is nonpositive; no literal upper bound Z0≤σ or Z0≤σ+V/57 is being asserted.

Reproducible integer check: python3 joint_blue_zero.py. No input files, numerical solvers or external libraries.

## Consequence at n=1641

The V=0 case is already [excluded](../2026-12-20-v0-joint-zero-price/README.md). At V>0, U=δ+V and δ=1641+9g−2079≥0, while B≥2δ+14V. These inequalities give 49≤g≤60. Enumerate V and the same finite source-account parameters as in the [1641 bound](../2026-12-20-crossing-bound-1641/README.md), with the live ledger, the joint price above, and the known small-slack exclusions. In particular, σ=0, 1/3, 2/3, 1 require, respectively, V≥18, 19, 17, 15 if V>0 ([saturation](../2026-12-20-saturated-new-cap-edges.md), [near saturation](../2026-12-20-near-saturated-blue/README.md), [one unit](../2026-12-20-one-unit-no-concentration.md)). If there are multiple components, at least one has positive V and the corresponding local bounds give these same conservative global inequalities.

Run `python3 endpoint.py`. Before the joint inequality this leaves 202 (g,V) pairs and 425,042 source-account rows. With it, only 164 pairs and 263,937 rows remain. The remaining values of g are 50 through 58, with minimum V respectively 51, 34, 24, 21, 17, 14, 11, 8, 5. In particular any hypothetical graph at the endpoint has **V≥5**. The case V=5 has only g=58 and nine source-account rows. These are integer parameters, not graph realizations, so the unconditional bound on n still remains 1641.
