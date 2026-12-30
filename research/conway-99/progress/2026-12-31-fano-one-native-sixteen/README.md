# Absolute Fano product one allows at most sixteen original-native labels

Zhang, Yongxian

**Theorem.** At station rank 38, for every palette, a pair of distinct Fano axes of absolute product one forces the total number J of original-native Hoffman 22-sets to be **at most 16**. Consequently, for **J≥17** any Fano pair has absolute product four (product two already implies J≤15). If in addition genuine 020 is absent, F≤1. This last conclusion does not require absence of ordinary 016 or genuine 230. This strengthens the former angle-one cutoff 17, not a global prohibition on Fano pairs.

We use the angle-one row of the [full native endpoint classification](https://github.com/mxym/math/commit/e38a0bf6d864048a60842f65cbd75b606688b659). There is a physical integer height vector h taking the value 1 somewhere; the J vectors v_C=χ_C−h/9 have Gram 7(2I−A), where A joins the original-native labels meeting in one vertex. This Gram has rank at most 15. Each singular connected component of A has adjacency spectral radius two and a unique primitive positive integer eigenvector a at eigenvalue two. Thus the physical vectors obey
```
Σ_{C in component} a_C χ_C = (Σ a_C/9) h.
```
In particular 9 divides Σa_C.

We show that every such component has at least **nine** labels. A component containing a cycle is precisely that cycle (strict Perron monotonicity), with all weights one; its length on at most eight cannot be divisible by nine. For a tree the standard-library verifier builds all rooted trees on up to eight vertices, taking each unordered multiset of smaller branches once; its rooted counts are 1,1,2,4,9,20,48,115. Starting at the leaves, for each positive solution the child/parent weight ratio equals the reciprocal of 2 minus the sum of its child ratios. This denominator is positive at each nonroot and zero at the root. Clearing denominators and dividing by the gcd gives the primitive weights. The only weight multiset through eight with sum divisible by nine is (1,1,2,2,2,3,3,4). Its sum is 18, so the right-hand side of the physical identity is **2h**. Reducing modulo two gives a zero sum of **four distinct actual native incidence columns**, those with odd weight. This contradicts the [native binary short-dependency theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6), which forbids weights through five. The contradiction is on all 99 stations, not a payment in an abstract code.

Every singular component accounts for exactly one kernel dimension and uses at least nine labels, hence J−⌊J/9⌋≤15, which is equivalent here to J≤16. The only other absolute angles are 2 and 4. [Angle two forces J≤15](https://github.com/mxym/math/commit/141f2b59f58c07144f273f4afca9496873b68d02), and at angle four the shorter signed difference has norm 20 and is unit: a double would shift to charge-one cost at most 15, below its minimum. This gives the corollary. Run `python3 -IB verify.py` for the entire small component classification.
