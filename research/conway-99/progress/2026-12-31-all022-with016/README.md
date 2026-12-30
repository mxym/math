# The 022 overlap inequality with ordinary 016 present

Zhang, Yongxian

At rank 38 fix a genuine signed 022 field Q. On a selected family of its distinct genuine 018 splittings for which **all pairs** make (22,22,28) boxes, let m be the size, d the number of pairs with native long 028, and w the total common private sites of all pairs with nonnative long 028. With **no palette restrictions**, we have
~~~
m ≤ 20,                 binom(m,2) ≤ 3m+5d+w.
~~~
In contrast to the [earlier private-overlap proof](../2026-12-30-private-overlap-022-ledger/README.md), the graph may have ordinary 016 and the selected family may also be a proper subset of the actual splittings at Q.

Write the splittings as Q/2±u_i. In a negatively switched group u_i²=25/2 and u_i·u_j=−3/2. Nine such terms sum to a vector of norm squared 9/2. All coordinates of this sum at the 22 singleton sites of Q are half integers, giving mass at least 22/4>9/2, independently of any 016. This is the eight bound from the [all-palette thirteen-box proof](../2026-12-24-rank38-thirteen-physical-boxes/README.md), not an assumption that the previously used seven bound survives when 016 is allowed.

Repeat the [finite pivot decomposition](../2026-12-29-022-sixteen-split-cap/README.md): orient to one pivot, project to the span modulo its radical in the 5-dimensional perpendicular to Q, and check all nonsingular pivot Grams of ranks 1 through 5. With pair costs ±3/2, normalize as in the cited proof to M with diagonal 4 and off-diagonal 3 or 4 in F7. Equal signature in rank 4 or 5 means equal oriented finite vector, hence a native long axis; in smaller rank do **not** make that inference. On every sign-switchable negative subfamily of k, the sum of the private overlaps c_ij is at least ceil((6k(k−1)−22k+22[k odd])/8), by summing the 22 signed words. A pair contributes at most two, the actual doubles of its long axis. Use up to three such constraints at once as in the prior proof, divide by maximum multiplicity of a class-pair category, and debit known native overlaps or at most 2d at low rank. No other part of this argument assumes absence of 016. Our verifier reruns all original rank/pivot and switching pair tests, now with the cap eight on every negative class union: 4,764 populations, 622 distinct cost records including the empty one; every record has the claimed two inequalities.

For a whole family at Q, let e be the number of exceptional pairs *not* of the stated box type, Cg=binom(m,2)−e. The same d,w count only nonexceptional pairs. Then
~~~
m ≤ 20+e,      Cg ≤ 3m+5d+w+26e .
~~~
Indeed in the graph of the e exceptional pairs the independence number is at most 20, and deletion of one endpoint per exceptional edge yields a clean family of size at least m−e. Write beta(m,k) for the minimum number of same-part pairs for k parts. Then e≥beta(m,20), and the independence number is at least the smallest k with beta(m,k)≤e, by Turán. There is a vertex cover of size b at most both e and m−k. Deleting b vertices loses precisely at most binom(m,2)−binom(m−b,2)−e nonexceptional pairs, so the unpaid excess above 3m+5d+w is at most b(m−4)−binom(b,2)−e. For m≤58 the verifier either uses that expression at the nondecreasing upper endpoint, or the trivial bound binom(m,2)−e−3m: the ratio of excess to e never exceeds 51/2. For m≥58, use e≥m(m−20)/40 together with 20(m−7)≤27(m−20). The assertion at e=0 is the selected-family proof.

**First entrance with genuine 018 and no genuine 026.** By the [true angle-five transfer](https://github.com/mxym/math/commit/5309c0cd665f686d59258d4491bca275d3978b79) and the full short-axis list, the exceptional pairs at 022 have boxes (16,22,34) and (20,22,30), with global counts W and V. The normalization below is the [all-palette native box ledger](../2026-12-24-rank38-thirteen-physical-boxes/README.md): U0,U1 count (22,22,28) with native/nonnative 028; T1 counts (20,24,28) with nonnative 028; z1=2Z0+Z1 counts nonnative 028 incidences in (16,28,28). Snn counts genuine nonnative charge-one norm-23 fields and F unoriented Fano axes. The resulting whole-graph price is
~~~
2(U0+U1) ≤ 3a7+10U0+36Snn+252F+12(T1+z1)+26(V+W).
~~~
To verify the only additional term over the earlier overlap proof, fix a nonnative long 028 having c marked double sites and j splittings. Its O orthogonal pairs are exactly its (22,22,28) boxes; let D+B mark the other (16,28,28) or (20,24,28) pairs at this 028. A completely orthogonal subset has size ≤3 by the [rank-38 nonnative quotient](../2026-12-29-028-orthogonal-quotient/README.md); therefore O≤3+3(D+B) by Turán (as in the [native seven-split ledger](https://github.com/mxym/math/commit/199d148415e476f1c2a79ff9d242a65b8163565c)). Its contribution 2cO to the sum of w costs at most 6c+12(D+B), since c≤2. Sum only on nonunit nonnative long axes for this debit. The same real positive-double correction to genuine 123 or a Fano as in the private-overlap proof pays the first part by 36Snn+252F; the argument there uses neither a 016 ban nor a ban on 121. The last two terms in the displayed global price count actual occurrences: every good box has two distinct short roots and every exceptional box just one.

In particular at each Q, the [linear box theorem](https://github.com/mxym/math/commit/994bc88fd9117bbe41bf00b6dd406fec150b8537) gives e≤L016+L020 in this entrance. If e≤h at each root then the coefficient 26 may be replaced by min(26,15+h): m≤20+h and deletion gives excess ≤e(m−5) for m≥4. These are not cardinality bounds on all axes of a given shell.

Run `python3 -IB verify.py` for the complete standard-library integer check.
