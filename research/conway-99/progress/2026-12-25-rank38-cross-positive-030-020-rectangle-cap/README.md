# Across the entire graph a fixed real 030/020 switch rectangle has at most eight positive pairs

Zhang, Yongxian.

In a hypothetical strongly regular graph with parameters (99,14,1,2), suppose there is no actual signed-unit 024 or 026. Fix two actual unoriented signed-unit neutral differences f,h of norms 30 and 20, with disjoint supports. A realization consists of four actual 337 fields on one common positive nonedge P, the corners b,b+f,b+h,b+f+h after orientation. **Across the graph, the same two actual axes realize at most eight such rectangles.** A group of eight must have (t,e)=(0,12), (0,13) or (1,13), with t the number of linked pairs of positive nonedges and e the number of edges on either sign shore of f+h. The claim is rank-free. It does not identify different actual axes, prove the existence of an eight-group, or exclude the seven-color face itself. On that face, two different realizations of the same (P,f) with exchange fifteen yield this actual disjoint exchange-ten rectangle by [the three-realization theorem](https://github.com/mxym/math/commit/8fc5fd32fec30917ac6030ad5f3c096c6482a583).

Write A for adjacency, D=3I-A, and use 1_S for a set indicator. A genuine 337 b takes values +1 on the two positive points, -1 on 35 negatives and 0 elsewhere, with (A+4I)b=-6. In the absence of true unit026 both common neighbors of P={p,q} are negative. This is forced by the existing [fixed-pair transport](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-337-long-difference-packing/README.md); we use that result, not an assumption on the other negative sites. Each 12-point private wing contains eight negatives, and the far 71-point deck contains seventeen.

## A forced equitable 44-set

Put U=supp(f) union supp(h), size 50. Orient each difference and select the indicated unique starting corner. On U the corners have two minus signs and two zeros each; off U they agree. In particular their common negatives T number ten. Relative to the fixed f, each starting f-edge is specified off supp(f) by its ten variable tokens [as in the three-realization theorem]: on the private deck of each root j take the omitted common negatives (4-h_f(j) sites, where h_f(j) is the number of neighbors on either sign shore of f), and on the far deck take the included common negatives. Switching by h exchanges precisely ten tokens; all ten previous tokens are replaced by ten distinct new ones. Thus h_h(j)=4-h_f(j), and each root sees exactly eight sites of U. No hat belongs to U; the two root neighborhoods in U are disjoint. There are exactly four stationary negatives in each private wing: they are every one of its sites outside U. Together with the two hats they exhaust T. Hence P and the two actual axes specify all four fields uniquely.

The vector
```
  Q_P = D 1_P - (2b+f+h)
```
is an indicator, with support P, the eight private sites of T, and the 34 sites of U far from P. Indeed the common hats cancel and all other sites contribute zero. Since (A+4I)D=-2J, its neighbor equation is A Q_P=8·1-4Q_P. Its size is 44. Equivalently Q_P modulo two is 1_U+(I+A)1_P: it is the symmetric difference of U with the symmetric difference of the closed neighborhoods of the roots of P. In particular two different P sharing a root would have Q differences with squared norm 24 or 26: two adjacent closed neighborhoods have size-3 intersection, and nonadjacent ones have size-2 intersection. This difference is a genuine neutral signed-unit field, contradicting the assumed absences. So the positive pairs are disjoint.

A root x of a different pair cannot see exactly one member of P. Otherwise x lies in Q_P, with exactly four neighbors there. Among its eight U neighbors at most three are adjacent to either root of P (one common neighbor with the adjacent root, two with the other); at least five are in Q_P. It follows that distinct root pairs are mutually anticomplete or completely joined. Each pair can be completely joined to at most one other (its two common neighbors). For m rectangles let R be the 2m roots and t the number of these linked pairs of pairs (squares). There are 4t square sites of R with internal degree two, and 2m-4t isolated sites. Put O=V minus (U union R).

## True station profiles and distance sum

Every site x of U has total U-degree 4+2s, where s counts neighbors in the same sign shore of the signed-unit eigenfield f+h. Let e be the number of edges on either 25-site sign shore. The equal values of e on the shores follow by counting opposite edges from both sides. Thus sum_U s=4e and |E(U)|=100+4e. Every off-U site has 2s U neighbors with s in each shore. Every root has s=4.

Write r=|N(x) intersect R| at every site, and, on O, n=# complete root pairs among these neighbors. On U there is no complete pair; on R it can occur only at a square. On O one has n<=m-2t, since the two hats of each linked root pair are already the other roots of that square. If x sees just one member of a pair it is in its Q with four neighbors there, and at most three U neighbors of x can fail to lie there: 2s<=7. If x sees both members it is not in Q, and at most two U neighbors can fail to lie there, so 2s<=10. If it sees neither, at most four U neighbors can fail to lie there, and 2s<=12. Thus always s<=6 on O; for s>=4 one has r=2n, and for s=6 one has r=0. Also r-n<=m and 2s+r<=14. The only restrictions on U used in the checker are s=0..5 and r<=min(m,10-2s).

Let B=sum_P Q_P. Its exact values v on U,R,O are respectively m-r, 1, r-2n. For the sum of pairwise squared distances one has
```
    Delta = 36*binom(m,2)+8t + 4 sum_O n(r-n-1).                      (1)
```
Indeed each distance counts the odd-incidence sites of four closed neighborhoods. Inclusion-exclusion gives 60 minus twice the sum of their pair intersections, plus four times the triple sum minus eight times the fourfold intersection. With four anticomplete roots all pair intersections have size two, giving baseline 36. In a linked square the four edges give a subtraction of 8 from this baseline, and its four internal triple witnesses add 16, net +8. An exterior site with n complete and r-2n single groups contributes one triple weight per full/single group pair, and two after subtraction per pair of full groups. Points of U witness no triples from two groups. No roots outside a square witness such a triple internally. This proves (1).

Every centered Q_P-4/9 belongs to the -4 eigenspace and has square 220/9. Write M=(3I-A+J/9)/7 for orthogonal projection to that eigenspace (direct from A²=12I-A+2J). In units of 1/63 the Gram of M1_U,M1_R and their contacts with B-4m/9 are
```
  x=2050-72e,  y=-44m,  z=54m-72t+4m²,  L=742m, N=126m-56m².
```
For example there are 16m edges from R to U, B·1_U=34m and B·1_R=2m. In particular x>0 since L is nonzero, so e=0..28 exhausts the range. For m=8,9 all tested t,e have nonzero determinant xz-y² (checked explicitly). A negative determinant is impossible by Gram positivity. Otherwise projection onto the two-vector span gives
```
  Delta = 220m²/9 - ||B-4m/9||²
        <= 220m²/9 - (zL²-2yLN+xN²)/(63*(xz-y²)).                    (2)
```

## Exact finite proof and how to reproduce it

Represent all sites by their type (U / isolated R / square R / O), s, r and, in O, n. For each unknown nonnegative multiplicity use one column, whose last entry is beta=n(r-n-1) in O and zero elsewhere. In addition to the four set sizes, impose these exact physical rows; a sum without a subscript is over all sites, and a_U=4+2s on U, else 2s:
```
 sum_U s=4e;              sum_O s=250-4e-8m;
 sum_U r=16m;             sum_O r=12m-8t;
 sum s²=1150-18e;         sum binom(r,2)=2binom(2m,2)-4t;
 sum a_U r=184m;          sum_O n=2(m-2t);
 sum v r=2m(8m-4);        sum v²+4 sum beta=44m²-36binom(m,2)-8t;
 sum v a_U+4 sum_U v=400m.
```
The s rows count U contacts, and the quadratic row follows by expanding ||A1_U||² via A². The r rows count contacts and physical pair codegrees; (A1_U)·(A1_R)=184m also follows from A². Unlinked root pairs each have exactly two common neighbors in O. The v rows are, respectively, (AB)·1_R, ||B||²=44m²-Delta, and (AB)·1_U using AB=8m-4B. The upper integer bound for sum beta follows from (1) and (2). The script never takes a fractional LP solution as evidence of existence or a floating failure as evidence of exclusion.

Run `python3 -B verify.py` (standard library only). It recomputes the rational projection and all integral columns. For every priced stratum, the supplied integer linear combination is nonnegative on every column and negative on the target, with nonnegative coefficient on the last upper-bound row (equivalently, on its positive slack column). In all there are 135 strictly priced strata and 21,995 checked site types. At m=9 all strata fail; any larger collection has a nine-subcollection. At m=8 exactly the three listed strata are not excluded by these certificates.
