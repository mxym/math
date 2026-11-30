# A fused unary return with a reachable late halt

This eight-state, two-symbol machine **halts from the standard all-zero tape at step 83, with 12 ones**. This is a typed-return construction, **not a Busy Beaver record**. It implements the singleton-entry family below, not a full strong hierarchy on arbitrary prepared banks.

Rows A–H, read 0 then 1. Start B (rename B to A and A to B for standard-A notation). A transition writes its bit, moves one cell, then enters its target state; Z truly halts.

    1RC1RH_1RA1RD_0LD0RC_1LE0RG_0LF1RB_1LF1LA_0RH1RZ_0RF0RG

## The fused and last returns

D1 erases 1 and moves to G one cell right. G1 on another 1 is a genuine halt. G0 on 0 advances to H, completing an erased 10 pair. On an **interior 101**, H1 performs exactly the D1 step for the next return: it fuses the dispatch, with no extra tick. After a **last 100**, H0 instead leaves zero and enters F one right. This is the distinct continuation; it can route a newly written mark to the actual G1/Z halt.

## Prepared singleton family

Start D at h on 0, with the sole left mark at h−P−1, P≥1. The three cells h+1,h+2,h+3 must be zero; the later suffix is arbitrary and preserved.

A singleton raw step at width p≥1 writes 1 at its head, leaves the first left gap untouched, and F fills p−1 gaps before reaching the old mark. F1 moves A left of the mark. A0 writes the new singleton, C1 clears the old mark and scratch, and C0 moves left to D. This replaces the leading zero by the literal word 001, moves the head two cells left, reduces width by one, and preserves the later suffix, in 2p+4 ticks. No A1/G1 branch is used in such a singleton raw step.

After P such descents the word is 00(10)^(P−1)1s, where s is the original right suffix. The two width-zero positives use D0 E1 B1 each, filling a bank of three. The P real 10 pairs, using s₀=0 in the last pair, fuse through H1 until H at h+2 reads zero. Time there is P²+7P+6, the physical gap is 2P, and the bank ends at x=h+1−2P.

H0 enters F at h+3. F0 writes all 2P+2 zeros down to x+1; F1 on x moves A left onto a real 1. A1 preserves it and returns H to x; H1 erases x and enters G at the newly written mark x+1. G1 then halts. The added clock is 2P+7. Total time is **P²+9P+13** and the working tape has **2P+4** ones, exactly {x−2,x−1} and [x+1,h+3]. The halted head is x+2. Any original tail marks beyond h+3 remain unchanged and are counted separately.

## Standard all-zero trajectory

The first six instructions B0 A0 C0 D1 G0 H0 leave F at 4 with the sole mark 0. F fills 4 through 1, F1 and A0 plant −1, C1 erases 0 through 4, and C0 gives D at 4. At tick 18 the actual prepared P=4 is therefore present, with no marks written in advance. Tick 68 is H at 6, width 8, three ones. Tick 83 is the genuine G1 halt: support {−5,−4} and [−2,7], head −1.

The [earlier unary state contraction](https://github.com/mxym/math/commit/3dd4fef3f6105be987e3f4727406dc8cf3f21567) does not halt from standard blank. The [86-step valuation-controlled stop](https://github.com/mxym/math/commit/e0387c2898fd9ff1f54cef26466613ceace21c48) uses a different continuation mechanism; here the final switch is the literal 101/100 distinction. This is not a claim comparing those small runtimes or scores.

Run python3 verify.py to replay 280 exact prepared tapes, including arbitrary preserved tails, and the literal all-zero checkpoints.
