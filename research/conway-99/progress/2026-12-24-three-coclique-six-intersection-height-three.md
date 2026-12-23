# Six-fold intersection in a (11,12,12) triple: four exterior exceptions

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), let three actual 22-cocliques \(C_0,C_1,C_2\) have pair intersections of sizes \(10,10,11\) and triple intersection \(H\) of size six. The conclusions need no distinguished roots, no rank constraint and no absent mark. There are thirteen sites which belong to exactly two cocliques, twenty-two which belong to exactly one, and 58 exterior sites \(E\) in none. Put \(E_j=\{x\in E:|N(x)\cap H|=j\}\), \(L_j=|E_j|\). Since every outsider to a 22-coclique sees precisely four of its members, \(j\le4\). All neighbors of \(H\) are exterior. Its six sites are independent, so
\[
\sum_j j L_j=84,\qquad \sum_j \binom j2 L_j=2\binom62=30,\qquad \sum_j L_j=58.
\]

Take the integer field \(w=D_H+\mathbf1-\mathbf1_{C_0}-\mathbf1_{C_1}-\mathbf1_{C_2}\), where \(D_H=\sum_{u\in H}(3e_u-Ae_u)\). It has charge \(6-9+3\cdot2=3\). On \(H\) it has value +1; on the thirteen pair-only sites, \(-1\); on the twenty-two singletons, zero; outside, \(1-j\). Hence \(w^2=6+13+(60+84)-2\cdot84+58=53\). Were \(x\) at height four then \(w(x)=-3\); adding \(d_x\) yields charge four and cost \(53+23+2(7(-3)+2\cdot3)=46\). But at each of the two sites of \(H\) missed by \(x\) this field is +1. For a charge-four integer field of coordinate sum \(-44\), its squared norm is at least its absolute sum and thus at least \(44+2\cdot2=48\). Contradiction.

It follows that \(L_4=0\), and the three integer moments give **\(L_0+L_3=4\)**, \(L_1=36-3L_0\), \(L_2=18+3L_0\). Equivalently each exterior vertex other than four exceptions touches one or two of the physical six. For each pair in \(H\), the number of corresponding height-two vertices is exactly two minus the number of the height-three triples containing that pair.

At \(x\in E_3\), let \(b_x\) count its neighbors belonging to exactly two old cocliques. Each coclique has only one free neighbor at \(x\) after the three common neighbors have been counted, so \(b_x\le1\) (two culprits would spend four seats when only three remain). Set \(d_j(x)=|N(x)\cap E_j|\). Since \(Aw=-4w-6\mathbf1\),
\[
 d_2(x)+2d_3(x)=1-b_x+d_0(x).
\]
In particular four high sites are independent since there is then no exterior height-zero site. If there are three, their induced graph is a matching; in the case of an edge both its endpoints have \(d_0=1,b_x=0,d_2=0\). They share the unique exterior height-zero site, exhausting their adjacent-pair common-neighbor budget, so their three-neighbor subsets of \(H\) are complementary. With at most two high sites the one-edge bound is trivial. Thus in every case \(E_3\) spans at most one edge. These necessary statements do not exclude any configuration by themselves.