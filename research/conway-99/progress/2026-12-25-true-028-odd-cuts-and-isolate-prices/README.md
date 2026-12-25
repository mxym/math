# Every odd balanced cut on a true 028 has an additional physical edge

Zhang, Yongxian

Let f=1_S−1_T be **any** signed-unit 028 in a Conway 99 candidate, so Af=−4f and each shore has fourteen stations. No rank, absent class or 337 exchange is needed for the cut theorem. Pick arbitrary equally large subsets X⊆S and Y⊆T, of odd size n. Write e_X,e_Y for their numbers of internal edges and C for the edges from X to Y. Then

    C ≥ e_X + e_Y + 2 − (6n − n² + 1)/2.

In particular, **any two seven-subsets have at least 5+e_X+e_Y edges between them**. Two three-point paths on opposite shores must be joined by an edge. Two seven-point isolate sets cannot have only four cross edges, at any rank and not merely for native axes. These are physical cut conditions, not a claim that a surviving cut extends to a candidate graph.

## Odd cut proof

With D=3I−A and u=1_X−1_Y, we have D²=7D+2J, Du·f=14n, and (Du)²=14(3n−e_X−e_Y+C). The two actual neutral fields

    z_k=Du−k f,   k=(n−1)/2 or (n+1)/2

have equal squared norm 14[(6n−n²+1)/2−e_X−e_Y+C], and their difference is the **signed-unit** f, in one orientation. Equal cost zero would make both vanish, impossible. Cost fourteen for both would make them genuine Fanos by the [short-shell classification](../../unpublished-neighbor-sieve/short-shell-moments.md). Their scalar product would be zero. On the support of f two signed-unit entries differing by ±1 cannot both be nonzero; off that support they agree, so the full scalar product is exactly the number of common nonzeros there. Consequently the two Fano supports would be disjoint, contradicting the [all-rank physical Fano-intersection theorem](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). This rules out the entire first two norm levels, giving the stated inequality. The constants added to e_X+e_Y for n=1,3,5,7,9,11,13 are respectively −1,−3,−1,5,15,29,47.

## Isolate inventory at four-edge terminal exchanges

In the [four possible four-edge shore shapes](https://github.com/mxym/math/commit/785f0c9e02391ab2ad8f50b850730a2b52b392f7), take the full isolate sets and orient f so that a=|X|≥b=|Y|. The following formulas actually only need X,Y independent on their respective shores. Set E=C. For the stated integer k, z=Du−k f now has mass −11(a−b), belongs to the usual integral stationary field space, has original residue −k times the residue of f (subtract the charges' constant part), and satisfies

    z²=21(a+b)+2(a−b)²+14E−14k(a+b)+28k²,
    z·f=7(a+b)−28k.

For any fixed f the choice of full isolate sets gives a single unoriented input, with the indicated orientation. The middle entries below describe what that input must pay, not independent choices for each realized exchange.

|isolate counts (a,b)|k|squared cost|consequences at low E|
|---|---:|---:|---|
|6,6|3|14E|E=0 forces f native, E=1 pays a true Fano and is impossible for native f.|
|7,6|3|14E−19|E≥3 unconditionally, improving the former bound 2. At E=3 a native f pays a true nonstation native 123 or the actual larger-shore isolate star below.|
|8,6|3,4|14E−34|E≥5: at E=4 the charge −2 fields of cost 22 would both be negative indicators, whereas z3 on X has nonnegative entries summing 4.|
|7,7|3,4|14(E−3)|E≥5 unconditionally (odd-cut theorem), improving 4.|
|8,7|4|14E−75|E≥7. At E=7 a native f forces a nonstation signed-unit native 123, **never a station**.|
|8,8|4|14(E−8)|E≥8. At E=8 the isolate cross graph is a perfect matching and f is native. E=9 pays a true Fano and is impossible for a native f.|

For the two equal-size zero endpoints z=0 and k is invertible mod seven. A nonzero native neutral field has norm at least 28, so no native zero-residue 014 is spent. In (8,8) at E=8, z|_X=d_Y−1 hence every isolate has degree one across and likewise on Y. For the two unequal count-one rows the minimum charge-one squared cost is 21. At cost 23 an original-native field of mass −11 is either an actual station d_i=D1_i or a true nonstation signed-unit 123; this uses the [native 123/028 classification](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) or its elementary shift proof in the [native endpoint transfer](../2026-12-25-rank38-026-endpoint-236/). In the designated seven-family face there is at most one such nonstation native 123 (with this sign), but we do not assume that different f cannot pay the same 123.

For clarity about this last native classification: d_i²=23. For a native field z of mass −11, z·d_i=7z_i+2. A positive double gives z−d_i native neutral of cost 14, impossible. A positive triple gives z=d_i; anything larger violates positivity. A negative double gives z+d_i cost 22 and mass −22, so a negative indicator; but at i its value is +1. More negative entries yield cost below 22. This proves the assertion without a classification of general nonnative 123s.

## Station versus nonstation in the two mixed corner rows

On S-isolates z=3−k+d_Y, T-isolates z=k−3−d_X. On S-nonisolates z=−k+d_Y, on T-nonisolates z=k−d_X, since an isolate has no neighbor anywhere on its own shore.

At (7,6), E=3, if z=d_i, then z·f=7 forces i∈S. The S-isolate entries are nonnegative with sum three. A station's only positive coordinate is its positive triple, hence i is the unique isolate seeing three T-isolates, and the cross edges form exactly that three-star. Conversely no star by itself proves z=d_i. In the station case removing i from X gives a twelve-point independent set X'∪Y, six per shore, with D(1_X'−1_Y)=3f.

At (8,7), E=7, suppose z=d_i. Its f-product −7 places i on T, but a T-isolate has z=1−d_X≤1, so i is one of the seven T-nonisolates. T-isolates must all have d_X≥1 and hence exactly one, because E=7. On T-nonisolates we need d_X(i)=1, and d_X(v)≥4 at each v≠i. The total equals 4|X|−E=25 because every S-isolate has exactly four neighbors on T. All six other T-nonisolates therefore have d_X=4 and z=0, although i, being nonisolated on T, has at least one such neighbor, where the station d_i equals −1. This contradiction excludes the station. In the seven-family case with no nonstation native 123, this whole **native** E=7 corner is thus absent. It does not exclude its nonnative counterpart.

Run `python3 -B verify.py` for the exact arithmetic of all seven odd sizes, all six isolate rows and their terminal cases.
