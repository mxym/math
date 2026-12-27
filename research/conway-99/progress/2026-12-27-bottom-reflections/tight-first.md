# Tight-to-loose payments under positive-edge reflection

Zhang, Yongxian. Write L2 for the number of loose genuine 125s with two positive edges. Tight means that the source has exactly two distinct clean keys, loose that it has more (the terminology of the [complete tight catalogue](https://github.com/mxym/math/commit/a1d999945f4bd822344d43b48acd5a5604e5e785)). In the two rank-38 fourth true-125, no-230 supports let B101,B160,B211 be the three bottom type populations. Then both positive-edge reflections of each type 101 or 211 bottom are loose. A type 160 reflection is either loose, or one of just six formally remaining tight types 123, 130, 135, 147, 154, 155. Existence of any of these tight pairs is not asserted.

Let Q6 count the actual tight fields of these six types. Using the [two-step private-receiver bound](https://github.com/mxym/math/commit/ba444dc28425a0003cdd6af6139f571db4039c6e) gives the two unconditional physical inequalities

    L2 ≥ B101 + 2 B211,
    L2 + Q6 ≥ B101 + 2 B160 + 2 B211.

There are 2B101 arrows, with at most two per receiver; the 2B211 receivers are private and loose. Each of the 2B160 receivers is also private and disjoint from the previous ones, and at most Q6 of them can be tight. Thus L2≥B101+2B211+max(0,2B160−Q6). Each loose field has at least one clean key beyond the guaranteed two; these are actual lower bounds on the number of such fields, not additional disjoint extras when the same field's previous path or cube bonus already makes it loose.

**Exhaustive comparison.** Enumerate every canonical 25-site tight board and both possible pivot ends via the 371-board catalogue. The other source is one of the three specified bottoms. A potential second board rooted at a positive edge can be dropped when its own reflected positive shore does not induce the two positive edges of a bottom field. There remain 175 rooted charts to compare. The same 13-site signed overlap as in the previous theorem leaves 480 rooted labelled isomorphisms, of which 88 pass the lower-bound test on already known common neighbours across the 37-site union.

At this stage the 12 private sites of each source are identified and all unknown edges in its 37-site union are between the two sets of 12. Each private site meets exactly one endpoint of the shared pivot e. The set of all 14 neighbours of each endpoint is **completely known** in the union. In particular each group of 12 splits into six on each side. For a private site s its missing number of neighbours in the other board's group at a pivot end v is exactly 2−1_{s~v}−|N_known(s)∩N(v)|. It is zero or one: for a nonadjacent end the other end is already a common neighbour; for an adjacent end the total is just one. Thus each of the four six-by-six cross blocks is a prescribed partial matching. Generate every choice with exactly the required row and column sums, discarding a newly added edge only when it overfills an actual pair's codegree. Unknown edges are never treated as required zeros before the block is saturated. Every real union occurs. Only twelve rooted overlap maps admit any such matching, two for each of the six listed targets, and all twelve start at type 160. The replayer needs only an existence check for a matching in these twelve cases; the other 76 were exhausted. This is a necessary local test, not a realization of the twelve pairs.

Reproduce with the published base verify.py present, Python 3 and Node (no extra modules):

```sh
node tight-decks.cjs | python3 -IB tight-first.py
```

The deck generator uses the existing 371-board generator and canonical indexing; it emits row bit masks. The checker also compares the three bottom masks to the previously published independent certificate.