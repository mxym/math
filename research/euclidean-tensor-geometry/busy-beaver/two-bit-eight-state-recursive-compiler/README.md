# A two-bit recursive compiler in eight states

**The standard all-zero tape does not halt.** The literal native trajectory stays at physical width zero. Higher recursion and the final two-step bank-preserving shutdown are exact for the specified prepared inputs only. This is not an improvement to a Busy Beaver lower bound for eight states.

Rows A through H, reading 0 then 1, are:

```
1RD1RG_0LE0RB_1LA0RB_0LF1RA_1LD1RD_1LF1LC_1LE0RH_1RZ0RG
```

Prepared layout: positive word 01, even physical width p>=0 and odd contiguous bank M=2m+1 at [h−p−M,h−p−1], no other left marks, arbitrary right after h+1. At p=0, G0 stamps the first input cell (h), and E1,D1,A1 preserve the old last bank mark and both actual new marks sequentially, giving G at h+2 after **4** steps with p unchanged, M+2. For p>=2, G0/E0 print actual 11 at h−1,h in addition to existing dummy h+1; D0 leaves h−2 zero and starts F at h−3, so fill length k=p−2 is even. F1 enters C at the next left bit. If 1, C1 clears it and B1 clears actual old current mark and k scratch marks; B0/E0 print 10, D0 skips one zero, F refills k marks. Each iteration consumes two true old marks, shifts both limits left two, and costs 2k+6.

If left bit blank (final original singleton x), C0/A0 write **two** new marks x−1,x−2, then D1/A1 preserve first new mark and old sentinel x, reaching G on the scratch at x+1. The k scratch marks are even and ordinary G/H pairs clear them. At G y=h−2−2m, bank3 ends x; width y−x−1=p−2. Raw control is exactly 0(10)^m111=(01)^(m+1)11, out of phase in neither direction; raw clock (p+1)(M+1)+2. Finish m+1 genuine lower calls then normal pair; time raw + sum child times +2, advances h by two, retains same p and arbitrary farther tape. Thus F_0(m)=m+1 and F_p(m)=F_(p−2)^[m+1](1) for normalized mass m=(M−1)/2. In particular F₂=m+2, F₄=2m+3, F_(2r)(m)+3=2 up-arrow^(r−2)(m+3) for r>=2, zero arrows doubling. Lone real 10 after completed compute does G1,H0, halts in 2, swaps the lone mark for the next, preserves whole bank and farther tape.

**Standard all-zero from A does not halt or progress to p>=2.** It reaches G h1, p0, bank3, virgin suffix after 7 steps. For any such width-zero virgin positive with dense bank M=2m+1, since dummy h+1 is actually zero, the first path is G0 E1 D1 A0 D0 F1 C1 B1 B0 E0 D0 and reaches F at h−1 with entire bank unchanged and only a new marked cell h+1 on right. Now the paired printer above uses k=0 and skips ordinary two-reserve end: it creates exactly 0(10)^m1=(01)^(m+1) from pose y=h−2m, seeded bank3, p0, in exact total 16+6m. It follows immediately that native at t29 is y=-1 with bank {-4,-3,-2} and two successive positive words. A native width-zero batch of l positives takes 4l then leaves virgin right and bank 3+2l, leading after another 6(l+1)+16 steps to next l+2 positives, head two places left. Thus exact nonhalting invariant on the actual native sequence with genuine recursively computable warm grammar; no final score or BB(8) bound. These positive words' accumulated mass is not an improvement.

Run `python3 verify.py` in this folder. It checks whole-tape basis, raw, composed, and terminal cases, as well as the parametric native producer and actual standard-blank checkpoints.
