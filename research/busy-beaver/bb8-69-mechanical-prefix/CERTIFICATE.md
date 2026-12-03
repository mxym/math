# Finite mechanical-prefix certificate for the strong 8-state cold trajectory

This is a restricted negative theorem on a finite specified prefix, not an upper bound on BB(8) and not an example of halt after Graham.

## Statement and reference

Reference strong literal L:
1RG1RA_1RC1LB_1RA0RH_0LE0LD_0LB1LE_0LH1RA_0RD1RZ_0LD0RF
(start standard A, bi-infinite all-zero tape, head 0). A mechanical instruction is the triple (actual read symbol, written symbol, direction), excluding next-state name. A candidate with the same first N mechanical instructions must survive those N ticks if we speak of a continuation. A possibility of Z exactly on a last specified tick is excluded by the hypothesis of continuing and irrelevant to >g64.

All 8-state candidates sharing the first 79 mechanical instructions exactly preserve the whole reference physical cold trajectory and never halt. In fact all candidates sharing the first 69 instructions and continuing past them never halt: the additional configurations either have a complete table without Z or become an inductively verified low drift. This is not an exhaustion of candidate BB8 tables having a different mechanical prefix.

## Reproduction of the complete finite enumeration

This pseudocode is deterministic for the stated reference. It needs no proof software or nonstandard library. Use state numbers 0-7. Destinations may be Z only for a completed unknown slot, since we are enumerating machines continuing beyond N.

    ref = split L into pairs of instructions per state
    W = []
    q = 0; x = 0; tape = empty set
    repeat N times:
        b = 1 if x in tape else 0
        w, m, v = ref[q,b]
        W.append((b,w,m))
        set tape[x] to w
        x += (1 if m is R else -1); q = v
    # Optional pruning; exact implication by induction along a common input prefix.
    bad = NxN all False
    for i from N-2 down to 0:
        for j from N-1 down to i+1:
            bad[i,j] = bad[j,i] = (W[i].read == W[j].read)
               and (W[i].output != W[j].output or (j+1<N and bad[i+1,j+1]))
    table = 16 initially absent (output,nextState) slots
    seen = 8 empty lists
    DFS(i,q,k):   # k = number of state names introduced, initially 1
        if i == N: report table; return
        if any bad[i,j] for j in seen[q]: return
        append i to seen[q]
        b,output = W[i]
        if table[q,b] is present:
            if its output equals output: DFS(i+1,its destination,k)
        else:
            for v from 0 through min(k,7):
                table[q,b]=(output,v)
                DFS(i+1,v,k+1 if v==k else k)
            table[q,b]=absent
        pop i from seen[q]
    DFS(0,0,1)

First occurrence canonicalizes labels, including initial A. Any partially assigned table can later be filled only at unvisited entries; enumeration is not restricted to an edit radius or fixed state usage. Compare canonical strings after removing underscores. Counts (N, total partial schemas, number with undefined single slot): (69,12,4), (74,6,2), (78,6,2), (79,4,2). At 79 two schemas fully assigned and 2*36 possible fills in remaining two, allowing write, direction, Z or any working state. Native checks through t7800 on all 74 fills agree, but the all-time argument is next.

## Four N=79 exact high schemas

S0: 1RB0RF_0RC1RG_0LD0LC_0LE1LD_1RA1LE_0LC0RH_1RB1RG_0LF1RG
S1: 1RB1RA_0RC???_0LD0LC_0LE1LD_1RF1LE_1RA0RG_0LC0RH_0LG1RA
S2: 1RB1RA_0RC1RA_0LD0LC_0LE1LD_1RF1LE_1RB0RG_0LC0RH_0LG1RA
S3: 1RB1RA_0RC???_0LD0LC_0LE1LD_1RF1LE_1RH0RG_0LC0RH_0LG1RA

