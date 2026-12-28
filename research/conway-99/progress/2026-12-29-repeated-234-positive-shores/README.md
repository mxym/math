# A repeated high-cap 234 positive shore pays one ordinary 016 and one true 226, injectively

Zhang, Yongxian

This holds in every rank and palette. A genuine charge-two cost-34 field Z has six positive points P and 28 negatives N. Apply it to the actual opposite-capped isolated-edge count R in [the low-337 tariff](https://github.com/mxym/math/commit/4435a373446660f907fae44576a603251b3c3da7). A six-shore supporting two or more payments on one field must induce 2K2+2I or 3K2. We prove:

* On any fixed actual 3K2 six-shore, at most **one** genuine 234 exists.
* On any fixed 2K2+2I six-shore, there are at most **two**. Two give a well-defined unoriented ordinary 016 f and a genuine 226 U whose two positives are the two isolates of P.
* The assignment from repeated six-shores to actual pairs (f,U) is **injective**. This is not just uniqueness conditional on the marked six-shore.

For clarity let K2, K3 count distinct physical six-shores of the two indicated types supporting a genuine 234 (they can instead be replaced by any proved upper bounds); let G count *all* genuine 234 fields, L the number of repeated 2K2+2I six-shores. Then
```
R ≤ G + K2 + 2K3 + L,
L ≤ min(K2, number of genuine pairs (f,U) satisfying the conditions below) ≤ min(K2,D·G226).
```
Every field contributes at most one before this surcharge, except that in the 2K2 type each field can add one, and in the 3K2 type the single field can add two. This refines the earlier R≤3G whenever the new physical inventories are sufficiently small. It does not assert a numerical global cap on K2 or K3 or that the remaining rank-38 entrance is excluded.

**Moments and a reference shore.** Write e=2 or 3 for the number of internal edges in P; all are isolated. For x outside P put t(x)=|Γ(x)∩P| and H={x outside P:t(x)≥2}, fixed independently of N. Write O for the 65 zero sites of Z in this paragraph only. Since AZ=−4Z−4·1, we have Σ_N t=48+2e and Σ_O t=36−4e. The squared norm of A1_P is 12·6−2e+2·6²; on P the internal degrees have squared sum 2e. Thus Σ_out t²=144−4e and exactly
```
Σ_N (t−1)(t−2)/2 + Σ_O t(t−1)/2 = 10−3e.
```
All summands are nonnegative, including the value 1 for a negative with t=0. Put n0=# negatives with t=0. The identity 2·28−Σ_N t=8−2e shows
```
|N △ H| = (8−2e) − n0 + Σ_{N,t≥3}(t−2) + #{O,t≥2}
        ≤ 18−5e−2n0.
```
For e=3 this is at most 3; two fields would have neutral squared distance |N△N′|≤6, below the nonzero minimum 14. For e=2 the distance is ≤16−2(n0+n0′), even, so a nonzero difference is a unit Fano (14) or an ordinary 016 (16). The difference already has only unit entries because both fields have the same P.

The Fano case cannot occur: every point outside its 7+7 support touches at most one vertex of either sign (applying A²=12I−A+2J to its independent positive shore, the exterior first and second moments both equal 70). Thus the six points of P have at most 12 incidences into the support of this difference. But distance 14 forces n0+n0′≤1, so at least 13 of its support sites have a neighbor in P, impossible. Consequently each distinct pair is at distance 16. Three such fields would give two distinct ordinary differences based at the first, with scalar product (16+16−16)/2=8; they are not opposite because the third side has norm 16. This exceeds [the absolute-product bound 4](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d).

**The genuine two-positive axis.** In the double case both errors N△H and N′△H have size exactly 8, are disjoint, and n0=n0′=0. The inequality leading to that bound must be equality: neither N has t≥4 and neither zero set has t≥3. Thus the common negatives have t=2 or 3, common zeros t≤1, and each site of the ordinary difference f=Z−Z′ has t=1 or 2. Put
```
U=D_P−Z−Z′,  D_P=(3I−A)1_P.
```
On P this equals one at the two isolates a,b and zero at the four matched sites. On the common negative / common zero / varying sites it is respectively 2−t / −t / 1−t. Hence it is signed unit with exactly those two positives. It has charge two (6−2−2), hence 24 negatives and squared norm 26. It is perpendicular to f since D_P·f=7Σ_P f=0 and Z,Z′ have equal norm. Reversing the sign of f changes neither U nor the unordered pair.

**Two repeats cannot use the same (f,U).** Fix these physical fields. The isolates a,b are recovered from U. If two different shores pay them, let Q,Q′ be their four matched sites (each 2K2). Take the same sign of f in each inversion. The formulas 2Z=D_{a,b}+D_Q−U+f show that D_Q−D_Q′ is even in every coordinate. The binary support S=Q△Q′ therefore satisfies A1_S≡1_S mod 2. If s=|S|≤8, its internal degrees d are positive odd, and the numbers h of neighbors in S outside S are even. Counting common-neighbor pairs gives
```
Σ_out binom(h,2) + Σ_in binom(d,2) = s(s−1)−e(S).
```
Since binom(h,2)≥h/2 and Σ_out h=14s−2e(S), we obtain s(s−8)≥Σ_in binom(d,2). A nonempty such S must thus have s=8, induce a matching, and have h=0 or 2 at every exterior site. Hence Q,Q′ are disjoint and anticomplete.

Let O now be the sites of odd D_Q. These are outside S and see exactly one site of each Q and Q′. There are 32: outside Q there are 52 incidences into Q, and exactly 10 double sites, by summing common-neighbor counts over its six pairs; no triple is possible by the preceding result (the four points of Q′ are blind). Put X=d_a+d_b−U. The roots a,b are nonadjacent, so ||X||²=50+26−44=32, X·f=0; ||X±f||²=48. Both X±f are odd precisely on O, by the marked inverse. They are +2 at a,b outside O. Therefore for *each* sign only 48−32−8=8 squared units remain available for even nonzero entries outside O and away from a,b. At each ordinary support site outside O, the two even entries differ by 2, consuming at least 4 squared units across the two signs. No support site is a or b. At most four of the 16 ordinary sites are outside O.

**The terminal blind count.** For the ordinary f call its two signs P_f,N_f. Each has eight points, independent, with four opposite-shore neighbors per site. For every f-zero v, the number m(v) of positive f-neighbors equals its number of negative f-neighbors. Write B0,H2 for its height-zero and height-two sites. By the [ordinary external footprint theorem](https://github.com/mxym/math/commit/15f0bc9b01b46e2d40b339f8d3bd6207000a6563), m=0,1,2. The external first and squared moments are 80 and 96 from A², giving exactly 11/64/8 sites respectively. For a zero site v, the sum of neighbor heights *restricted to f-zeros* is 16−5m(v): its full sum of neighbor counts into P_f is 16−m(v) by A²1_Pf, of which 4m(v) is contributed by its f-negative neighbors. It has 14−2m(v) zero neighbors. Subtraction yields
```
d_B0(v)=d_H2(v)+3m(v)−2.
```

Every vertex of S is an f-zero. In each Q, the sum of its four heights equals the number of ordinary positives in O, since each such site hits Q once and every ordinary site not in O misses Q: it could not be a double into Q, because then its D_Q=−2 and D_Q′=0; both charge-two fields at that site would be −1 on the Q pair and 0 on the Q′ pair, leaving no space for the prescribed nonzero f. Explicitly, the two orientations have values 0 or −1 outside their positive shores, and a decrease by one from Q′ to Q forces both to be −1, respectively both 0. The same equality holds on the ordinary negative shore. Thus O contains n ordinary sites of each sign, with 2n≥12. Each Q of four stations must contain ≥n−4 height-two vertices, as other heights are at most one.

Count incidences from S into the 11 blind sites. Since S is a matching, every selected height-two site has its S-mate contributing one to Σ_S d_H2. Altogether
```
Σ_{v∈S} d_B0(v) ≥ 2(n−4)+3(2n)−16 = 8n−24 ≥24.
```
On the other side every blind point sees at most two sites of S (only one if it belongs to S), giving ≤22. This contradiction proves the injection. No special finite rank is needed.

Run `python3 -IBu verify.py` for the exact integer moment-profile, binary-support and terminal-height checks. The inference uses the physical estimates above, not a claim that any enumerated moment profile is realizable.
