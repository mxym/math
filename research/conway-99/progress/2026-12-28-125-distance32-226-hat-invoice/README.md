# Double-keyed genuine 125s at squared distance 32: a real 226 two-hat invoice

Zhang, Yongxian

At any rank let C32 be the number of *actual unordered pairs* of genuine 125 fields whose squared difference is 32 and that agree at two different literal good keys. Let H_i count the genuine charge-two cost-26 fields whose two positive stations have precisely i zero-valued common neighbours (hats). Then
```
 C32 <= 900 H1 + 2310 H2 <= 1155 Z,        Z=H1+2H2.
```
Unlike a bound on directions, this includes the multiplicity of 125 decompositions of the same physical difference. No realization or entire branch closure is claimed. The [previous 34 invoice](https://github.com/mxym/math/commit/e6e913b530ef4c596c4d5cc3a52696388f326762) combines with it to give
```
 P(40)+P(30)+Q + 4212 G228 - 3222 E020_or + 1155 Z
     >= 7 A125 - 2 E125 - J125 - 88704.
```
Here P(t) counts all actual 125 pairs with squared distance at most t, Q counts actual pairs whose difference is a unit 016/018/020, and E020_or counts actual oriented edged 020s. Even without replacing P,Q by an independent inventory this is a necessary global real-pair price. If 226 and 228 are both absent there is no endpoint surcharge.

## Invert directions into real 226s

Use the notation of the [all-rank 34 proof](https://github.com/mxym/math/commit/a574b808f90ccac4157c49f6fbde5ec5cb2ae986). For the neutral f=Y−U write t for its total positive mass, and a,b for the respective numbers of positive/negative doubles. Two keys give t<=13. The same short integer two-shore codegree check in verify.py leaves just (t,a,b)=(12,2,2),(13,2,1) after orienting a>=b, at square 32. If x,y are its two positive doubles, W=d_x+d_y−f has charge two and norm 12 or 26 according as they are adjacent or not. The former is below the charge-two floor 22. Every cost-26 charge-two field is unit: subtract a station at a positive double to get cost at most 13<21 in charge one, or add a station at a negative double to get cost at most 29<33 in charge three. Thus W is genuine 226; its only two positives are x,y, since at these it takes +1 and its coordinate sum is −22.

In fact *every* genuine 226 has nonadjacent positives: if adjacent, D_xy−W (D_xy=d_x+d_y) is a charge-zero cost-18 unit field with a positive edge, contradicting the [rank-free nine-shore independence theorem](../../short-support-packing/README.md). Each common neighbour of x,y is therefore a physical hat with W value −1 or 0. As f=D_xy−W, precisely its negative doubles are these zero hats (off x,y no other site can have f=−2). The one-hat direction recovers its unique W from its uniquely determined positive-double shore. A two-hat line pays two distinct W's, one for each orientation, with disjoint positive pairs. Each W supplies at most one line, since its own positive pair recovers f. Thus there are at most H1 one-hat and H2/2 two-hat lines. This does not count the 125 mothers yet.

## How many possible centres are blind to an axis?

Write f=m−n for its unsigned positive/negative masses, h_+=Am, h_-=An. Outside the support these agree at h. A²=12I−A+2J. Any good key centre of a pair is blind: its value and all values in its neighbourhood agree between Y,U. Units at common positive centres are not required to agree for other decompositions of the *same* f.

**Two hats.** The two doubles on each sign form a square. No singleton sees a like-signed double (W would take −2, and use the reverse W as well). All eight opposite singles see a positive double: else W would gain a third positive; none sees two because both hats are already doubles. At each positive double the opposite load is eight (since there is no like-signed neighbour), so it has four opposite single neighbours and eight exterior neighbours. Its total neighbour positive load is 12*2+2*12=48. Its two negative double neighbours contribute 16, its four negative single neighbours contribute at least 16 (exactly 16 plus their own internal degrees), and the eight exterior neighbours at least 16. Thus every latter vertex has h=2, every adjacent singleton has same-sign degree zero. Reversing signs shows both singleton shores independent. On all 99 sites the sum of binom(h_+,2) is (12*16+2*12^2-14*12)/2=156. Subtract the two opposite doubles and eight opposite singles to get exterior sum 52; the exterior sum of h is 14*12-48=120 and the exterior size 79. Consequently
```
  b + sum_(exterior h>=3) binom(h−1,2) = 79−120+52 = 11.
```
Here and below b in a moment formula denotes the blind-site count, not the number of doubles.

**One hat.** Let c be the negative double, v the other hat, a negative singleton. Every negative singleton touches at least one of x,y, or else W would have a third positive. Only v touches both. Positive doubles cannot touch a positive singleton (W unit). Thus each x,y sees c, six negative singletons, seven exterior vertices. Let e_+,e_- be the numbers of edges inside their respective singleton shores, and let r be the number of negative singles adjacent to c. Since positive and negative squared masses are 17 and 15, subtracting m·Af from the corresponding equation for n gives the weighted-edge identity e_-+2r=e_++4. The hats c,v are nonadjacent (otherwise the edge cv would have two common neighbours). With d_i the internal negative-singleton degrees, the two positive doubles each have neighbour positive load 12*2+2*13=50. Subtract the contribution 8+r of c, the six opposite singles of respective loads 4+d_i+2[i~c], and twice the seven external neighbours' baseline h>=2. Adding the two residuals gives
```
 sum_(x,y exterior neighbours) (h−2)
  =8−4r−2e_-−d_v = −2e_+−d_v.
```
Hence e_+=d_v=0 and all exterior neighbours of x,y have h=2. The negative double c sees x,y, exactly 4+r positive singles, r negative singles and 8−2r exterior sites. At c the sum of the negative loads of all neighbours is 50−r. The first two groups supply 16+4(4+r), the negative singles at least 2r, and the exterior sites at least 2(8−2r). Hence 50−r>=48+2r, forcing r=0, e_-=4. The excess h−2 on the eight exterior neighbours of c is now exactly two.

At 76 exterior sites the sum of h is 14*13−(8+11*4+8)=122. The full binomial positive-load sum is (12*17+2*13^2-14*13)/2=180; subtract binom(8,2) and the eleven binom(4+d_i,2), getting 54−w, where w=sum binom(d_i,2). Thus b+sum_(h>=3)binom(h−1,2)=8−w. The exterior neighbours of c consume at least two of these units since binom(h−1,2)>=h−2 for h>=2. So b<=6.

## The actual number of decompositions for a fixed pair of centres K

Fix an orientation of f and the two centres p,q. The centres are nonadjacent because they are isolated among the mother's positive sites. If the two distinct mothers have exactly ten common negatives, the two six-sets in their neighbourhoods must cover all ten. Both common neighbours u,v of p,q must be in them, and these have distinct mates in each local matching (u,v are nonadjacent). After removing the hats and their two mates in either neighbourhood each six-set selects four further labels among ten. Denote these selections P,R; the two ten-label pools are disjoint. These labels are not assumed fixed across decompositions. We use that seven positive sites [determine a 125](https://github.com/mxym/math/commit/4dd630ff251b928332bcebd6a76fd5129ea4e4c1) and that distinct ones with six shared positives [have squared distance at least 20](https://github.com/mxym/math/commit/bf2b8a9a63a0233208e0aad027d61a9ad399564f).

For **one hat**, t=13 gives precisely two common positives and ten common negatives. On the nine positive f-singletons choose S of size three where Y is positive (nonchosen stations are zero in Y). On the eleven negative f-singletons choose T of size four where U is positive (nonchosen stations negative in Y). The 3-sets S and the 4-sets T each determine the whole decomposition by their positive seven-site shore. If two decompositions have overlaps x,y,l,r in S,T,P,R, the square of the difference of their Y's is 30−2(x+y+l+r); each change occurs on a disjoint pool. For fixed S-label pair we have x=2 and six common Y positives, so y+l+r<=3. Six decompositions through these labels would have pairwise overlap sum at least 15+18+18=51 by distributing 24 incidences in T over eleven labels, and in each wing over ten labels. But the pairwise cap is 3*15=45. Hence at most five per S-label pair and at most 5*36/3=60 per K. Across at most binom(6,2)=15 centre pairs the one-hat bound is 900 per line.

For **two hats**, t=12 gives 13 equal nonzero sites, of which at least two are common positives and at least ten common negatives. If there are just two common positives, the Y shore is K, the positive double pair and three of the eight positive f-singletons: at most 56 possibilities. If there are three common positives, two are K and the third z is outside N(p) and N(q); the shared negatives are again the ten described above. Fix the two positive f-singletons S where Y is positive. The decomposition has K, the double pair, S, z as its Y positives; distinct decompositions must have distinct z. In the opposite shore let T be the two negative f-singletons that are positive in U. For two distinct decompositions through the same S, the difference of their Y fields is *unit* and has square 22−2(y+l+r) where y,l,r are overlaps in T,P,R. Indeed only the two distinct z sites outside the key-neighbourhoods change there, while P,R change inside; these four pools are disjoint. Six shared Y positives imply y+l+r<=1.

If y+l+r=1 this signed-unit difference is an 020. Its distinct exterior sites p,q have heights 4−l and 4−r, whose sum is at least seven. That is impossible: an edged 020 has exterior height at most three, and an independent-shore 020 with height four cannot have a different height >=3 (see the [two-centre 020 proof](https://github.com/mxym/math/commit/f250b6178e5c6ddc7233886f34ccc042e7a857e5)). If y+l+r=0 the resulting 022 has height four at both p and q. No genuine 022 has two distinct height-four sites: the two elementary neutral 11-shore moments give b+sum_(h>=3)binom(h−1,2)=11−5e−w<=11, with e the edge count per shore and w the two shores' internal wedges. A height-four zero site has six exterior neighbours whose heights sum to at most 22−5*4=2, by A² applied to its positive shore (each of the four negative neighbours already has positive load at least four). Thus it sees at least four blind sites. Two distinct height-four sites by codegree would need >=6 blind sites, but their own costs 3+3 leave at most 5. Both cases being impossible, there is at most one decomposition for each S, adding at most binom(8,2)=28. In total at most 84 per K, or 55*84=4620 per line. The line pays two different two-hat 226s, producing the coefficient 2310. Finally 900H1+2310H2<=1155(H1+2H2).

## Rank-38 coordinates and verification

The two endpoints of the path T2 are the positive pair of the field, and its middle station is the hat; each zero hat is counted once, not twice. There are 8316 physical unordered-end paths. With the unrestricted original 221 coordinates, zero based, and no subface specialization,
```
 G226=344 v128,                 Z=8316*344*atom2633,
 atom2633=71 v74/6 + v89/36 − 445 v128/12474,
 1155Z=39098671920 v74 + 91780920 v89 − 117871600 v128.
```
The complementary negative-hat face gives 2G226−Z=8316*344*atom2857. The original keys and lack of an exceptional correction are checked directly with the two pinned upstream archives. Run python3 -IB verify.py with the repository progress directory optional as its sole argument.

Independent maintainer-side original-coordinate replay: exited 0; blind 6/11, actual pair multiplicities 900/4620, both T2 rows and full bill passed.
