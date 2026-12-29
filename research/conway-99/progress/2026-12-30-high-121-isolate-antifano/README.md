# A Fano difference cannot join different 121 root edges sharing three positives

Zhang, Yongxian

In a putative SRG(99,14,1,2), let Y,Z be distinct genuine charge-one cost-21 fields whose unique positive edges are different. If they share at least three positive sites then **Y−Z is not a true Fano field**. This local assertion is rank-free and palette-free. The application below gives at least 38 pairs of actual high fields sharing an exterior isolated positive in the native J=1 first-branch layer, with no field reused and with none of the differences Fano. These need not give 38 distinct differences.

## Local proof

A genuine 121 has five positive and sixteen negative stations, and its positive shore has exactly one edge. Every negative station has precisely two positive neighbors. These are the usual [field and root-edge conditions](../2026-12-30-hoffman-high-121-triple/README.md). A Fano field has seven sites on each of two independent shores, each incident with four sites of the other; two same-shore sites have exactly two common neighbors on the other shore (the complement Fano design). Consequently an exterior site has at most one neighbor on each shore, by the graph common-neighbor count μ=2. Any choice of two sites on each shore spans a cross-edge: two sites on one shore have just one common nonneighbor on the other, since 7−(4+4−2)=1.

Suppose F=Y−Z is Fano and put s=5−|Y⁺∩Z⁺|≤2. All s Y-exclusive positives lie on F⁺, and the s Z-exclusive positives lie on F⁻. The other 7−s sites on F⁻ are Y-negative (F has no doubles). They need exactly 2(7−s) incidences from Y-positives. The s exclusives contribute at most 4s; the remaining 5−s common positives are outside F and contribute at most one each. Thus 2(7−s)≤4s+5−s, which forces s=2.

Now the two Y-exclusive positives and the two Z-exclusive positives span at least one cross-edge. It goes to a Z-exclusive positive, not a Y-negative, so the Y-exclusive positives contribute at most 7 of the required 10 incidences. The positive edge of Z cannot have both endpoints exclusive (F⁻ is independent), or both common (it would be the positive edge of Y). Hence one common positive has its sole possible F⁻ neighbor used by a Z-exclusive positive. The three common positives can cover at most two of the required incidences. The strict inequality 7+2<10 concludes the proof. This argument does not exclude two owners with the same positive edge.

## Native first-branch application

Use the [published native dichotomy](../2026-12-30-first-native-hoffman-dichotomy/README.md) and [unmarked-triple uniqueness](../2026-12-30-hoffman-high-121-triple/README.md) on their stated face (rank 38, J=1, ordinary 016 and genuine 020,024,026,226 absent). There is a Hoffman 22-coclique C and a family of at least 153 genuine high crossing 121s on **distinct** physical edges. Each has three positives on C, its crossing main endpoint plus two isolated positives, and two exterior positives, the other endpoint and a unique isolate z. Write T for the three C sites.

Suppose two of these high fields share their exterior isolate z and differ by Fano. Their C-triples are distinct. Each Fano shore contains exactly 3−|T∩T′| sites of C, which must be ≤1: C is independent and two plus with two minus cannot be independent. Thus |T∩T′|=2. Together with z, they already have three common positives, contradicting the local theorem.

At each of the 77 exterior sites pair fields with that isolate until at most one remains. Over all sites at least ceil((153−77)/2)=38 pairs are obtained. Every member belongs to only one site and at most one pair. No bound on the maximum number of fields with a given z is assumed. This is not an exclusion of J=1, nor a lower bound for the number of different physical axes.

Run `python3 -IB verify.py`. It reconstructs the Fano complement design from the 7 nonzero binary triples, checks all shore pairs and all 2+2 selections, checks the integer bounds and the matching count.
