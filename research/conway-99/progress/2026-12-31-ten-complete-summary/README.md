# No ten-odd four-direction square in the rank-38 L+226 palette

Zhang, Yongxian

Choose four actual one-negative-cap 226 fields, one per direction of one physical induced square C, and let W be their sum minus (3I−A)1_C. Then W cannot have exactly ten odd entries. This is a result for these physical quartets, not for arbitrary binary kernel words and not a nonexistence proof for L+226.

**Signs and small cases.** The physical four-mother wing/far description makes every W entry at most +1 (corners 0, leaves −2, ordinary wings 1 minus their negative-bit count, far sites minus their negative-bit count). At weight ten, the full-rank ten-word census d937b530112328e58fce44bb1b79363815ffbefa rules out −4 and permits at most one −3; 1ec81cf485f405b8dbadeba92667db04a73e8db7 eliminates that entire one-pole domain in L+226. Thus the ten odd sites carry only ±1. Write t for the number positive. At t=0 a nonempty nonpositive square word has weight at least 22 (e253e49511d398cc79e2b7ae5dad06ee1fdc2b0a); at t=1 the rank-free charge-four transfer gives weight at least 16 (2275e7fd00b188c04e0c9c01478a45b4ae4066ba).

**Four or more positives.** f6cab910e65aec407ab84121733a1e395e746c39 gives t≤7, including the elimination of every larger count, and c4f0390e69d8af06819f1444c7743143416b702b eliminates seven. For t=6 the only odd-support edge counts are 0,4,8,12; the four blind leaves preclude 12, and 99aefce3, b6e6528d and f60e11d0 eliminate 0,4 and 8 respectively. At t=5 the 12-edge bound and the independent-support proof 73fe1684 cover 12 and 0, and 6a5538bf6a2c826087f527c9ac11714d40a83659 covers 4 and 8. For t=4 the full 3605 populations become 45 (63eab330), then 18 (7c398f60), then 6 (ace1023c), then two inequivalent populations (2cfe8798). Both 2665 and 3253 are excluded (c7696bb8; b71d2eddc92a21771e7535e53f385ac047fe06a7).

**The two low-count lists.** b52e8baa97484570ccb93c3da1faa7c9deccb474 regenerates the entire 99-site square/mother domain. The 10,662 two-positive populations reduce to 8; the 6,768 three-positive populations reduce to 16. The zero-based IDs below are disjoint and exhaust those two lists.

| t | Excluded population IDs | Exact exclusion |
|---|---|---|
|2|489; 609,4039,568; 357; 2481,2809; 405|e2c28cdf; 6fa2a269; d4b7ad67; 628e4c24; 0c934a5f2ba066376ac390a2a48e5c6227133bb1|
|3|32,1043; 90,268,486; 3837,1978,1940; 1938,2047; 784,792,866; 37,403,2049|fd9512cd; 83a796b4; 12ae3c79; f13808f8; ad35f417; c2aed4bac3436e3d8c0f0d0a636e755694b5b6fa (244,633 joint assignments, zero extensions, zero unresolved)|

**Counting consequence.** On L+226 a physical full square cannot give a zero parity word (8322fbb4); a nonempty kernel word has weight at least eight and W has even weight parity by its mass −44. The eight-odd layer is already closed (b02aa99c78b751f6e04e5263d7dd406c1b01bf87 and its dependencies). Therefore every such square, after choosing one quartet, has at least twelve odd sites. If the retained-direction count g is at least 7,944, there are at least 1,707 different full squares by 8322fbb4. They supply at least 20,484 incidences (chosen physical square, odd site). This is not a count of different parity words and by itself is not a contradiction.
