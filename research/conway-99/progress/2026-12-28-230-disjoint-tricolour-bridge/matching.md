# In fact the angle-one pencil graph is a matching

Zhang, Yongxian

Assume no true 018 or 026, at any rank, with 125,228,230 unrestricted. The components of order three admitted as an upper bound in [the pencil reduction](pencil.md) cannot actually occur.

Indeed for a two-edge path x--y--z in that proof, the endpoints have x·z=2 and the real field F=x+y+z−(d_a−d_c) has square 14. Hence F is an ordinary Fano. But F·x=16+1+2−14=5, contrary to [no absolute product five at any rank](../2026-12-23-fano-support-and-016-signed-mass.md). The source's result concerns all real Fano and all real 016 fields, including this F. Thus the angle-one graph in each actual opposite-shore nonedge pencil is a matching; no saturation or choice of 228 inverse is assumed.

For completeness, the stated Fano obstruction also has a finite direct check. Orient a Fano F and ordinary 016 x with positive product five: F−x has square 20 and must be signed-unit, so no sign-opposing point is shared and the support intersection has exactly five points. A point outside a Fano sees at most one on each of its two shores: two sites on one shore already have both their common neighbors in the opposite shore of the 2-(7,4,2) design. In the bipartite physical C8 deck of x all neighbors of a given site have the same sign in x. Thus for the alleged five-set, each of the other eleven deck sites would see at most one of it. The all-subsets replay below finds no such five-set (and finds 36 four-sets and eight six-sets as positive controls). This does not reassign novelty to the previously published Fano theorem.

Let K_1,K_2 be the [actual angle-one classes](price.md). Each has a unique eligible nonedge and is an edge of its pencil. A 016 line meets 32 opposite-shore nonedges, giving

    K_1+K_2 <= 16D,
    2 B <= 5K_1+4K_2 <= 80D-K_2.

In particular the disjoint double-root count B is at most 40D. The assertion concerns disjoint *double* roots, not all V genuine 230s. It does not prove a remaining support impossible. Reproduce with `python3 -IB matching_check.py`.
