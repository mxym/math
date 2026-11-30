# A prepared width-six wrapper with a clean width-four subcall

This is a **prepared-input** result, not a standard all-zero halter or a Busy Beaver bound. One deterministic eight-state, two-symbol machine executes a full width-four computation inside a specified width-six input format, removes its temporary marks and returns its entire output bank. The machine has no halt instruction. The eleven-cell control word in the wrapper is supplied as part of the input, not produced from blank.

## Table and notation

Rows are A–H; the two instructions in a row correspond to reading 0 and 1 respectively.

```text
1LB1LA_1LH1LC_1LF1LC_0RG0LE_1LC1RH_0LA1LA_0RE0RD_1RD0LG
```

A width `p` positive entry is D on a mark at coordinate `h`, with `p` consecutive zeroes to its left followed by a consecutive bank of `M` marks ending at `h-p-1`. A return is a specified configuration on the same tape, not a stop. The derivation below uses the ordinary arithmetic of the earlier [parity-gated width-four machine](../native-parity-gated-width-four-halt/). Only G0 and H1 differ here.

## Clean subroutine return

Ordinary width-two with label `11` still replaces `M` by `M+5`, advances D by two cells, and takes `4M+20` steps. The cleanup wrapper changes the transition sequence after a width-two `10` followed by two marked cells. After all bank arithmetic, D reads zero on the old leading bit at `h`. The five transitions D0, G0, E1, H1, G1 leave D on zero at `h+3`, clear the two marked cells `h+2,h+3`, and leave the whole output bank, which ends at `h-1`. The clock is `4M+23`.

In a width-four even final batch, the last width-two child uses exactly that `10` form, with child head `h-4`. It returns D on zero at `h-1`, leaves a dense bank of `8+5M/2` ending at `h-5`, and restores zeroes in the entire scratch interval. The exact time is `U(M)+1`, where `U(M) = M + 20 + 10 k² + 22 k`, with `k = (M+1)/2` for odd `M` and `k = M/2 + 1` for even `M`.

Odd width-four batches are unchanged: after `U(M)` steps their next positive width-four entry is at `h-1`, with bank `(5M+11)/2`. Thus any legal width-four input has a finite clean return after exactly `v_2(3M+11)` odd batches, followed by one even batch. The right tail beyond the original positive head is not touched.

## The width-six input format

Start at width six with any positive bank size `M`. To the right of `h`, the eleven bits at `h+1` through `h+11` must be `11011001011`, i.e. the marked offsets are `{1,2,4,5,8,10,11}`. The tail beyond `h+11` is arbitrary. The left exterior is initially zero at least as far as the least coordinate of the final output bank; any marks strictly beyond that are untouched.

1. **First width-two call.** The width-six positive opening writes and restaples the three marks at `h-6,h-5,h-4`. It clears the stamp at `h-2` and reaches D at `h-1` after 15 steps with a legitimate width-two bank of `M+3`. This is the `10` call with the required two following marks. Its clean return takes `4(M+3)+23` steps, so at tick `4M+50` D reads zero at `h+2` and the bank of `M+8` ends at `h-2`.
2. **A right separator.** The five transitions D0, G0, E1, H1, G1 consume the isolated pair at `h+4,h+5` and advance the empty D port to `d=h+5`. They neither access nor change the bank.
3. **A second width-two call that joins the banks.** The three cells `d,d+1,d+2` are zero. D0, G0, E0, C0, F0, A0, B0, H0 form a lower three-mark bank and two upper stamps. Two ordinary three-step staples and D0, G1 reach the positive at `d+2=h+7` in 16 moves, with bank `[h+2,h+4]`. The supplied bit at `h+8` gives a true `11`; that width-two call takes 32 moves and puts a bank of 8 at `[h-1,h+6]`. Its lowest visit is at `h-1`. The new bank is adjacent to the untouched old bank ending at `h-2`, so their union is one continuous bank of `M+16` marks.
4. **The real width-four subcall.** D is now at `h+9` on zero. D0, G1 consume the mark at `h+10`, reaching the positive at `h+11` with four actual separating zeroes. This is a canonical width-four entry of mass `M+16`, reached after `4M+105` steps. It executes the full arithmetic of the preceding section and returns.

In particular, if `M` is even, the output is a dense bank of `48+5M/2` marks ending at `h+6`, with D on zero at `h+10`. The total time is `4M+106+U(M+16)`. For odd `M`, put `M_0=M+16`, `r=v_2(3M+59)` and `M_{j+1}=(5M_j+11)/2` for `0 ≤ j < r`. The return is at `h+10-r` with a dense bank of `8+5M_r/2` ending at `h+6-r`; the clock is `4M+106 + Σ U(M_j)` for `j=0,…,r`. The program is consumed: any remaining marks in its interval belong to the output bank, not to scratch or control. For `M=2` the positive child is entered at tick 113, does ten real width-two calls, and returns at tick 1,352 with 53 consecutive ones.

Run `python3 verify.py` for literal checks of the cleanup and separator, 144 translated even-mass width-six compositions, and 12 complete odd-mass compositions. The input format and return theorem do not show that this table reaches the format from blank or that another table's halt can be appended to it.
