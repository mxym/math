# One nonblank cell selects 68 full evaluations and a true Graham-scale stop

**Prepared input result by mxym; not a standard BB(8) lower bound.** Use the [existing eight-state four-clearing table](../eight-state-four-clearing-halter), with its standard physical state **A**, integer head at 0, and a single initial 1 at **−17,440,694,990**. Every other cell is 0. This specific orbit terminates by the actual H0=`1RZ` after **more than Graham's number of primitive steps**, and its terminal tape contains more than Graham's number of ones. There are 68 large positive-list evaluations after the marker is spent. On the true all-zero tape the very same printed table follows its old four-clearing path. A lone supplied mark is not an eight-state blank initializer.

```text
0RD1RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0LE
```

The reduction below constructs the 68-round arithmetic phase natively, rather than prescribing a huge rank list as the input. Run `python3 verify.py` (standard library). The checker reads the physical table, replays the 211-step entrance and the short new leaves, checks small instances of the parameterized bridges, verifies the offset and independently obtains the 68-symbol phase word at two precisions. The unbounded computation uses the [pinned clearing kernel](https://github.com/mxym/math/tree/4af2498dc1ebac0478068208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean/BB8), the [complete five-way controller](https://github.com/mxym/math/tree/a037c2d5de90cf851f60f372ab2aa33424c4f110/research/euclidean-tensor-geometry/busy-beaver/bb8-five-way-physical-controller), and the [terminal score theorem](https://github.com/mxym/math/tree/d1a58c658a322f237b2f67c91ad2a24c86f21ca5/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean-score). The new one-mark theorem is an analytic proof with a replay checker, **not** a claim that it was formalized in Lean. The original seven-state positive evaluator is due to Teruhashisama / Gemini-neon (MIT).

## 1. The first contact is at a known MC, not during an earlier sweep

In the proof, logical A/C are interchanged relative to the printed table; no other state changes name. A raw array `[r,s,...]` denotes E scanning a leading zero with blank left exterior and runs of r,s,… ones, separated by exactly two zeros. In K notation the first two raw runs are 2b+1 and 2a; each numeric digit d is a raw run of length 2d. The ordinary sentinel is a final isolated 1.

The published physical blank entrance reaches K([1,1],1,0) in 211 ticks. Its head coordinate is −9 and its sentinel is at +7. The finite prefix never reads our mark. Then R1ITER and the first depth-0 clearing give K([0,1],0,18). R3 followed by R1ITER gives K([20,0],0,3). The 20 successive depth-0 updates are x↦3x+9. The final value on the ordinary orbit would be (15·3²⁰−9)/2=26,150,883,003. In the **last** of those updates, just after R2 and before its final MCS, let T=8,716,961,001 (one third of that result). The native raw right word after E is `1 00 1^(2T) 0^6 1`, with that same sentinel at +7. Thus the head is at h₀=7−2T−10.

The following elementary swept-area fact makes the remote-mark argument rigorous. Each MC from a blank-left E head at h moves its E boundary to h−2 and all its visited cells are ≥h−2: the initial E/F moves and last E1 sweep in the direct MC proof give this immediately. Each positive R23 also moves E to h−4 and reads no cell below h−4. In that macro, START shifts −2, the 2k+1 FW sweeps each shift +2, TURN shifts −3, k BW sweeps shift −4 each, and FINB shifts −1. FW does not cross behind its initial F head; the TURN and BW films touch nothing left of their returned F, and FINB nothing left of its returned E. These footprint bounds follow directly from the fixed windows and the monotone A/E/F sweeps in CoreRules. Their running minima are at least the final h−4. R1ITER, R2, R3 and all the depth-0 updates just cited are concatenations of these E-to-E segments with monotonically nonincreasing boundaries. Their leftmost visited point before the designated MCS is therefore at least h₀ (apart from the separately bounded 211-tick prefix).

Set z=1,693,246 and i=2z. Exactly i norm-preserving MC steps (macro applications, **not** primitive ticks) make p=1+3i and q=2T−i, with head h=h₀−2i. The designated mark is exactly h−1=−17,440,694,990 and has never been read. At this E0 the mark is the **only** nonblank cell on the left. Instead of another MC, seven ordinary moves E0,F1,F0,B1,G0,D0,E1 consume the mark and give E three cells farther left with right `1 00` prepended to the old right word. There are no other marks or exterior tickets. We have reached raw `[1,p,q,0,0,1]`.

## 2. Turning the remaining right part into a genuine dense rank

Put t=q/2=T−z. Apply D_gen_iter(t,p) to get leading second run v=(p+3)3^t−3; then MCS(v,1) makes the raw right tape **1^P 0^10 1**, P=1+3v even. All subsequent uses of a power denote an actual finite (usually unmaterializable) unary run.

Write u=P/2. The even-register exhaustion on this ten-zero gap reaches raw
`[2,2,2,3, 2 repeated n times, 1]`, **n=u−2**. For the details, preTurn(g=7) is START then FWS(7); its scanned-left is `0(01)^7` and its right is `1^(P−4) 00 1`. TURN4(P−6) now gives F scanned-left `0 1 (01)^6` and right `1^(P−1)` then blanks. Take FWZS(P−2,0), END2, then BWS(u−2). Immediately before BWS the scanned-left tape is `(01)^(P−3) 1(01)^6`, and P−3=2(u−2)+1. What remains is F scanned-left `01 1(01)^6` then blanks, right `10 (1100)^n 1`. The fixed 31-tick F leaf yields E with right `(1100)^3 111 00 (1100)^n 1`. Its read window is independent of n. Here and below the first symbol of a **scanned-left** F stream is the current symbol, not a second left neighbor.

The published prefix43 now gives **lane 0 c** with c=78,452,649,018 and right tail `1 00 1 00 (1100)^n 1` (the lane itself adds its usual four-zero gap). To see the exact remaining normalized input, use preTurn(1,2c): F has scanned-left `0 01` then blanks and right `1^(2c+3) 00 100100 (1100)^n 1`. For a singleton followed by two zeros, EAT_1 followed by one FW maps
```text
F: scanned-left 0 01 L,   right 1^m     00 100 R
 → scanned-left 0 01 1 L, right 1^(m+2) 00 R .
```
Do this twice. TURN at the next pair now gives F scanned-left `11` then blanks and right `10 1^W 0000 (1100)^(n−1) 1`, W=2c+10. Put m=n−1. A 29-tick F leaf, reading only the first four of the W ones, gives E with right **`1^8 0 1^(W−4) 0000 (1100)^m 1`**. The isolated zero after the first eight ones is essential; the two runs must not be counted as one.

Use pairsGap((W−4)/2,8) to obtain `1^Y 0^5 (1100)^m 1`, Y=2W. Then oddFold(0,Y−2) followed by MCS(Y+4,2) gives `1^Q 0^6 (1100)^(m−1) 1`, Q=3Y+14. Another raw23one(Q), R1ITER and lane_units((Q+2)/2,0,3) give lane 0 c₂ with tail `1 0000 (1100)^(m−2) 1`, where c₂ is (Q+2)/2 iterations of U₀ starting at 3. This iteration count is 3W+8, even, so c₂ is odd.

The published laneFour(0,c₂) and P2_zero now produce raw
```text
[9, 2c₂+4, 0, 2 repeated (m−3) times, 1] .
```
That is K([0] ++ [1]^(m−3), c₂+2, 4). Its actual rank is
```text
K = m−2 = P/2−5 = (3z+2)·3^(T−z+1)−9 .
```
After R1ITER the register is 3c₂+10, odd. The leading zero is skipped; the K−1 positive units each toggle parity. Thus the first completed register has **β=K mod 2**. This K is far larger than 100, so the uniform large-wall and high-precision conditions hold already at the first stage.

## 3. The exact 68 stages and H0

At a large wall with rank k and completed register B, N=B+1−k. The five-way native theorem gives a true terminal branch exactly when **r=k mod 5 is 3**; on all other branches use
```text
k′ = B+1−k+floor(k/5)−e[r],    e[0,1,2,4]=(3,2,1,3);
β′ = (β+1−k+[r∈{1,2}]) mod 2;  k′ mod 2 = β .
```
The arithmetic δ on the second line refers to the output register after the *next* full clearing. Substituting k=5q+r proves the last parity equality on all four continuing residues.

For precision d=90 the parity β determines B modulo 5^d. Here is why this is justified beyond the older modulo-125 proof. Let f(x)=U₁(x)=(15·3^(x+2)−9)/2. Equal-parity arguments give outputs equal modulo 4 and 5. If x≡y modulo 4·5^m, then 3^4=81 and repeated fifth powers give 3^x≡3^y modulo 5^(m+1); multiplication by 15/2 gives equal outputs modulo 5^(m+2), and also modulo 4. Hence after s≥1 f steps a parity-specific residue is fixed to precision 5^(2s−1). Every final high digit here is B=U_j(x), j=k−1≥100, x≥j+3 (for returning stages see the witness in fullDigits/clearRaw). The last call in U_j for j≥3 is a U_(j−1) applied at y≥x+4: W_(j−1)(3)≥j+2, and the preceding x+2−j iterates each add at least one. Descending to U₂ therefore gives at least x+1 final f calls; more than 46 are available. The checker derives the stable parity representatives rather than assuming them. Each division by 5 spends one digit, and k parity is tracked separately; d=90 suffices for every one of these 68 stages.

Starting at the K above, the actual residues through the first 3 are:
```text
12140220144242210004411224442210442002142004101420020114400144212403
```
Thus 67 actual returns are followed by the known native H0 stop in the 68th large clearing's controller. The consumed single mark is not present at any of these walls.

## 4. Graham comparison and limitation

Let H(k)=3 ↑^(k−1) 3. At each completed wall, the final positive digit with x≥j+3 gives B≥3 ↑^j 6≥3H(k) (use arrow_succ3 for j≥2), and B≥2k+100 by the high-digit margin. Therefore every returning k′ satisfies k′−1≥B−k−3>H(k). All these ranks increase; in particular the hypotheses persist. With g₁=3 ↑^4 3 and g_(i+1)=3 ↑^(g_i) 3, level monotonicity gives k_i−1>g_i after i≥1 returns. There are more than 64 returns. At the final wall the score theorem **threeScore** leaves at least N−2=B−k−1≥k+99 terminal ones, already >g₆₄+1. A native run starting with one 1 can gain at most one 1 per tick, so its time is >g₆₄ as well. We have proved a true one-mark computation. We have **not** filled that far left cell from the standard empty tape.
