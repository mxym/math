# Any twelve positive sites determine a genuine 026

Zhang, Yongxian

At **all ranks and with any palette**, a given twelve-set lies in the positive shore of at most one oriented genuine 026. This is one point stronger than [whole-shore uniqueness](https://github.com/mxym/math/commit/fc17d103a9d49d550dd0be11c2bf7014018e768c). By negation the same holds for negative sites. The 2T oriented 13-shores therefore form a constant-weight binary code of size 2T, with pairwise intersection at most 11 and distance at least four. They mark exactly 26T distinct physical twelve-sets. For the second rank-38 entrance, B=G337≤5000 gives T≥84,912, hence at least **2,207,712 such sets**. The threshold need not exclude a graph.

Suppose y,z are distinct genuine neutral signed-unit 026 fields with twelve common positive sites Q. Each has thirteen of each sign. Their full positive shores cannot agree by the linked theorem, so each has exactly one private positive. Put c=(y+z)/2, f=y−z, and r=||f||²/2=26−y·z, a positive integer. All coordinates of c lie in {−1,−1/2,0,1/2,1}, and ||c||²=26−r/2.

**A strict midpoint bound.** Let P=(3I−A+J/9)/7 be the real orthogonal projector to the −4 eigenspace. For e internal edges of Q, projection onto the single vector P1_Q gives ||c||²≥1008/(52−2e), using c·1_Q=12. In particular for e≥1, r≤11. For e=0, the projected component on that vector is the vector c0=(3I−A+J/9)1_Q/(13/3), of squared norm 252/13. On Q it is 1, and off Q equals (4−3t)/13, t the number of neighbors in Q. Thus r≤13. If r=13 then ||c−c0||²=3/26. At *each* of the 87 exterior sites and for each possible integer t=0,...,12, the five allowed midpoint values have distance at least 1/13 from (4−3t)/13. This alone needs squared norm at least 87/169>3/26. Hence always **r≤12**. A coordinate of absolute size two in f would, after choosing the sign, give a charge-one field d_x−f of squared norm 23+2r−28≤19, below the charge-one minimum 21. Here d_x=(3I−A)e_x. Thus f is signed unit. Its two shores have s=r sites each, with s≥7 by the neutral minimum.

**Paying for the two private positives.** Use the notation and height moments of the linked whole-shore proof: K=supp f, e_f the equal internal edge count on either shore, w_f the total number of internal wedges over both shores. Off K, h counts neighbors on each f-shore and H0+X=s²−19s+99−5e_f−w_f, with H0 the blind count and X=Σ_(h≥3)binom(h−1,2).

The two private positives give a two-point set E⊂K, one site in each f-shore. At E the midpoint c=1/2, at all other K sites c=−1/2. Outside K it is +1 on Q and −1 on the common negatives W, whose number is 14−s. Let d(x) denote same-shore degree inside K. Since c is neutral, at x∈K subtraction of its K-neighbor sum from −4c(x) gives
```
|Γ(x)∩Q|−|Γ(x)∩W|=4+d(x)−|Γ(x)∩E|−4[x∈E].
```
Summing over all of K and dividing by two gives Σ_Q h−Σ_W h=4s+2e_f−8−Σ_E d. Here each E-site has 4+2d neighbors in K. Combining with Σ_Q h≤24+X and Σ_W h≥14−s−H0 yields
```
7e_f+w_f ≤ (s−11)²−4 + Σ_E d,    hence 5e_f+w_f ≤ (s−11)²−4.
```
The last step uses that the sole E-site on each shore has degree at most the number e_f of edges there.

For s=10,11,12 the right side is negative. At s=7 the Fano has height≤1; yet the equation requires Σ_Q h≥20 because e_f=0. At s=8 the ordinary 016 has height at most two and only eight height-two stations, so Σ_Q h≤20<24, again impossible (its shores are independent).

At s=9 the inequality forces e_f=w_f=0 and equality throughout. In particular Q consists entirely of height≥2 stations, all stations of height≥3 belong to Q and have height exactly three (since binom(h−1,2)>h−2 above three), and all blind stations lie in W. For the independent 9+9 nucleus put v=number of height-three stations. From Σh=90 and Σbinom(h,2)=18 one gets H0=9−v, H2=18−3v. But |W|=5 requires v≥4; at most 18−2v≤10 exterior stations then have height ≥2, insufficient for Q. This exhausts every s and proves uniqueness without assuming that genuine 018s elsewhere are absent.

Run `python3 -IBu verify.py`; exact arithmetic only.
