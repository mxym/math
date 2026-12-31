# Four disjoint sources of genuine 024 axes; the 018/026 frontier

Zhang, Yongxian

Let L24 count unoriented genuine neutral norm-24 axes in a hypothetical SRG(99,14,1,2). Let b4 count unordered ordinary 016 pairs of absolute product four. Write m1,m2 for unordered Fano pairs of absolute products one and two. Let M3 count pairs of one genuine Fano and one ordinary 016 with absolute product three. **At every rank and on every palette**
~~~
                          L24 ≥ b4 + m1 + m2 + M3.
~~~
The labels on the right are different *physical* 024s. More strongly m1 in this inequality may be replaced by the number of unordered distinct Hoffman 22-set pairs meeting in ten in which at least one set is an endpoint of a Fano. At rank 38 the actual populations T,N of genuine unoriented 026,018 axes obey **T+11N≥182**. In particular without 018 one needs at least 182 genuine 026s; this is not a closure of that entrance.

### Uniform angle bounds with an endpoint

Let C be any actual 22-coclique and u an oriented ordinary 016 field. Then |u·1_C|≤6. Orient u to make this product x nonnegative. The field 1_C−u has sum 22 and squared norm 38−2x, at least 22 by the integral mass. If x=8 the norm is 22, so this is the indicator of a second actual Hoffman coclique C' (the affine field equation gives independence); their difference has squared norm 16, forcing intersection 14, forbidden by the [all-rank Hoffman intersection theorem](../2026-12-29-hoffman-fano-pair/README.md). If x=7 its negative would be charge two of cost 24. This shell is empty: see [the explicit link proof](https://github.com/mxym/math/commit/dcde9a5c0955b3c465edb4702db1b9bb4d37fca5). It excludes doubles by translation, then a unit label has one positive. Its eight negative neighbors fill four mate pairs, leaving just 12 pairs of unused nonmate tips to supply 15 remote negatives.

If C is a Fano endpoint with partner C0 then in fact |u·1_C|≤5. Write S for the fourteen root sites, K for the blind fifteen. Directly from root degree four and brightness one on each shore,
~~~
          1_C+1_C0 = 1_S+2·1_K = 2·1+(3I−A)1_S .
~~~
The product of this sum with u is in 7Z since Au=−4u and u has sum zero. If u·1_C=6, then u·1_C0 must be −6 or 1 by the general bound. The Fano 1_C−1_C0 would have product 12 or 5 with u; **both are excluded** by the [physical Fano/016 theorem](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). The opposite orientation follows by negation.

### The four actual banks

