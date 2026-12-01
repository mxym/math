# Blank-tape sentinel-free diagonal feedback with a completely unused eighth state

**mxym, December 2026. This is a nonhalting construction, not a halting Busy Beaver lower bound.** One fixed standard binary table, started in A on the all-zero tape, builds a single unary register, uses it as the *number* of positive list entries in its next computation, and returns a single larger unary register with **no appended sentinel**. Nothing is initially written on either side. No ninth state, external rank counter, seeded input or simulator reset is used. After 65 such iterations the actual tape contains more than Graham's number of ones. None of the seven active rows has an edge to H, so the explicit H0 halt is never reached on this table. A future finite-stop controller still has to be designed.

```text
1LB0RD_1LC1RB_0RG1RC_1LC0RB_0LF1LE_1RA1LF_0LE0LG_1RZ1RH
```

Run `python3 verify.py` here. It reads [the printed table](machine.txt), tests the framed native microcode without reading beyond its window, the real 19-tick start, the full first diagonal, the following 18-digit entrance, 156 finite resets with different right frames, and 84 full positive-digit examples. These are consistency checks; the induction below is the argument for arbitrary register size. This new table is not part of the previously published Lean proof.

### 1. How the changed table still clears a positive list

For correspondence with the [MIT P6 evaluator of Teruhashisama and Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9), interchange printed A and B to obtain the following **logical** rows in ABCDEFGH order:
```text
1LC1RA_1LA0RD_0RG1RC_1LC0RA_0LF1LE_1RB1LF_0LE0LG_1RZ1RH
```
A rightward scan on ones and leftward E and F scans on ones all preserve the bit. The following other leaves are derived directly from this table, not borrowed unchanged from the reference. Each word reads left to right. Head indices are zero-based within the displayed window; an ending index of −1 or of the window length means that the machine has just moved out, without reading the exterior.

| Input (word, index, state) | Output (word, index, state) | ticks |
|---|---|---:|
| 10,1,E | 10,−1,F | 2 |
| 001,1,E | 111,3,A | 6 |
| 1001,1,A | 1100,−1,E | 8 |
| 1000,1,A | 1100,−1,F | 8 |
| 0111,0,F | 1001,4,A | 4 |
| 101010,3,F | 101100,−1,F | 10 |
| 00010,2,F | 00100,1,E | 7 |
| 0011000,1,F | 0100000,0,F | 9 |

Read the [positive-clearing derivation](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean) with the following restricted substitutions:

* In MC(p) and START(p), p≥1. The second leaf simultaneously handles the blank-left E entry and the first known 1 of the ensuing A scan. At the far end of that run the third or fourth leaf includes the **last** 1 of the run on its left, and already makes the first two unit steps of the returning E or F sweep. When p=1 the left symbol in this second window was preserved by its earlier scan, so even the overlap is valid. All other ones are crossed by the three self loops. Thus the usual endpoints hold for every p≥1; START costs 2p+14.
* For FW(n) and the first part of TURN(n) use n≥1. The fifth leaf uses the first of the n ones beyond the initial pair; the third/fourth then handles the end as above. FW costs 2n+10 and shifts its F head two cells right. In TURN the additional E-to-A entry on a zero with left neighbor zero has at least n+1 following ones; the second leaf applies. Its final E move on zero just right of a 1 is the first leaf. The sixth and seventh leaves give the old BW and blank-boundary FINB endpoints without changing either exterior.
* To apply the reference R23_gen(k,b) at a positive digit, 0≤k≤b. Its START first run is 2b+1; all its FW arguments are ≥2b+2−2k≥2, and TURN has n=2b+1−2k≥1. The subsequent BW steps and FINB have no scan restriction. Thus R23_gen has its exact same E-to-E rewrite for arbitrary tail. The R1ITER calls to MC start from a positive register run and only lengthen it. Consequently the CDP positive-digit induction built from these two operations applies with an arbitrary right tail, in particular an **all-zero** tail. We do not claim the reference unrestricted FW(0) or sentinel exhaustion R4x. Precisely that missing FW(0) changes what happens next.

