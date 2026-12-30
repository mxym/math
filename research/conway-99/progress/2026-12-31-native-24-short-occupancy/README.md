# Every selection of 24 native Hoffman cocliques of centered span at most 16 has no binary six-word and at least 38 eight-words

Zhang, Yongxian

At station 7-rank 38 choose any 24 distinct original-native Hoffman 22-cocliques whose centered real span has dimension at most 16. Their binary indicator dependencies have **no word of weight six** and **at least 38 distinct words of weight eight**. No palette condition or assumption that the 24 exhaust the family is used.

As in the [25-label theorem](https://github.com/mxym/math/commit/1992ab38a3bc6f0ca3c2182de05f12dd33c577c7), the integer columns 9χ−2 reduce to the binary indicators, so their kernel has dimension at least eight. An odd word at binary rank at most 16 would permit at most 21 labels. The only possible nonzero weights are 6,8 and even weights at least 12; six-words are mutually disjoint, and each is disjoint from every eight-word (precise overlap exclusions in that reference).

Take an eight-dimensional subspace containing a selected six-word if one exists. Let h be the number of its six-words, so h≤4. With M=256 and A₈ the count of eight-words in the subspace, direct substitution of the allowed weights gives

    A₈ ≥ 3M/16 − 54/5 − 9h/4.

Indeed the coefficients on the first three binary Krawtchouk polynomials at length 24 are 83/1280, 1/64 and 3/1280. The sum of each such polynomial over a binary subspace is nonnegative by character orthogonality. The integer lower bounds for h=0..4 are 38,35,33,31,29. For h≥2 all the eight-words lie on at most twelve remaining labels. Different eights meet in at most four (intersection five would give a six-word meeting an eight, larger yields a short nonzero word). For m eight-words Cauchy on the coordinate multiplicities implies 64m²≤12(8m+4m(m−1)), hence m≤3. This rules out h≥2.

Suppose h=1. Shorten on the six positions of that word to a binary subspace B of length 18. It contains the zero word and all at least 35 eight-words, so its dimension is at least six. By the length-18 size bound 896/11 in the 25-label proof it has dimension exactly six. No exterior coordinate is identically zero on B: puncturing it would give 64 words on length 17, more than 2688/53. Both bounds are independently checked here with their exact polynomials.

Restriction to the six positions consequently has image of dimension two. It contains the all-one vector, so one of the other two patterns has weight t with 1≤t≤3. Each of its 64 extensions has total weight at least 12, because it is neither the selected six-word nor an eight disjoint from it. Their exterior parts form a translate v+B. Every exterior coordinate is balanced on this translate, and so their mean weight is nine. Their weights are at least 12−t≥9. Thus t=3, and all 64 exterior weights equal nine.

For each b∈B it follows that Σ_i (−1)^(v_i) (−1)^(b_i)=0 on the 18 exterior coordinates. Group terms by the coordinate functional b↦b_i. Distinct such characters on B are orthogonal, so each group has equally many plus and minus signs, in particular even cardinality. Partition every group into pairs. The entries of every b∈B are constant on each pair. Keeping one from each pair yields an injective length-nine code of 64 words with minimum distance at least four, since the nonzero original distances are at least eight. Its radius-one Hamming balls would occupy 640>512 points. This contradiction excludes h=1. Every six-word of the whole kernel could have been the selected one, and an arbitrary dimension-eight subspace now gives the asserted 38 eight-words.

Replay: `python3 -IBu verify.py`, standard library only. The proof refers only to binary indicator dependencies of these physical graph objects; it gives no construction of a hypothetical graph.
