# Seven bad sources with just one short exchange require a true 018; only radius ten survives

Zhang, Yongxian

At full rank 38, let K7 count nonadjacent positive root pairs P where the **entire bad-337 fiber** consists of seven sources and only one short pair (exchange radius ≤18). Good sources at P are immaterial. This is exactly the old exception of the [six-bad theorem](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). On the whole branch **without genuine 018, K7=0**. More generally even when all markers exist, the unique short radius must be ten, not fourteen or seventeen. No absence of 026, 337, Fano, 016, or any other family is needed for the general reduction.

## One integral vector for all cap layouts

The two choices of endpoint of the unique short pair give two six-sets all of whose pair radii are exactly 19. Each has three bads at each missing hat. Hence the switched sources have the same missing hat h; in the full seven, four sources miss h and the other three miss the other hat j. Every pair except the switched pair has radius 19. Write r for the switched distance. The published six-line rank-38 argument leaves r=10,14,17 (the other five orthogonal labels determine the line, and native 014 is absent). Put H={h,j}, D_v=(3I−A)e_v, S=the sum of the seven actual 337s. The uniform witness is
~~~
 F=S−4D_P−2D_H+1.
~~~
Its charge is 21−8−4−9=0. At each root it is 7−12+4+1=0. At h it is −3+8−6+1=0; at j it is −4+8−6+1=−1. It is thus nonzero regardless of cap adjacencies or omissions.

The same-source square is 37, a long pair has product 18 and the switched pair has product 37−r. Thus S²=7·37+2(20·18+37−r)=1053−2r. Also S·D_P=7·26, S·D_H=7·5 and S·1=−231. Both station pair-squares are 50, their product −20, and D_P·1=D_H·1=−22. Directly
~~~
 F²=38−2r.
~~~
At r=14 or 17 this is 10 or 4, below the minimum 14 for a nonzero integral neutral field. At r=10 it is 18 and F is necessarily signed unit: a coordinate of absolute value at least two, shifted by its station with the better sign, would produce an integral absolute-charge-one field of square at most 18+23−28=13<21. Thus an actual marked 018 occurs. The switched difference is an actual neutral signed-unit 020 since it is a difference of two 337s with identical positive pair; its product with F is zero. This does not say every orthogonal 018/020 pair realizes a K7.

## Physical hats and incidence prices, not independent formal directions

At a square cap m each source is zero or negative; D_P(m)=D_H(m)=−1, so F(m)=number of omissions among the seven. This is 0 or 1, in particular the switches cannot both omit the same cap. For switched and nonswitched b one has respectively S·b=154 or 145, hence F·b=7 or −2 by the same station products. The actual 026 g=b−D_(P+missing hat) associated to each bad by the [marked P3 transfer](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-unit-26-37-transport.md) satisfies:
* the two switches at h give F·g=7;
* the other two sources at h give −2;
* the three sources at j give 5, since F(j)=−1.

If C7,Cm2,C5 count graph-wide **compatible ordered oriented (018, actual negative-P3 026)** pairs at these products, then 2K7≤C7, 2K7≤Cm2 and 3K7≤C5. Each real marked g fixes P and b via its unique negative path; it cannot recur at a different counted root, and the displayed counts use distinct g inside that fiber.

There is also a price not involving 026. A fixed oriented F has nine possible negative sites j. At one such j, letting d be its number of F-negative neighbors, the eigenrelation gives 4+d positive neighbors and 10−2d zeros. Both roots in P must be zero neighbors of j and nonadjacent. For d≥1 there are at most binom(8,2)=28 candidate pairs. For d=0, among the ten zeros at least three pairs are mates in the seven-edge link of j (only four positive sites to pair with zeros). These pairs cannot be P, leaving at most 42. Thus K7≤378 times the oriented genuine-018 stock, or ≤756 times its unoriented stock; the product-7/−2/5 prices can be used instead. No graph-wide bound on the existence of r=10 when such physical fields are abundant is asserted.

In particular the prior bad-only inequality Nbb≥H26−20790−K6−K7 improves on the entire no-018 entry to Nbb≥H26−20790−K6. The six-all-long exception K6 is not removed by this note.

Run python3 -I -B verify.py for a standard-library reconstruction of the seven-source/physical-square Gram, all three norms, the signed transfer prices and the local cap inventory.