Here `KWith(T,ds,a,b)` means E scanning the leading zero with blank left exterior and right-after-head word `1^(2b+1) 00 1^(2a) 00 enc(ds) T`, with `enc(d::ds)=1^(2d) 00 enc(ds)`. A bare scalar b has E scanning the zero immediately before a run of 2b+1 ones, everything else blank.

### 2. The sentinel-free reset

For every b≥0 start from that bare scalar. More generally allow a protected stream T beyond D≥2b+6 zeros after its run. With the original E head at coordinate 0, the tape after **4b²+44b+68** native steps has E at −4, right-after-head word
```text
1 00 (1100)^(b+1) 0^(D−2b−2) T .
```
The whole stream T stays at its original coordinate 2b+D+2; none of it is read. In particular blank T gives KWith(blank,[1]^b,1,0). There is no isolated 1 after the final pair.

To see the formula, START at p=2b+1 produces F scanning zero at −2 with w=2b+4 ones on its right. Apply precisely w−2 positive FW steps, with n=w−2,w−3,…,1; equivalently the reference FWS(w−2,1). Their cost is (w−2)(w+9). The F scanned-left side now starts with `0 (01)^(w−2)` then blanks, and its right begins with `11` and at least three zeros. (In a scanned-left notation the initial zero is the current bit.) The final table row of the preceding list, the **9-tick special leaf**, moves F one cell left. F then has scanned-left `(01)^(w−2)` followed by blanks and right `10` followed by zeros continuing up to T. The initial right `11` has disappeared: this is the difference from the singleton-producing reset. Since w−2=2(b+1), use b+1 copies of the 10-tick BW, then the 7-tick FINB. Each BW moves F four cells left and places one real 1100 token on the right; FINB moves one cell left and sets the initial 1 and two zeros. Adding the five costs gives the displayed polynomial; displacements −2,+2(w−2),−1,−4(b+1),−1 give −4. The last 1100 begins at 4b and ends at 4b+3, consistent with the stated location of T. The spare zeros in the D assumption cover the three read by the special leaf.

### 3. Empty tape, native loop and growth

Printed A/blank is logical B/blank. It reaches bare b₀=1 in **19 primitive steps**. Given bare bᵢ, the preceding reset constructs exactly bᵢ positive entries; R1ITER sets the evaluation register to 3. Read one positive digit at each increasing level 0,1,…,bᵢ−1 by CDP. If x₀=3 and x_(j+1)=Uⱼ(xⱼ), the new register is b_(i+1)=x_(bᵢ). After clearing, the zero digits/zero a and the zero tail contain no 1, so the resulting configuration is *again precisely* a bare scalar. This is a physical concatenation, not an identification of an ordinary singleton with a blank. The first update is b₁=U₀(3)=18. The rightmost one of the resulting bare scalar lies exactly two cells left of the previous rightmost one: the protected tail starts at 4b+4, and the cleared list leaves 2b+4 zeros between the run and that tail.

Every Uⱼ used increases its input by at least one, so xⱼ≥3+j. For b≥2 the [reference U_lower bound](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) at j=b−1 gives b′≥3↑^j(xⱼ+3−j)≥3↑^(b−1)6. There is no issue of computing those integers explicitly. With g₁=3↑⁴3 and g_(n+1)=3↑^(gₙ)3, b₁=18 implies b₂−1>g₁. Inductively b_(i+1)−1>gᵢ for 1≤i≤64 by strict right-argument and nondecreasing rank monotonicity. Thus at b₆₅ this particular standard blank trajectory has more than g₆₄ ones and has already taken more than g₆₄ primitive steps. Since none of A,…,G targets H or Z it keeps running; **no S(M) or Σ(M) of a halting machine is claimed**. The sought finite counter and true exit are not part of this result.
