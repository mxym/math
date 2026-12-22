# Only five physical intersection sizes for every 333 carrier two-edge path

Zhang, Yongxian

At every rank, with no assumption on missing marking types, two distinct actual 333 carriers having a common neighbor in the [physical coclique-pair graph](../2026-12-22-rank-free-333-intersection-eleven-mantel.md) can overlap in only 12,14,15,18,19 sites. Their centered product lies in {0,1,3,4} modulo seven. The common carrier Q must have a union of cycle components of size 3,9 or 15 (never the whole carrier). In particular a single 33-cycle, a 6+27 partition, and a 12+21 partition have degree at most one. Neither the five remaining configurations nor any complete Conway graph are asserted to exist.

For Q–X use A=Q minus X, B=X minus Q, C=A union I, D=B union I (C,D are the two 22-cocliques), and O the 44 exterior vertices outside I and B. For Q–Y use primed letters. Put k=|A∩A'|, l=|B∩B'|, i=|I∩I'|, and j=|I∩B'|. The row table reconstructs B from A by the four-contact sites outside Q, so A≠A' and 0≤k≤10. On each Q cycle A and A' occupy one of the three phases. In particular every cycle of Q has length divisible by three; the sum of lengths of the components where the phases agree is exactly 3k. Since the Q intersection has size 11+k and the outside intersection size l, h=11+k+l. The 333 difference is a signed-unit neutral field, nonzero, requiring at least seven sites per shore, so h≤26.

Outside Q, |I∩B'|=|B∩I'|: edges between I∩O' and O∩I' are 2-regular on both sides, so these two sets have equal cardinality, and |I|=|I'|=11. The second-walk identity on the phase sets gives i+l−2j=3k−11. Indeed M_Q 1_A=1_Q−1_A, e(A,A')=11−k, and the product sum of d_A,d_A' over Q is 11+k. Off Q one has d_A=2(1+1_B−1_I), and likewise primed. Apply M²=12Id−M+2J to the phase pair. These identities do not use a residual rank.

With H=k+i the three coclique overlaps are
    |C∩C'|=H,
    |D∩D'|=l+i+2j,
    |C∩D'|=|D∩C'|=i+j.
C,C' are distinct because A≠A', and C,D' are distinct since just one meets Q. D=D' is allowed. Distinct 22-cocliques have intersections at most 11 or exactly 15. Direct proof: letting r be their exchange distance, for exterior points put x=d_(C minus C'). Each outside a 22-coclique sees four of it. Off both cocliques there are 77−r sites, with Σx=10r, Σ binom(x,2)=r(r−7). Hence r≥7; also 0≤Σ(x−1)(x−2)=2(r−7)(r−11). This excludes r=8,9,10.

Modulo seven, H≡h+3, |D∩D'|≡4h+2. To see this rank-free, use on charged fields the residue-valued bilinear B(f,g)=f·g−2c(f)c(g) mod 7, on which every station d_s=(3Id−M)e_s and the constant 1 are radical. Write q,x,y for the negative indicators of Q,X,Y. Their own norms are 1, B(q,x)=B(q,y)=4, and B(x,y)=h−18. With C0,D0 the physical negative indicators of the cocliques, the five-class table gives 2C0=2x−3q−2*1−D_A and D0−C0=x−q. Thus for every bilinear pairing C0≡x+2q,D0≡2x+q, and similarly with y. Applying the charge-two dot correction +8 gives the congruences. No converse about which residues actually occur is used.

All remaining bounds are elementary: i,l,j≥0, i+j,l+j≤11, and the displayed coclique overlaps obey the gap, admitting D=D' as a possibility. The standard-library companion enumerates exactly 12 preliminary rows, not 13. In the column order (h,k,i,l,j,|D∩D'|) these are:
```
12 1 0 0 4  8
14 3 0 0 1  2
15 3 1 1 2  6
16 3 2 2 3 10
18 5 2 2 0  4
19 3 5 5 6 22
19 5 3 3 1  8
19 6 9 2 2 15
24 6 0 7 0  7
25 6 1 8 1 11
26 6 2 9 2 15
26 7 8 8 3 22
```

First, in fact i=l: the edges from I∩O' to O∩B' have degree exactly two in both directions, by the same five-class table. This gives 11−i−j=11−l−j. It removes the third h=19 row, h=24, h=25 and the first h=26 row.

For D=D', a vertex of A∩A' sees all four of its D-neighbors in B∩B'. For h=19,k=3,l=5 this would give three four-subsets of five, any two meeting in at least three, impossible by codegree. In the h=26,k=7,l=8 case, each of the four A minus A' vertices has all four D-neighbors in B but only one B'-neighbor (it is in the primed O3 part of Q). It meets the same three sites of B minus B' as the other three A minus A' vertices, again contradicting codegree. This eliminates both D=D' rows.

Finally put E=D∩D'. It is an independent set of d sites, all outside Q. For x in E, all six of its physical Q-neighbors are in the 33-site Q; all eight remaining neighbors must be in O∩O', of size 22+d. This last size follows because D,D' are two 22-sets in the 66-site complement of Q. Each pair of distinct E sites has exactly two common neighbors. If L(n,t) is the minimum sum of binomial degree pairs on n bins with total t (balanced integer filling), then
    d(d−1) ≥ L(33,6d) + L(22+d,8d).
At h=16 the unique row has d=10 and the right side is 27+64=91>90. These seven hand exclusions leave exactly the five claimed pairs (h,k)=(12,1),(14,3),(15,3),(18,5),(19,5).

Physical corollary: in the previously reduced nine-carrier 12-edge ring, the high twin h=26, the mixed-color opposite pair of product 6, and the hypothesized case of two different same-sign common neighbors with product 3 and overlap 21 no longer need global or native Fano bounds or no024 to be excluded. A pair not joined through a common neighbor is outside the theorem: e.g. to rule out the matched center/leaf nonedge overlap 24 in that proof one can retain the terminal absence of signed-unit 018.

Run `python3 verify.py`. Independent replay checked the complete twelve-row arithmetic chart, all seven exclusions, and the five necessary survivors.