The reference partitions into A/E/B/G synchronization points: unchanged A/E/B1 and C0 typed, raw p1/p2/≥3, and cap G0's actual no-tag/tag reader; exact films and fences are summarized in [the corrected outer induction](OUTER_INDUCTION.md). The [corrected outer induction](OUTER_INDUCTION.md) supplies two independent guards: (i) after any typed B0 C0, the right next actual bit is 1 (old FSeparates H/D owner lemma); (ii) each ordinary A0 successor is actual 0 (pinned 0LD cold prefix and every constituent outer-high type). Thus prefix and every full high return can be inductively transferred, not merely sampled.

S1 is a full relabeling of reference with old A B C D E F G H mapped A E F C D H B G, except old G1 is unknown B1 and never read by guard ii. S2 differs only typed F0 goes to B rather than A; on true first density, B1=1RA is exactly old A1, rejoins in the same physical tick. S3 similarly goes via H1=1RA instead, with B1 still unknown and never read. S0 uses old A mapped to new G after the initial event, old B C D E F G H respectively E A C D H B F; initial new A0 duplicates new G0 exactly. Its typed A0 redirects to B1, which is 1RG and equals mapped old dense A1 on actual first true density. All other raw/cap rows match under mapping. Each compares exact head/tape/time after at most one substituted phase label. Thus all four preserve even the complete mechanical high orbit, and none has a reachable halt.

## Two additional N=74-78 complete schemas

J1: 1RB0RF_0RC1RG_0LD0LC_0LE1LD_1RA1LE_0LC0RH_1RB1RA_0LF1RG
J2: 1RB1RF_0RC1RA_0LD0LC_0LE1LD_1RF1LE_1RB0RG_0LC0RH_0LG1RA

First actual difference t78 h=-4, paper [-8,-2]: old writes1/right; J1 A1=0RF and J2 F1=0RG really erase h and go right. Then match by cyclic A->F->G->A state relabeling (other states fixed). Native J1 t219 E0@-15, paper [-13,-10] plus lone -4. In a general such E0@h, left blank, right four ones at h+2…h+5, otherwise blank through h+6, arbitrary T from h+7 unchanged, exact 14-tick E0 A0 B1 G1 A1 F1 H0 F0 C0 D1 D1 D1 D1 D0 gives E0@h−2, bank shifted left two, read [h−1,h+6]. Thus genuine low drift with old star never read. Both tables are also completely filled without Z.

## N=69 extra two incomplete low schemas

U1: 1RB1RA_0RC???_0LD0LD_0LE1LD_1RF1LE_1RA0RG_0LC0RH_0LG1RA
U2: 1RB1RA_0RC???_0LD0LD_0LE1LD_1RF1LE_1RH0RG_0LC0RH_0LG1RA

At N=69 there are N79's 4, these 2, and 6 other completely specified rows without Z (including J1/J2). The two U initial films through native t506 never read undefined B1; with that set to 1RZ, replay t506 E0@−32, actual tape {-31,-30,-29,-28,-25,-22,-15,-8,-1}. General E0@h with empty left and right support {h+1,h+2,h+3,h+4,h+7} and arbitrary T from h+10, h+5,h+6,h+8,h+9 zero, both U do exactly 121 steps; E0@h−7 right has same valid prefix then 1 0^6 T, read range [h−6,h+8]. No B1. This is directly verified by replaying only the 121 native steps on the 5 declared local ones, recording which addresses read and final paper; arbitrary T unchanged by strict read fence. Induction ensures B1 can never be used and yields linear stride7 continuation. Both incomplete U therefore never halt regardless of placeholder. All other N69 extra tables have no Z literally. This completes the restricted N69 exclusion.

## Optional rank21 film obstruction

Generate native strong controlled variant by replacing only executed t1380 G0's destination D with F, preserving that instruction's write/move. Following t1381 now preserves true tag3 and moves right instead of erasing it left. Run same enumeration against this controlled mechanical film; 1381 steps admits 4 schemas but 1382 (first true output difference included) admits zero at k=8, 218421 next-state attempts/373950 checked events, no cap on any run. With 1395 film steps, also k=9 no schema (5232700/9611290). Thus inserting that particular mechanism cannot be achieved by reassigning states while keeping the unchanged opening film; a real microtiming or intermediate tape change before that first divergence is mandatory.
