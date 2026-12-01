# In-place rank production with a protected suffix and a real modulo-four exit

**mxym, December 2026. Standard eight-state binary halter; not a Graham-number breakthrough or a record claim.** A two-state printer writes `01` over pairs of existing ones. The same machine then rewrites that alternating strip as actual `1100` data entries in place, without reading or moving an arbitrary right suffix. At the other even input length modulo four, it really enters Z. This interface addresses a specific problem with trying to carry tickets through an unbounded rank conversion. The proved ordinary blank route unfortunately reaches the stopping residue early, not after 64 diagonal rounds.

[Machine](machine.txt), [zero-dependency checker](verify.py): run `python3 verify.py`. Eight framed films, the real blank entrance, 630 tagged printer/stop instances, and 50 wall instances are checked. The parameterized proof and the actual blank route are below; no full gigantic simulation or Lean proof of this new table is claimed.

```text
0LF1LA_1RE0RG_0RD0RH_0LA0LD_1RC1RE_1RB1LF_0LD0RE_1RZ1RC
```

Swap printed A and E for the **logical** labels below. Then ABCDEFGH reads `1RC1RA_1RA0RG_0RD0RH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ1RC`. The 13 A–G actions other than C1 are exactly those of the MIT [P6_G64 evaluator, Teruhashisama / Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9). Its ordinary positive-list arithmetic and exhaustion up to the first outer C1 are reused, not newly discovered. The C1, H1, H0 controller and its native protected conversion and cold-route analysis are the new parts.

## 1. An in-place unary-to-list conversion or true halt

Write `P=1100`. At a port of depth j the C head scans the first bit of the given right side; its left, **nearest first**, is `1001(1010)^j` then blanks. Write `raw(W)` for E scanning the zero immediately before W, with blank left exterior. For all j,r≥1 and any (even infinite) stream T:

* Right side `1^(4r+2) 00 T` reaches `raw(100 P^(j−1) 1^7 00100 P^(r−1) 0 T)` in **12r+8j+27** ticks. E ends at coordinate −4j−5 relative to the original C. The start of T has the same coordinate throughout, and is never read.
* Right side `1^(4r+4) 00 T` reaches **H0=1RZ** in **12r+30** ticks, also without reading T.

Indeed, C1=0RH, H1=1RC write `01` per two input ones. The next C0,D0,E0,F1 turn back four ticks later: F now scans the second-last printed cell. Its right begins `100T`. Each standard eight-tick BW consumes four alternating cells from the left (including the scanned bit), shifts F four left, and inserts one P immediately after the right `10` prefix. Use r copies. F is now at coordinate 0 for length 4r+2, or 2 for length 4r+4. In the first case a 24-tick framed leaf reaches F at −8 with exactly j−1 further BW blocks at the left; those BW steps, followed by the five-tick final leaf, give precisely the displayed raw stream. In the second case the 22-tick leaf halts. Here are the short films, in ordinary **left-to-right** word order; indices are zero-based. No bit exterior to the given word is read, including when the endpoint moves outside the window.

|start state, index, word|end state, index, word|ticks|
|---|---|---:|
|F,3,`101010`|F,−1,`101100`|8|
|F,7,`10110010101`|F,−1,`10111111100`|24|
|F,0,`010`|E,−1,`100`|5|
|F,8,`01100101010`|Z,6,`10010101100`|22|

For the 24-tick film, the local physical word is at coordinates −7…3: the last three cells it needs on the right come from `10P`, which exists since r≥1. For the 22-tick film, at coordinates −6…4, j≥1 supplies the left flank. After the continuer's j−1 additional BWs, the last 5 ticks act on `010` at the blank boundary. The right unaltered tail begins at coordinate 4r+4 on the continuation; counting the printed raw prefix from E+1 gives that same coordinate. 

## 2. A short first-wall identity

The same port of depth j, with right `110011S`, returns for arbitrary S to:

* j=0: `raw(1^9 00 S)` after 64 ticks;
* j≥1: `raw(P^(j−1) 1^11 00 S)` after 8j+62 ticks.

