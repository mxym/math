# Entire phase t=4 is impossible in rank42 no-Fano M51/Y24

Zhang, Yongxian.

Use the same fixed chart as the [42-layer theorem](https://github.com/mxym/math/commit/76a23819ed71230968324f5a13877a27cc287805). Here t is its phase inventory variable, W the ordinary native charge-one raw-123 count. This theorem eliminates t=4, not all of M51/Y24, rank 42 or Conway 99. The previous theorem and upper endpoint cuts leave only even W=584,586,…,608 in this phase. Two fixed integer prices suffice to remove that entire remaining range.

## Exact physical accounts

There are F=W−99 genuine native fields f of charge 1 with six positive and 17 negative sites. E counts fields with a unique positive edge. They occur in E/2 switching pairs f,f′=D_p+D_q−f. Write a_y for the number of the 51 Hoffman cocliques containing y, P_y for the number of genuine 123 positive at y, and δ_f=h_f−l_f for its high minus low host count. Every marked field has h_f≤4 and every unmarked field h_f≤6: these are the individual high-degree caps of rank/global-angle-cap.md in the reproduction archive [858e3c5b](https://github.com/mxym/math/commit/858e3c5b), reiterated in the final paragraph of [clean-high.md](2026-12-22-min020-angle12-unbalanced-and-dark-repeat-clean-high.md). Every δ lies in [−51,51].

Set M=S·V, M0=7(34F−9R)/3, C=238F/3, D=||S||²=14T−9044, R=2(W−360−3t)−E. The earlier 339 gate gives M≥M0; Σ_f δ_f=(M−C)/7. For an unmarked field of contrast j, define its gate use as max(0,−j)≤l_f. For a marked pair let p≤q now denote its *two endpoint occupancies* (not the station names), b=p+q≤51 since an independent host cannot contain both adjacent stations, and d,e the two contrasts. Then d+e=−b, d,e≤4. The marked pair has gate use b. Total gate use is at most 3R, because summing low−high over marked pairs yields Σb and L−H_marked≤3R. No identification of low and high flags on different hosts is required for this count.

Put B=Y028/98, where Y028 is the entire native 028 second moment along S, and Q=B+Σ_f δ_f² (not a graph rank matrix). For each of the *nonendpoint* positive incidences of occupancy a and field contrast j, the two opposite single-double 028 reflections contribute (a+j)² to B. They are all distinct. Each of the four endpoint incidences contributes half of (a+j)² instead, because opposite double-double reflections occur in the list. This is the exact multiplicity from the fourteen-layer and 42-layer proofs; unrelated native 028s can be discarded. Accordingly, after charging all nonendpoints, the remaining contribution to Q is at least:
* j² per unmarked field (six nonendpoints);
* (d−e)²+p²+q² per marked pair (four nonendpoints in each field).
For the second formula expand one half of the four endpoint squares plus d²+e², using d+e=−(p+q). The marked pair has two incidences of occupancy p and two of q. Globally the number of positive incidences at occupancy a is precisely P(a)=Σ_{y:a_y=a}P_y.

## Portable prices for the transport

The two static tables contain: 52 buckets of nonnegative 143-point prices, prices on the established thirteen global point moments and the size/first/second occupancy moments, nonnegative z on M≥M0, 52 arbitrary occupancy prices θ_a, and one signed price ξ on M/7−Σ_unmarked j+Σ_marked b=34F/3. All are integers scaled by 10^(−13).

Here is the verifier's physical pricing in full. Define h_j=min_{0≤a≤51}[(a+j)²−θ_a] for every j=−51,…,6. Any nonendpoint of contrast j pays at least θ_a+h_j at occupancy a. With the θ prices assessed against ALL positives, the per-field correction must account for endpoints which were not charged among the nonendpoint costs. Subtract also the ξ equality price:
* an unmarked field of gate use s=max(0,−j) has residual ≥j²+6h_j+ξj;
* a marked pair of gate use b has residual ≥(d−e)²+p²+q²−2(θ_p+θ_q)+4(h_d+h_e)−ξb.
Take the exact minimum respectively over all j with fixed s and over all p+q=b and d+e=−b with d,e in [−51,4]. These give two cost curves on 0,…,51. The genuine fields buy F−E unmarked choices and E/2 pair choices, with total gate use at most 3R. To lower-bound the total residual, allow fractional choices: take each cost curve's lower convex hull, then take negative slopes in increasing order, each available for its segment width times the corresponding number of fields/pairs, stopping when 3R is exhausted or no negative slope remains. This computes the exact continuous lower bound. Equivalently it is the min-plus convolution of two lower convex hulls with a common linear budget. Omitting unattainable joint geometries relaxes in the safe direction.

On the station side, the objective is (24−z−ξ/7)M+Σ_a θ_a P(a). Subtract local nonnegative prices and exact global point equalities, using the previously verified 143×17 table, 13 aggregate identities, outer bound 10^9 on each auxiliary raw-slot sum and the exact 480-extreme-point lower hull with Σm=99, Σam=1122 and Σa²m=12716+D. Add back the priced right sides including ξ(34F/3) and zM0. These steps and the just-described physical residual produce an exact lower bound Z_i on Q+24(M−M0), for each frozen price i. The verifier evaluates the entire objective as rational numbers; there are no solver calls, tolerance decisions, or reliance on the optimizer's active set.

## Reusing the full charged-shell variance

The optimized nine-shell Cauchy proof with its coefficient q first uses the *means* of the charged-shell S projections. Its true native 123 within-shell variance is still available. Dropping the within-shell variances of all other charged shells, while retaining that of weight-two 123, gives
 14(W+t)D ≥ Y028 + M²/q + 98 [Σ_f δ_f² − (Σ_f δ_f)²/F].
Indeed after removal of 99 station columns the remaining 123 projections are 238/3+7δ_f, so the displayed term is exactly twice their sum of squared deviations from their mean. Define Φ(v)=v²/q−2(v−C)²/F. Then 14(W+t)D≥98Q+Φ(M). The verifier checks Φ is convex and Φ′(M0)>0. With α=min(1,Φ′(M0)/(98·24)), Q≥0 and M≥M0 imply
 14(W+t)D ≥ 98α Z_i + Φ(M0).

For fixed t,W,E, each Z_i is convex in the integer T: only the fixed occupancy cost hull and linear terms vary with D=14T−9044; all physical gate prices are fixed. T≤T1=656+3t+E. If the margin of the last necessary inequality is strictly negative at T1 and its lower-minus-upper difference at T1 minus that at T1−1 is nonpositive, convexity shows the lower-minus-upper margin is positive for ALL earlier feasible integer T as well. The domain restriction of the 480-point hull is automatically necessary for an actual set of 99 occupancies. Each of all 1,223 allowed (W,E,R) groups for this phase satisfies BOTH tests using one of the two prices. W-by-W counts are 173,160,147,134,120,107,94,81,68,55,41,28,15. This proves there is no complete M51/Y24 graph of phase t=4.

**Reproduce:** save the .py and .prices under the same basename as sibling files, then run `python VERIFY.py` (standard library only). Optional `python VERIFY.py NINE_SHELL_FRAME.py rank42-one-fano-rich.tar.gz` reauthenticates the public harmonic inputs and verifies every local chart coordinate. The matrix itself is the same as in [the 14-layer proof](https://github.com/mxym/math/commit/7de29706851bbb9ab89b8c9e711b46fdcc868108).

Independent standard-library replay from fresh files completed all 13 W rows and all 1,223 (W,E,R) groups, reproducing `VERIFIED M51/Y24 entire phase t=4`. The complete encoded point-table DATA was checked identical to the previously independently authenticated 143×17 source. No graph-wide exclusion is asserted.