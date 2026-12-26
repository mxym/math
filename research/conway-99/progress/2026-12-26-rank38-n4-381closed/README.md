# The remaining N=4, D=381, E=2 layer is empty

**Zhang, Yongxian.** Same fourth-entry no-125 supports as the raw-028 invoice theorem. The [known range](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884) says E is either zero or two. The [companion raw-028 argument](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8) closes E=0; here we close E=2, hence all of D=381.

E=2 means that two of the four native true 123s Y have independent positive shores, and two have one positive edge. At least one independent-shore Y is dark by [uniqueness of illumination](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527). Write L for the unoriented Fano count, U for the ordinary true 123 count. The [published 221-coordinate identities](https://github.com/mxym/math/commit/474818a3fa5d6d4b4a4183d18c7c1cab2247a580), after restoring D−379=2 and E=2, give

    U ≤ 121337/11334 + 2·56749/5667 − 2·141659/15112 <12.

The [all-E Fano injection](https://github.com/mxym/math/commit/dc5d5ffc7ad870fc47740a6914092a47ff81185d) permits at most U−N≤7 nonperpendicular Y/Fano pairs. The dark independent witness thus has L0≥L−7 perpendicular Fanos. At L=18,L0=11 its explicit inequality 381000000+130200L+744792L0≤390861061 would fail. Therefore L≤17. Now the affine-in-L price is

    U ≤ 47893/11334 + 2·56749/5667 − 2·141659/15112 + (854/5667)(L−13) <7.

So L0≥L−2. At L=13,L0=11 the physical left side is 390885312>390861061, proving L≤12.

Let W=49896a1913+16632a2837 count raw native 028 +++ one-edge triples once and two-edge triples twice. Each of the two independent Y contributes at least 264 by the preceding theorem. Each positive-edge Y contributes at least 88, without making any assumption on the structure of its negative shore. Namely, choose any of its four isolated positive points p, and take Z=Y−d_p. The thirteen +1 points of Z are the other five positive Y points and the eight Y-zero neighbors of p. The former contain the positive edge. As eight points among the seven matched pairs of N(p), the latter contain at least one whole edge, disjoint from it. Each of these two edges gives eleven incidences with a third +1 vertex. There is no triangle of +1 vertices in **any** raw neutral norm-28 vector: for a triangle T the stationary sum D_T has norm 39, and if Z=+1 on T then D_T·Z=21, so D_T−Z has charge 3 and norm 25, below the absolute mass 33. Consequently all 22 incidences are counted by W. The four p give 88. Each chosen Z has a unique negative double p and no positive double; p and Y recover from Z, so these sources are globally distinct. The other orientations used for the independent-shore Y have a positive double and cannot duplicate them.

The number J of negative edges with a positive cap is at most the total number N+E=6 of native-123 negative edges: for a true 123 with e positive edges that negative edge count is 1+e, by summing positive-negative degrees from both sides. We have proved W≥2·264+2·88=704, or 264N+20J−W≤472.

On the other hand, the single dual certificate of the [companion raw-028 theorem](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8) was checked with its E coefficient explicitly restored. Thus, with L≤12, D=381, N=4, E=2,

    264N+20J−W ≥ 320328/637 + 2·7200/91 −17424/91 + 2·634/13 > 567.

This contradicts 472. This finishes the D=381 population for either formal support, but not the higher D populations. Verify the raw dual using the companion seven input files; the present script checks the rational substitutions and the strict comparisons.


Independent exact arithmetic replay passed, and the predecessor original-coordinate certificates were checked for both the D and E signed coefficients before restoring them. The strict lower bound is 361292/637 > 472. Both E=0 and E=2 are thus excluded at D=381.
