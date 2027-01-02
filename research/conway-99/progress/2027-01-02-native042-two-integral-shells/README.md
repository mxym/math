# Counting all Hoffman sets and signed 020 axes excludes two native 042 endpoints

**Zhang, Yongxian.** At station rank 38, exclude ordinary 016 and genuine 024, 026, 121 and 230. Then F=1 forces N≥748; F=0 forces N≥749. N and F are respectively the graph-wide unoriented genuine 018 and Fano counts. Thus L+226, which has F≤1, requires **N≥748**. No assumption on 228 and no assumption on the native 123 or native Hoffman count are necessary; this is not a contradiction of L+226.

For these two boundary checks T=H=0 follows from the [native 123 slope](../2027-01-02-native042-native123-slopes/) and the H>0 bound in the [general all-mate ledger](../2027-01-02-original137-all-mate-general/). At F=0,N=748 the latter already handles both nonzero populations. All smaller endpoints were excluded by the [746 integral check](../2027-01-02-native042-746-integral/) or the [one-sided 042 price](../2027-01-02-native042-one-sided/).

For each graph let x=(F,N,U,Δ,I,Q,K), in the notation of the 746 check. All seven coordinates are integers. In addition the *graph-wide* raw G222 is an integer (it counts all charge-two, cost-22 fields, hence indicators of Hoffman sets with the negative sign). It is not H, the number in the native class. The *graph-wide* G020/2 is an integer: sign change pairs each nonzero charge-zero field of squared norm 20 with its distinct negative. This argument does not assume the putative graph has exactly one shell orbit, nor identify a shell count with a normalized atom coordinate.

First impose the three previously verified affine bounds for U and Δ and the published four-loss joint constraints on K. The fresh facets in prices.json are six inequalities of the form a·x≤b, together with two-sided affine bounds on the two graph-wide integral counts. Each verifies as a sum of nonnegative multiples of actual inequality rows and signed multiples of actual equality rows of the original 221-coordinate atlas. For each x we intersect the corresponding closed intervals with the integers, by exact signed ceiling and floor:
~~~
 F,N     (U,Δ,I,Q) cells   with individual K    after six facets    after interval checks
 0,748           3                   8                   0                    0
 1,747         146                 865                  19                    0
~~~
The earlier 746 certificate and the new twelve certificates are used independently on the original vector; their shared terms are not treated as physically disjoint payments. No new three-missing-pair lemma or improved global grid cap is used by any of these twelve identities. The zero counts concern whole integer bins, not a numerical solver status.

Run `python3 -IB verify.py /path/to/rank38-four-families.zip`. Optional arguments specify in order the 746 package, the one-sided 042 package, the signed-double 137 package and the all-mate four-loss package. The program pins the 746 replay, expands its pinned upstream rows, checks all twelve original-coordinate identities, and independently re-enumerates the complete boundary domains. Only the Python standard library is required.

