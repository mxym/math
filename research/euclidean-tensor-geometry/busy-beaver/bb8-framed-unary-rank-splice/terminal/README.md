# A finite last-ticket halt without losing the contiguous-band entry

This companion to [the original framed splice](../README.md) gives a single **warm** eight-state binary table with a genuine terminal transition. From either of the stated assigned final-ticket inputs it evaluates the same arbitrary-depth call and halts with exactly **2Uⱼ(b)+7 ones**. This is not a Busy Beaver lower bound: standard A on blank halts in **48 steps with 4 ones**, and no choice of initial state on blank runs longer. No recurrent nonfinal-ticket bridge is asserted.

```text
1RC1RA_1RA0RG_0RD1RG_0LE0LD_0LF1LE_1RB1LF_0LD0RH_1RZ1RA
```

Only G1 is redirected to fresh H. On arrival in H scanning 1, H1=`1RA` emulates the ensuing old A1 exactly, with the same write, displacement and state after two steps. On arrival scanning 0, H0=`1RZ` writes one and halts. C1=`1RG` is kept: removing this entrance to G would destroy the physical split that forms the contiguous-band input.

## Input and statement

For every b≥j≥0, start on `0∞ 1^(2b+1) 0 [A>] 1^(2j) 0101100 1 0∞`. Alternatively, for b≥j≥1 use `0∞ 1^(2b) [C>] 1^(2j+2) 0101100 1 0∞`. The final isolated 1 is the ordinary exhaustion sentinel. The A splice uses no G1. In the C splice the first G1 sees 1 immediately to its right when j≥1; both machines synchronize on A after this next native step. At j=0 the C variant instead halts in three ticks. Thus the two specified inputs arrive at the same list as in the [base proof](../README.md).

## Why the entire arbitrary-tail evaluator survives the guard

We use the seven-state clearing induction [CoreRules at a32b046](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean), due to Teruhashisama / Gemini-neon. Here is the additional audit for the changed G1, not a blanket assertion that all its old outer-machine paths survive.

* `MC, START` and the A/E/F constant-symbol sweeps do not execute G1. The underlying A001 and A000 finite windows, the BW window and the blank FINB window can be replayed unchanged by the checker.
* Inside `FW(n)` and `TURN(n)` the only G1 is in their initial `win_F011_left`. The symbol following it is the first of n ones, if n≥1; the retimed G1,H1 then exactly equal the old G1,A1. In `FWS(d,n)`, every instantiated FW argument is at least n.
* `R23_gen(k,b)` is invoked with k≤b. Its FWS parameter is 2b+2−2k≥2 and its TURN parameter is 2b+1−2k≥1. Consequently all G1 within this positive-digit operation pass. Its final BWS and FINB have no such guard event. `R1ITER` uses MC, and the full arbitrary-tail `CDP` induction is built from those positive operations, not the blank exhaustion's FIN or zero-length FW. The armed machine therefore clears the entire high digit, giving B=Uⱼ(b) at the canonical all-zero list of length k=j+1. We have k≤B from Uⱼ(b)≥b+1.

## The first failed guard of the exhaustion, and the final population

Follow `R4x(k,B)` **only through the penultimate blank sweep**. Its initial START, FWS(2k+1,2B+2−2k) and TURN4(2B+1−2k) are safe as above (TURN4's initial G1 likewise has at least one following 1). At this point F is on a zero, with scanned-left stream `0 1 (01)^(2k)` then blanks, and right `1^w` then blanks, where w=2B+6−2k≥6. The blank-sweep induction `FWZS(w−1,0)` performs w−2 safe sweeps with positive FW arguments. Immediately before its **last** FW, the scanned-left stream is `0 (01)^(w−2) 1 (01)^(2k)` then blanks, and the right is exactly `11` then blanks.

The four native moves on the head-and-right window `0110` are F0, B1, G1, H0; the word becomes `1001` and the machine enters Z. This microfilm has net change zero in the number of ones. Just before it, the left side contains (w−2)+1+2k ones, the right contains 2. The final population is w+1+2k = **2B+7**. This proof uses the actual terminal transition; it does not invoke the usual R4x endpoint after divergence.

Run `python3 verify.py`. It audits the fixed leaves, checks all possible all-zero blank start states, and replays a few complete finite A and C calls. The unbounded call and terminal count above follow from the restricted primitive audit and induction, not from the examples. Research contribution: mxym. No second ticket is known to return to the contiguous-band entry in this same guarded table; the next structurally meaningful step is such a native return without triggering H0 prematurely.
