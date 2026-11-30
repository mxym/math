# A two-bit return code for a binary Ackermann evaluator

Research on mxym's [five-/six-state callable core](../five-six-state-callable-ackermann-core/README.md). A structural difficulty in that core is that the next 0 initiates another call and the next 1 is an ordinary return: a caller cannot use a finite tail to request a halt. The nine-working-state table below separates **recursive return (10)** from **external halt (11)**. For every positive input m and arbitrary finite rank r, `00 11` computes the exact Ackermann–Péter value A(r,m), returns with the continuation unread, and then explicitly halts. No recursive return can trigger the external halt.

This is a **prepared-input** result. It is not an eight-state construction, a blank-start Busy Beaver bound, or a record.

```
1LH1RB_0LC0RB_0LD1RI_1LD1LA_1LB0RF_0RE1RZ_0LE0RG_1RI1RF_1RH1RG
```

Rows A through I, symbols 0/1. E is the command state. Write C(m,p;w) for head h in E with m≥1, a bank of 2m consecutive marks ending at h−p−1, a gap of p=2r+1 zeros, and w beginning under h. All cells left of the bank are blank; the tail is an arbitrary finite binary word with all later cells blank. A return statement is at the configuration **before** the next instruction reads the new head cell.

* `00`: C(m,p;00t) returns at h+2 as C(A(r,m),p;t), never reading t.
* `10`: E1 writes zero, and F0 moves right over the second zero. Two steps give C(m,p+2;t) at h+2.
* `11`: E1 erases the first bit; F1 writes one and enters Z in the second step. The bank and the rest of the tail are unchanged.

## Physical induction step

For p=1 the transitions `E0 B0 C1 I0 H1 F0` are exact: the old bank tip is preserved, the blank after it becomes 1, the command's first zero also becomes 1, and the padding zero stays zero. The bank grows by two marks as the head advances two cells; this is A(0,m)=m+1.

For p≥3, E0 writes a return marker at h and B0/C0 place D at h−3. Let x=h−p−2m be the left end of the bank, and let b denote its current right tip. D crosses p−2 zero cells, filling them with ones via D0, then D1 crosses the tip b and sends A to b−1. If b−1 is also a bank mark, A1 moves B to b, and exactly p−1 occurrences of B1 erase b and the scratch strip. B0/C0 return D one cell to the left of its previous starting point, with the bank shortened on its right by one. Thus each of these 2m−1 passes costs 2p+1 steps and restores exactly the same geometry.

On the final pass D1 crosses the sole old tip x. A0/H0 create the new bank at x−1 and x−2, I1 preserves x−1, and G erases x through x+p−2. G0 at x+p−1 backs up onto the last erased cell. This last visit by G is why the child block has an even length. With h'=x+p−2=h−2m−2, the exact result is

```
C(m,p;00t) → C(1,p−2; (00)^(m+1) 10 t).
```

No step of this raw rewrite reads to the right of h. Its clock is 3+(2m−1)(2p+1)+(2p+2)=2m(2p+1)+4. The second bit of the original command, at h+1, is untouched and is the zero padding for the saved return.

Induct on r. The m+1 children start with bank parameter 1, successively replacing it by A(r−1,·). They consume exactly their allotted pairs, not their return or the caller's tail. The two-step `10` at h then restores the original gap p. The returned parameter is A(r−1,·) iterated m+1 times from 1, which is precisely A(r,m). Termination of each positive call follows from the same induction. In particular, an explicit halt on `11` at top level is safe for arbitrarily deep recursion, not only in a set of tested ranks.

Run `python3 verify.py`. It checks the full tape, head and state on 1,008 raw induction steps and 230 completed calls against a literal interpreter, including early-read guards and the external halt where specified. For example, r=3 and m=3 return with 122 bank marks after 24,520 steps; the `11` terminator takes two more.
