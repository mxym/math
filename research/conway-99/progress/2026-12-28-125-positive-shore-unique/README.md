# Seven positive vertices uniquely determine a genuine 125; no rank or palette assumptions

Zhang, Yongxian

In any SRG(99,14,1,2), two genuine charge-one norm-25 fields with the same positive shore are equal. This includes an independent positive shore. The same holds for the norm-21 and norm-23 charge-one unit fields on five and six positives. No hypothesis on the graph's rank, symmetries, Fanos, 016s, 018s, 026s, or 230s is used. In particular, counts of genuine 125s in either live fourth support are counts of distinct seven-subsets, with no multiplicity at fixed positive labels. This does not assert every seven-subset works, and does not bound the number sharing just one vertex or six vertices.

A true charge-one field is a signed-unit vector Y=1_P-1_N satisfying AY=-4Y-2·1. Write p=|P|, n=|N|=p+11, so p=5,6,7 gives respectively the three norms. A vertex in P has 6 plus its number of positive neighbors as its number of negative neighbors; a vertex of N has 2 plus its number of negative neighbors as its number of positive neighbors. Thus if the respective internal edge counts are a,b, counting P--N edges gives b=a+3p-n=a+2p-11.

**Few zero sites can switch.** Put W_S=sum_{v in S} binom(deg_S(v),2). For a Y-zero station v let h(v)=deg_P(v). Count witnesses to pairs of distinct positive stations. The total is 2 binom(p,2)-a, since adjacent pairs have one common neighbor and nonadjacent pairs two. The contributions on P and on N are W_P and sum_N binom(2+deg_N(v),2)=n+4b+W_N. Hence
           sum_{v outside P,N} binom(h(v),2)=p(p-1)-a-n-4b-W_P-W_N.
Suppose another genuine field on the same P has negatives N'. Its newly negative sites in N' minus N each have at least two P-neighbors. Write k=|N' minus N|=|N minus N'|. For p=7 this gives k<=12-5a-W_P-W_N<=12. For p=6 the bound is 9-5a-W_P-W_N<=9; for p=5 it is at most 4 already from p(p-1)-n since a,b>=0.

**Neutral shore collision inequality.** For k>0 let B=N' minus N, C=N minus N', and U=N intersect N', of size n-k. Their difference has opposite k-point shores B,C and obeys the neutral equation Af=-4f. At a C vertex the number of B neighbors is 4+deg_C; the equation on B is symmetric. Consequently both shores have the same internal edge count e. Every outsider has the same number t of neighbors in each shore. Counting edges from C gives
            sum_outside t = 10k-4e.
Count common-neighbor witnesses of unordered C-pairs. Of the total k(k-1)-e, the contributions within C and B are W_C and sum_B binom(4+deg_B,2)=6k+8e+W_B, respectively. Therefore
            sum_outside binom(t,2)= k(k-7)-9e-W_B-W_C.
In particular k>=7. If k=7, e=0 and the outside sum is zero, so every outside positive sees at most one C. But the seven C vertices are negative in Y and require at least fourteen incidences to the p<=7 positive stations. Thus k=7 is impossible too. We did not need a separate minimum-distance or Fano classification for this step.

Use the nonnegative integer function phi(t)=(t-1)(t-2)/2 even at t=0 (where it is one). Since there are 99-2k outside stations, the last two equations give the exact joint moment
             sum_outside phi(t)=k²-19k+99-5e-W_B-W_C.
At the p positive vertices use phi(t)>=t-2, and at the n-k common negatives use phi(t)>=1-t. These hold for every nonnegative integer (the respective differences are (t-2)(t-3)/2 and t(t-1)/2). The other contributions are nonnegative. The C-negative row in Y gives
             sum_{P} t = 2k + 2e + sum_{U} t:
indeed its degree inside the old negative set counts neighbors in C and U only. Hence
             sum_outside phi(t)>= 2k+2e-2p + n-k = k+n-2p+2e.
Combining yields the necessary condition for two different fields:
             (k-10)² >= 1+n-2p + 7e + W_B+W_C.
For p=7,n=18 the constant is 5, whereas 8<=k<=12 gives (k-10)²<=4. For p=6,n=17 the constant is 6 and the remaining k=8,9 again fail. For p=5 no k>=8 is available. This proves all three positive-shore uniqueness statements.

The single-field positive-pair count is consistent with the [existing 125 zero-neighbor conservation law](../2026-12-27-125-zero-centre-graph/); what is needed in addition is the second-moment bound on the *difference* of two fields, using both the common positives and the common negatives in the same physical graph. Run python3 -IB verify.py for the exact arithmetic and integer cases. The proof itself is independent of a dataset or LP.