1. **Ordinary difference.** For an acute ordinary pair (u,v) with u·v=4 use the unsigned difference Z=u−v, of norm 24. This is the injective b4 bank from [the whole-shelf ordinary price](https://github.com/mxym/math/commit/dfaa9e3fa0219a1904cba537353373a7f4f2ff91). In particular |u·Z|=12 for either choice of its orientation. Integral neutral cost 24 has no double: shifting at one would give a charge-one field of cost at most 19 below 21.
2. **Hoffman difference.** For C,D meeting in ten, at least one a Fano endpoint, use the unsigned difference Z=1_C−1_D. All these outputs differ by the [physical Sidon theorem](../../unpublished-neighbor-sieve/shared-norm-18/global-coclique-sidon.md). By the preceding bounds every ordinary axis evaluates Z in absolute value at most 5+6=11, separating it from bank 1. This bank includes a distinct contribution per product-one Fano pair: the endpoint matrix is (3,6;6,10), and the unique ten-intersection specifies the pair because the 15-intersection partner is unique. This lower count is from the [earlier four-endpoint proof](../../unpublished-neighbor-sieve/shared-norm-18/rank36-four-endpoint-cut.md); the separation from the other banks is what is used here.
   
   On **every** Fano line f the output of bank 2 evaluates in absolute value at most eight. If neither C nor D is an endpoint of f, their separate evaluations are each at most four by the six-pattern Hoffman table. If, say, C is an endpoint of f, choose its orientation so f=1_C−1_C0. Since D meets C in ten its cross-intersections are (10,6). Then f·Z=7−(10−6)=3. D cannot be the other endpoint of the same Fano, which would meet C in fifteen.
3. **Fano difference.** For f·g=2 use the unsigned difference Z=f−g. It has product 12 in absolute value with each parent and at most eight with any other Fano; this gives the unique unordered inverse and separates bank 2. It cannot coincide with bank 1: the cited rank-free mixed-Sidon theorem proves that Fano differences and ordinary 016 differences never coincide, by uniqueness of every mixed oriented sum.
4. **Mixed difference.** For f·u=3 use the unsigned difference Z=f−u, again unit of cost 24. The same mixed-Sidon theorem gives uniqueness, including the simultaneous sign quotient. Its pairing with f is 11. No bank-3 output gives 11 on any Fano (only 12 or at most eight), nor does bank 2. For a bank-1 output, f·(v−w) is a difference of two integers from {0,±1,±2,±3,±4,±6}; 11 is impossible because 5 is absent. This proves the four-source inequality.

### One all-palette rank-38 feedback

Write F for the Fano population, a=m1, h for the number of absolute-four pairs, and d for those with five common blind sites. For the same type d pair, the older [intersection table](../2026-12-28-rank38-fano55-and-no018-337/README.md) counts two sites of one support in the opposite blind set, not the size of the intersection of the two blind sets, which is five by the [endpoint table](../2026-12-30-fano-anypair-native/README.md). Except for angles one, two and four no Fano pairs exist, so bank 2+3 contributes at least P−h for P=binom(F,2). Put s=L24−b4. Then s≥P−h+M3. The squared norm of the sum of the projections of the unsigned 14-root indicators gives the [physical-signature inequality](https://github.com/mxym/math/commit/07cc083da9395c125153a5ab4c7d05f3de03e84a)
~~~
            18h ≤ F(36−F) + 9a + 36d .
~~~
Equivalently use the Gram diagonal 70 and off-diagonals 7,−2,−20,16 on the one,two,cheap-four,heavy-four pairs. The [physical 026 price](https://github.com/mxym/math/commit/a3febbacbe9ea3728e5c3eed3c1649e5dac6f0cd) gives a+2d≤T, and the [rank-38 ten-line matching theorem](https://github.com/mxym/math/commit/517653f56e9a7dff7b5a00b931b29294aeb30abe) gives τ(F,10)+d≤T, where τ is the balanced-class binomial sum. In particular, for *any* candidate F,T put
~~~
 e = min(floor(T/2), T−τ(F,10)),
 H = min(P, floor((F(36−F)+9T+18e)/18)).
~~~
A negative e or H is impossible. Every real h≤H. These formulas yield, for example, both universal lines
~~~
 18(s−M3+T)  ≥ 10F²−45F,
 18(s−M3)+27T ≥ 10F²−45F+18τ(F,10).
~~~
They do not need the absence of true 018. They may be tangent-linearized at any integer F.

The [55-term original-221 certificate](https://github.com/mxym/math/commit/dfaa9e3fa0219a1904cba537353373a7f4f2ff91) enables us to retain its simultaneous positive coefficient 292 of s. In its original nonnegative six-surplus inequality keep s and discard only the five *other* nonnegative surpluses. This gives the following particularly simple necessary integer test:
~~~
  2399T+18600F+30223N ≥ 1049215 + 292(P−H).
~~~
The old F≤54 is global (the [entire 55 equality layer is impossible](https://github.com/mxym/math/commit/5b00b61d218b2d4cdaddc479ad8b38553893f056)). Enumerate F=0 through 54. For N=0,...,29 respectively the resulting successive lower bounds on T are
~~~
182,171,160,150,139,128,118,108,98,90,81,73,66,59,53,
47,41,36,30,26,22,18,15,12,9,7,5,4,2,0.
~~~
At N=0,T=182 only F in {51,52,53,54} passes this test, not necessarily any actual graph. For N≥17, 11N already exceeds 182; for smaller N the table gives T+11N≥182. The rank-free bank theorem and the quantitative rank-38 consequence have different hypotheses.

**Replay:** `python3 -IBu verify.py`. The standard-library checker enumerates the integer products, the endpoint congruence, all mixed collision signatures, and the complete finite lower-bound sweep. It uses the cited already verified original-221 inequality as a theorem rather than calling another optimizer.
