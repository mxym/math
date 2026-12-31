# A joint rank-38 frontier: 360 without 018, 43 without 026

Zhang, Yongxian

Let T,N,F count genuine unoriented 026, 018 and Fano axes respectively in a hypothetical SRG(99,14,1,2) at station rank 38. With no other palette restriction,
~~~
T + 12N ≥ 360,   T + 11N ≥ 346,   T + 10N ≥ 328,   T + 9N ≥ 303.
~~~
In particular the second entrance (no 018) requires **at least 360 genuine 026 axes**, up from 346. The first entrance (no 026) requires **at least 43 genuine 018 axes**, up from 42. These are necessary populations, not exclusions of either entrance.

The proof links three pieces of actual graph data: stations missed by every ordinary 016, the parity of the number of used tips, and a discrete gap at saturation of the Fano support counts.

## Empty ordinary stars consume remote labels

Use the notation and [retained inequality of the 346 proof](../2026-12-31-double-121-hoffman-separation-346/). Write p=binom(F,2), h for the number of unordered Fano pairs of absolute product four. At a station x let m count ordinary 016 axes through x, and k its active tips (neighbors on such an axis). Orient each such axis positively at x. Of the seven mate edges of the neighborhood let j have both tips active. Let Pₓ count unordered pairs of those axes using the same full square at x, counted per square. The earlier inequality **before the 99-star minimization** is
~~~
2399T + 18600F + 30223N
 ≥ 1049215 + 292(p−h) + 900172 + 292·1386
   + (1/4) Σₓ (19012 k + 292 Pₓ − 13133 m).
~~~
Indeed substitute the lower bound on 4(Z+584H) there; no independent optimization of a stock already charged is used.

The [active-tip proof](../2026-12-31-second-active-star-tariff/) gives m=0 iff k=0. For k=4,…,14 the maxima allowed for positive m are 1, none, 3,6,8,11,15,19,23,23,23. In particular m≤23. An empty star here means **m=0**, not a station of degree zero in the SRG. In the [square count](../2026-12-31-rank38-ordinary-square-stars-313/), write s for the number of different full labels. For max(0,k−7)≤j≤floor(k/2) one has
~~~
s ≤ min{binom(k,2)−j−m, 84−2m−binom(14−k,2)+(7−k+j)},
Pₓ ≥ 5mi−binom(i+1,2)s   (i=0,…,5).
~~~
The 84 labels are the nonneighbors of x distinct from x. Each full label is a positive station of an ordinary field through x, and there are also 2m private positive labels, distinct from one another and from all full labels. If x has at least q empty stars among its 84 remote stations then
~~~
s ≤ 84−2m−q.
~~~
Take a minimum of the three upper bounds: a remote label missed because its two tips are inactive could also be empty and must not be subtracted twice.

The checker minimizes the local cost over the given ranges of m,k,j with q=0 or 2. The respective lower bounds are −37999 and −36247. If there are **at least two** empty stars, fix two. At least 99−2−2·14=69 other stations have both of these as remote sites. Thus the sum of local costs is at least
~~~
−69·36247 − 28·37999 = −3565015.
~~~
The two chosen stars themselves cost zero. No assumption about their mutual adjacency is made.

## Zero or one empty star

Keep q=0 as a relaxation, but do not allow other zero stars in the positive list. The sum of m is divisible by 16, since every ordinary support has size 16. The number of even m is at least nine, as in the square count: their binary indicator is the all-ones vector plus the sum of the support indicators. Its image under adjacency modulo two vanishes by the signed eigenfield equations. Its weight is odd, and the fourteen neighbors of any marked station must be covered by the other marked stations at most two at a time. In addition, **Σ k is even**, being twice the number of distinct physical edges appearing on at least one ordinary support. The latter count is not the sum of edge multiplicities.

For each positive m and each parity of k keep the smallest necessary local cost over all k,j. On a prefix of the list of positive stars keep the minimum sum for each triple (sum of m modulo 16, number of even m capped at nine, sum of k modulo two). Append one star at a time starting with the empty prefix. At length 98 require the residues zero and at least eight even m: the one empty star supplies the ninth. At length 99 require nine. These lower bounds are respectively −3621800 and −3616988. Combining the three cases,
~~~
2399T + 18600F + 30223N ≥ 1448649 + 292(p−h).
~~~

## Fano support saturation is discrete

Let a,b be the absolute-one and absolute-two Fano pair counts, d the number of the h four-pairs having five common blind sites. Then a+b+h=p. Use tₓ for the number of Fano supports through x. At most [seven supports pass through a station](../2026-12-31-fano-station-seven-cap/), and F≤47. Pairwise support intersections have sizes one, two and four respectively, so
~~~
Σ tₓ=14F,       Σ binom(tₓ,2)=a+2b+4h=2p−a+2h≤42F.
~~~
In particular a≤T implies 2h≤42F+T−2p. More precisely
~~~
S := Σ tₓ(7−tₓ) = 2(a−F(F−43)−2h).
~~~
Any entry strictly between zero and seven costs at least six. One such entry alone is impossible since the total is divisible by seven. Hence **S=0 or S≥12**.

For the orthogonal projector P=(27I+J−9A)/63 onto the real minus-four eigenspace (J all ones), take the [projection identity](../2026-12-31-rank38-two-fano-frames-197/)
~~~
R := 63 ||Pt||² = 2F(36−F) + 18a + 72d − 36h ≥ 0.
~~~
If S=0 then t is seven times an integral vector, so R=tᵀ(27I+J−9A)t is divisible by **49**. This divisibility is not imposed on interior histograms.

## Simultaneous count check

As in the [joint integer frontier](../2026-12-31-rank38-ordinary-frontier-321/), use [a+2d≤T](../2026-12-31-fano-016-026-bank/), the [ten-class price](https://github.com/mxym/math/commit/517653f56e9a7dff7b5a00b931b29294aeb30abe) d+Σ_{i=0}^{F−1}floor(i/10)≤T, and the [edge-projection inequality](../2026-12-31-rank38-edge-projection-198/)
~~~
40302 h ≤ 65745 T − 12296 F² + 352251 F.
~~~
Also b≤16F by the [product-two bound through a station](../2026-12-31-fano-seven-light-sixteen/) combined with the seven-per-station theorem: at tₓ=6,7 use 13,16; below six use binom(tₓ,2). Each is at most 16tₓ/7 and each such pair is counted twice.

For F=0,…,47 intersect these inequalities over integer h,a,d with 0≤h≤p, 0≤a≤p−h, 0≤d≤h, retaining the same counts in every row. At N=0,T=359, before using the discrete S and divisibility tests there are just 20 tuples. Every one has F=44, 155≤h≤157, S≤10. Thus S=0, but the only remaining R values 88,160,232 are not divisible by 49. The last endpoint is impossible.

More generally the first T not rejected in this relaxation for each N is:
~~~
N= 0.. 9    360 348 336 324 312 300 288 276 265 253
N=10..19    241 229 217 205 193 181 170 159 148 138
N=20..29    128 118 108  98  89  78  69  60  51  42
N=30..39     36  31  27  23  20  16  12   9   8   6
N=40..43      4   2   1   0
~~~
Every fixed tuple that passes at a given T still passes at larger T. Thus it suffices to check each displayed value and, if positive, its predecessor. At N=0,T=360 only F=43,44,45 pass; this is **not** a construction. The stated linear bounds follow by minimizing over the table; larger N give them directly from T≥0.

Run `python3 -IB verify.py` for the full local prices, both dynamic programs (in one pass), and the integer frontier. Only standard-library integer arithmetic is used.
