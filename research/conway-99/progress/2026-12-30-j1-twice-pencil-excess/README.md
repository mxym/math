# Twice the pencil excess must be paid by actual 022 marks

Zhang, Yongxian

In the [native-C J=1 two-pin case](https://github.com/mxym/math/commit/0c803ae1678cec7bafc060af604141388eaa7994), let m be the size of any subfamily of genuine 018 lines oriented positive on a given C-pair I, e the number of its pairs at signed product seven. Then
~~~
e ≥ 2(m−10).
~~~
In particular the minima at m=11,12,13,14 are at least 2,4,6,8 respectively. Larger pencils are treated as well, not inferred by taking disjoint elevens. This is a lower bound, not a nonexistence claim or a claim that the displayed bounds are attained. All products on this pencil are 2,3,4,7.

Let a,b,d be its numbers of single-cap participants of the two kinds and double-cap participants (a≤b). Use the [complete signed-site cap mass](https://github.com/mxym/math/commit/1548be7517734d944401268e6087f947ef2c5dea) for these populations. It is a lower bound L for the squared norm of the sum, whose true value is
~~~
14m+4m²+6e−2e₃−4e₂.
~~~
A single group of five forces two internal sevens, and six force four (their signed masses ≥178, 250, respectively). These two groups are disjoint when their caps differ; groups with more than six inherit the six bound. The established two-mark result proves m=11. In each of m=12,13,14 if the previous size satisfies e≥2(m−11), the only case to test below the desired bound is exactly e=2(m−10)−1, and the seven graph must be a matching. Indeed deleting any vertex must preserve the preceding lower bound. One fewer than the tested count would force degree zero at all vertices (or already violate the preceding bound). At the tested count all degrees are at most one.

At twelve and e=3 the only cap populations meeting the upper cost 762 and the internal single-group demands are (4,4,4) with L=762 and (4,5,3) with L=760. Hence e₃+2e₂≤1. At thirteen and e=5 only (5,5,3) remains at L=882 versus upper cost 888, so e₃+2e₂≤3. At fourteen and e=7 no cap population meets the cost and internal single-group demands.

For the two surviving tests, use the published [physical six-dimensional residual inner product](https://github.com/mxym/math/commit/496479144e65d3424c61a3079fe35b120991255f): the Gram of actual neutral fields modulo seven has rank at most six. Give the matching the labels 01,23,..., and let all other pair entries start at 4, the same as the diagonal. Enumerate each choice of the remaining entries 3 and 2 within the allowed deficit. The seven entries equal zero in this matrix; no extra Witt-type or residue-class exclusions are assumed. In dimension twelve the 64 labeled matrices have minimum rank seven. In dimension thirteen there are 70,227, minimum rank nine. This rules out the two tests.

For all larger m it suffices to merge some blocks of the signed-site mass. Keep p,q, the two common neighbors, the 12 other sites on each exclusive wing, the 20 remaining C sites and the 51 blind exterior sites. With φ(s,n) the least integer square sum at signed total s on n sites, this gives
~~~
2m²+(a+d)²+(b+d)²+2φ(3m−d,12)+φ(2m,20)+φ(7m−d,51).
~~~
Its integer minimum is 1166,1330 at m=15,16, already forcing at least 10,14 sevens. For m≥17 put x=d/m. The continuous bound divided by m² is
~~~
2 + (1+x)²/2 + (3−x)²/6 + 1/5 + (7−x)²/51
=77/15+(35/51)(x−1/5)².
~~~
Now 17m²−390m+1800>0 for all m≥17, proving the claim. For m≤10 the bound is immediate.

Summing over all 231 C-pairs with the established total participation 2n₂+6n₃≥2364+2n₀+2n₃ gives **E₇≥108+4(n₀+n₃)** actual marked pairs, and at least ⌈(108+4(n₀+n₃))/10⌉ distinct genuine 022 axes by the [inverse per axis](https://github.com/mxym/math/commit/52f17574883d306c7e174c577669c8db7e68d6a6). This improves 61 to 108 marks uniformly and 7 to 11 different axes uniformly, not to 108 disjoint sources or 108 axes.

Replay `python3 -IB mass.py` and `g++ -O2 -std=c++17 verify.cpp -o /tmp/pencil-rank && /tmp/pencil-rank | cmp - ranks.tsv`. The latter is a labeled arithmetic exhaustion of the two small matching cases only.
