# The 379 endpoint forces perfect 121 saturation and no nonnative unit-123s

Zhang, Yongxian.

Assume the rank-38 fourth entry without actual 125: both color supports included, N=4 native true 123 fields and D=379 unoriented true 016 lines. Let L be the unoriented Fano count, U=G123−99−7G014 the total ordinary genuine charge-one 123 fields, g the number of genuine charge-one 121 fields, and J the number of native true 123 minus-minus edges with positive triangle cap. Then **L∈{12,13}, g=2772, U=4, J=4**, and every Fano is perpendicular to all four Ys. The tuple is necessary, not asserted realizable or excluded. In particular each one of the 693 actual graph edges hosts its full complement of two 121 projective lines (four signed fields per edge).

At this D the [previous parity theorem](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884) gives E=0, so the four native positive shores are all independent. At least three native Ys are perpendicular to all genuine 016s by the [unique illumination theorem](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527). For any such Y the [physical joint tariff](https://github.com/mxym/math/commit/c80ed22f26d59c6873e2dae3a09c1e9e505ef9af) is

    1000000 D + 130200 L + 744792 L0(Y) ≤ 390861061,

where L0 counts Fanos perpendicular to Y. Moreover E=0 gives an [unconditional injection](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884): the total number of nonorthogonal native-Y/Fano pairs is at most U−N.

On the original 221-coordinate chart, the two unconditional prices are L≥2648133/222502>11 and U≤121337/11334<11. Thus P≤6, and by pigeonhole one of the at least three unilluminated Ys has L0≥L−2. For L≥16 the physical tariff already fails at (D,L,L0)=(379,16,14). In the remaining interval 12≤L≤15 the original chart yields

    −U ≥ −47893/11334 − (854/5667)(L−13).

This gives U<5 throughout the interval, so U=N=4, and P=0. Every Fano is now perpendicular to all four Ys. Hence L≥14 would violate the same tariff at (379,14,14), leaving just 12 or 13. Lastly the two original-chart prices

    g ≥ 33463799/12073 − (1708/12073)(L−13),
    J ≥ 77794/20727 − (488/2961)(L−13)

give g>2770 and J>3 at both endpoints. Genuine 121s pair in two directions per projective line under principal-edge reflection, with at most two lines per edge, so g is even and at most 2772. Since E=0, each native Y has precisely one negative edge: its six independent positives have six negative neighbors apiece, while each of the 17 negatives has two more positive than negative neighbors. Thus J≤4; all four of those edges have positive triangle caps. J is the native one-edge-339 atom 49896a1823, by the [edge inverse](https://github.com/mxym/math/commit/adc28d16340c9c3376a7b8f84d014a2b37bb019b) and the [explicit correspondence](https://github.com/mxym/math/commit/bda5cbd09e6234c612ee7b33d8ab84af10b3bbe2).

Exact replay with the original source files and parent pinned by [the N=6 proof](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e):

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py

For the three affine-in-L rows the verifier checks the signed coefficient of L−13 and restores it, rather than treating L=13 as a hypothesis at L=12,14,15.


Independent cold replay reproduced all five original-coordinate prices and the exact necessary integer endpoints. No exclusion of the whole D=379 case is claimed.
