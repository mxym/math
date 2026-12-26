# At N=4,D=380 ten Fanos are impossible, and every native unit 028 has matching shores

**Zhang, Yongxian.** Both no-125 supports of the rank-38 fourth entry; assume N=4,D=380. Write L=G014/2 (physical Fano axes), C=C028/2 (raw neutral native norm-28 axes), g=G121, and H=G222 (all Hoffman cocliques). Then

    11 ≤ L ≤ 14,   C=L+357,   I339=Q0=0,   g≥2764,
    H−2L ≤3,   G228≤9.

There are exactly L+333 **genuine** native 028 axes, between 344 and 347, and both shores of every one induce matchings (not necessarily independent sets). At most four projective 121 rays are missing from the absolute capacity 1386. This excludes the entire L=10 layer, not the whole D=380 or N=4.

## Starting interval for L

At this endpoint E=0 and at least three of the four native 123s are independent-shore and orthogonal to all true 016s, by the [published counts](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884). Restore the exact coefficients of D−379 in the [affine dual identities](https://github.com/mxym/math/commit/474818a3fa5d6d4b4a4183d18c7c1cab2247a580), keeping N=4,E=0. This gives

    L ≥ 2648133/222502 − 40414/15893 > 9,
    U123 ≤ 121337/11334 + 56749/5667 < 21.

There are at most U123−4 ≤16 nonperpendicular Fano/Y pairs by the [unconditional injection](https://github.com/mxym/math/commit/dc5d5ffc7ad870fc47740a6914092a47ff81185d). Of the three dark, positive-independent Y, at least one has L0≥L−5 perpendicular Fanos. Its [single-field price](https://github.com/mxym/math/commit/c80ed22f26d59c6873e2dae3a09c1e9e505ef9af) is 380000000+130200L+744792L0≤390861061, whence L≤16. Restoring the coefficient of L−13 as well gives

    U123 ≤ 47893/11334 + 56749/5667 + (854/5667)(L−13) < 15.

Thus one of the three Y has L0≥L−3; the same price at L=15,L0=12 already fails. Therefore 10≤L≤14.

## Integer and physical census

The two original-chart prices C339≤60217161/255241<236 and g≥33348593/12073>2762 apply on this entire interval. The established identity C339=231+N+E+I339+Q0 with both terms nonnegative forces C339=235 and I339=Q0=0. Since g is even, g≥2764. The [physical wedge price](https://github.com/mxym/math/commit/8bb8caf2222e1c16ae4082849e7a3d97e227b540) gives a total of at most 3I339+Q0 monochromatic shore wedges among all native unit 028s, hence none here.

If L=10, the stronger g≥573409/207>2770 and H≤2239/108<21 imply g=2772 and H=20: each Fano already determines two distinct matched Hoffman cocliques. Under these consequences, the new exact interval for C is [2010713/5488,2946995/8036], strictly between 366 and 367. Neutral vectors of positive norm are paired freely under negation, including all native nonunit vectors, so C is an integer; contradiction.

Independently of L=10 the entire interval obeys

    1955273/5488 ≤ C−L ≤ 483465817/1351448,
    H−2L ≤ 117763/33316,   G228 ≤ 235526/25493.

Hence C−L=357 and the claimed integer caps follow. The [standard native nonunit split](https://github.com/mxym/math/commit/bb1475e104ceace035e297e54a303cd353d8f1d8) gives native true 028 = C−6N+E=L+333. These are necessary restrictions; they do not assert a realization or exclude the other four Fano counts.

Run the ten original 221-coordinate exact identities with the same hash-pinned inputs as the [D=379 proof](https://github.com/mxym/math/commit/ba44b7bf82b4aa2349e08d0012833c5d5294d612):

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py


Independent cold replay passed all ten original-coordinate rational prices, and the stated L=10 integer contradiction and L=11…14 bounds.
