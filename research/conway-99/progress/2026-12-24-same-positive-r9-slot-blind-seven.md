# A same-positive-pair exchange-nine cannot occupy a slot on an eight- or nine-edge 018 blind graph

Zhang, Yongxian

This is rank-free, with no absent marking or negative-triangle assumption. Consider actual 337 fields b,c with the same positive pair {p,q} and a common good four-neighbor slot (p,Q) at p. Suppose their half squared distance is nine. Orient δ=b−c so its positive and negative shores are P,N, of size nine. Then b is zero on P and −1 on N. Both shores are independent and the crossing graph is four-regular [short support theorem](../short-support-packing/README.md). On the exterior of U=P∪N write h for the common number of neighbors in either shore. Let Z be the blind set h=0, t the number of height-three sites, and e=e(Z). The [unconditional height theorem](../unpublished-neighbor-sieve/shared-norm-18/height-three.md) gives t∈{0,1} with census (9−t,54+3t,18−3t,t). The common slot implies δ vanishes on N[p], i.e. p∈Z. Let D=3I−A and d_i=De_i.

Use the physical [symmetric midpoint](./2026-12-20-conway-337-common-pair-midpoint/README.md): C_N=(D1_U+2·1−δ)/2 has value 1 on N, zero on P and 1−h on the exterior. Then z=b+C_N=c+C_P is an integer charge-three cost-43 field; z(p)=2. Thus W=z−d_p has charge two and cost 43+23−2(14+6)=26. At charge two cost 26 is unit (a positive double shifts down to charge one cost at most 13, a negative double shifts up to charge three cost at most 29); hence W has exactly two positive and 24 negative sites. The other original positive q cannot be blind, since W(q)=2−h(q) (p,q nonadjacent) and W has no double. In particular the same edge cannot appear at both roots. Write j=h(q)∈{1,2,3}. On U, W is zero, since the two roots are outside U and p is blind.

Put d=|N(p)∩Z| and z0=|{v∈Z:b(v)=0}|. At a blind neighbor of p, W(v)=2+b(v); hence every such neighbor is an original common negative, takes +1 in W and is not in Q. All far blind sites except p take W=b+1. Thus in Z only p takes W=−1, exactly a=d+z0 sites take +1, and a≤2. In particular the actual pair injects into (W,unoriented δ) without a root multiplier: W on the blind set determines p, then z=W+d_p and the two explicit shore corrections determine b,c up to interchange. For fixed 226 the count is bounded by the number of actual compatible unoriented 018 lines, not blindly multiplied again by 24 negative sites or two choices of root.

Here is a usable further location budget. Let K be the 26 common negatives outside U, E=Σ_{x∈K}(h(x)−1)₊. Summing the b equation over P gives Σ_ext hb=−18, while Σ_ext b=−24. Therefore Σ_ext(1−h)b=−6. On the blinds the contribution is 2−(9−t)+z0; q contributes 1−j, the remaining positive-height common negatives contribute E. Hence z0+E=j−t. A common negative can have height two only in N(p), and never height three (otherwise W≤−2). Every height-three site, if present, is either q or a member of Q: far sites have W=b+1−h, near sites W=b+2−h. In the t=0 case N(p) contains d+4 height-two sites by Σ_{N(p)}h=18; subtracting the Q-members gives E=d+4−|Q∩H₂|. Thus a=j−4+|Q∩H₂|≤j. These statements distinguish the far common-negative and near-zero receipts.

**A finite charge certificate rejecting every e≥8.** Use V=D(1_Z−1_U)−1 from the prior [018 zero-star moment proof](../norm18-extremal-stars/README.md). More generally its charge is −t and V²=126−5t−14e, since D²=21I−7A+2J, |U|=18, e(U)=36, and Z is anticomplete to U. Its value on Z is 2−deg_Z, and W(U)=0. From W·d_i=7W(i)+4 and W(Z)=a−1 obtain W·V=7a−21−4t. Thus W+V is an actual integral field of charge 2−t with
```
 squared cost 110−13t−14e+14a,
 sum of entries on Z = a+17−2t−2e.
```
For any integral vector of charge c≥0 and cost L the sum of its positive entries is at most (L−11c)/2, because its coordinate sum is −11c and each |n|≤n². Apply this to W+V and its Z-sum. It gives
```
                          5e−6a ≤ 27+t .
```
For t=0 and a≤2 this rules out e=8,9 outright; if t=1 then e≤7 already by the height theorem and the old bound that eight zero stars induce at most seven edges (also V²≥21 at charge −1). Thus **e≤7 for every actual same-positive-pair r9 common-slot ticket**. At e=7 both t values force a=2 and both positives of W are blind. At e=6 one always needs a≥1. This excludes whole types of actual 018 directions, not the 337 rank or all exchange-nine pairs.

At t=0,e=7,a=2 one moreover has j=2 and Q⊂H₂ by the budget above; W+V has charge two cost 40. At t=1,e=7,a=2 the resulting W+V has charge one cost 27 (possibly nonunit). These are necessary, not evidence that the seven-edge case is realized. The numerical formula V²=121−14e already falls below 21 at e≥8 in the height-three case.

```python
for t in (0,1):
 for e in range(10):
  for a in range(3):
   L=110-13*t-14*e+14*a
   rz=a+17-2*t-2*e
   assert (2*rz<=L-11*(2-t))==(5*e-6*a<=27+t)
   if 5*e-6*a<=27+t and (not t or 126-5*t-14*e>=21):
    assert e<=7
    assert e<7 or a==2
    assert e<6 or a>=1
print("PASS both height profiles")
```