For depths 0 and 1 this is exactly the 64- and 70-tick film in the checker. For j≥2 the 72-tick film beginning at C index 9 on `101011001110011` ends with F immediately left of `101111111111100`, absolute coordinate −10. Its left has j−2 BW blocks followed by the boundary: apply those blocks, then the six-tick leaf F index 1 on `1010` to E just left of `1100`. This gives the stated word, using 72+8(j−2)+6 steps. None of the four checked films inspects S.

## 3. What the actual blank machine does

Use the original [core rules](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean) up to, **not beyond**, each custom C port. For the auxiliary [lane rules](https://github.com/mxym/math/blob/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean/BB8/Lanes.lean) and [five-pair seed](https://github.com/mxym/math/blob/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean/BB8/Seeds.lean), interchange their A,C labels to get our logical labels. A `lane(j,b,T)` is raw `1^(2b+1) 0^(2j+4) T`. Each positive unit advances b to U_j(b) and flips its parity; finishing that digit's following `00` advances the depth. Positive cores and the up-to-port `laneTwo, laneFour` use only the 13 retained actions. In particular, the odd/even exit below is established with this table's new films, not borrowed.

1. At tick 209 printed A on the all-zero tape is `raw(100 P^3 1)`, i.e. K([1,1],1,0). Clearing the two entries gives B=26,150,883,003 (U₀(3)=18; U₁(18) iterates x↦3x+9 twenty times from 3). Ordinary R4x gives the depth-2 port with right `P P^N 1`, N=B−1. Section 2 gives `raw(P 1^11 0000 P^(N−1) 1)`. MCS combines leading runs 2 and 11 into 35, giving the true ordinary list K([0] ++ [1]^(N−1),0,17), of rank **k=N=26,150,883,002**.
2. Clear this list, obtaining register B′. In particular the ordinary [U_lower theorem](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) at depth k−1 has preceding register at least 17+k−2, so B′≥3 ↑^(k−1) 19. The tape actually contains 2B′+1 consecutive ones. Since it started blank, its **actual primitive running time exceeds 3 ↑^(26,150,883,001) 19**. This is an intermediate tape population, not a claim of that number as an exact final score.
3. Let N′=B′+1−k (in particular N′≥3). R4x and §2 now give `raw(P^(k−1) 1^11 0000 P^(N′−1) 1)`. Five leading Ps normalize to lane(1,e,remaining) with the even seed e=3(78,452,649,018+2)+4, as in `seed43`. Specifically `prefix43` uses only retained rules; its `laneFour` ends at the depth-zero port on `1100 1^(2v+2) 0000 S`. Section 2 at zero changes that to `raw(1^9 00 1^(2v) 0000 S)`, so MCS gives exactly the required `lane(1,3v+4,S)`. Thus the only outer leaf used by `seed43` is valid here independently. Consume the remaining k−6 P entries and the first five pairs of the 11 consecutive ones. This is lane(j,c,tail) at j=k−5, tail `1 0000 P^(N′−1) 1`, and c−j is even (e is even; k−6+5 unit evaluations flip its parity). c≥j and all depth requirements hold by U_j(x)≥x+1.
4. `laneFour` sends this to the depth-j port with right `1100 1^w 00 R`, w=2c+6−2j≥6 and R=`00 P^(N′−2) 1`. Section 2 therefore returns `raw(P^(j−1) 1^11 00 1^(w−2) 00 R)`. Repeat the five-P normalization, j−6 ordinary units and five units from the odd run. The result is a lane of depth i=j−5≥1, register d with d−i even, and right tail `1 00 1^(w−2) 00 R`. Since w−2≥4, `laneTwo` applies: it reaches the port with right `1^n 00 T` for n=2d+8−2i and the untouched remainder T. Here n is divisible by four and at least eight. **Section 1's second branch really halts.**

Consequently this standard table does not wait for 64 complete diagonal returns on its known blank trajectory. The general tagged continuation in §1 is nonetheless a real branch on its stated data. Making an appropriate continuation repeat on standard blank, followed by a sufficiently late genuine stop, remains open here. No leaderboard submission, DOI or release is part of this note.
