# Two contact counts eliminated by pairing lower-degree rows

**Theorem.** Suppose 44 even binary words of length 21 at mutual distances at least ten have exactly four pairs at distance twenty. Put $K=\sum_{i<j}P_{ij}^2$ where $U^\top U=44I+2P$ and $U$ is the sign matrix with a constant positive column adjoined. If $K=76$, then after deleting the eight paired endpoints, the remaining 36 words $Z$ have at most **20 unordered pairs at distance twelve**. This does not exclude energy 76 or size 44.

## 1. Screening

Use **Two adjacent cubic rows, and at most 22 contacts at energy 76**, commit 035e99a, archive SHA-256 c888a0dc2837ab571fa6d52c98c137cfa9773a892eb1b7a9c4dfde1102fc7ba6. Thus the contact count $E$ is at most 22 and no H-pair has nine or more marks. Do **not** use the previous degree bounds that required nine-mark anchors.

As there, contacts, marks, arms and H-pairs are distances twelve, fourteen, sixteen and eighteen inside $Z$. The $h<36$ H-endpoints form class $H$; in the complement the counts by arm degree zero through four are $i,j,k,t,f$. Call degree-two rows K-rows, cubic rows $T$. At each cubic row $v$, $l_v$ counts lower-degree arm neighbours and $p_v\le l_v$ is the mark degree. Put $l=\sum_T l_v$. In the three classes $H,T,Z\setminus(H\cup T)$ the total mark degrees are $A,x,B$, and total contact degrees are $y,u,R$; $q=y+u+R=2E$. Write $a$ for half the sum of the 36 ordinary sign rows, $e=\|a\|^2$. In particular an ordinary K-row $v$ with $p_v$ marks and $q_v$ contacts satisfies
$$
 d_v=v\cdot a=16-4p_v-2q_v,\qquad |d_v|\le e.
$$

Use the initial arithmetic, joint and projected inequalities, seven fixed-list exclusions, and deficit bound from Section 1 of that paper with the following changes: $E=22,21$ separately, $A\le4h$ instead of $9h/2$, and the deletion threshold below. All other tests used here depend on these counts as variables or apply throughout $E\le22$.

A TT root is a K-row both of whose arm neighbours are cubic. It has at most five marks (Four108, Section 3.2 at d4bf565dc8279714fbfb5506d689b38e16950fa1). A TT5 root with exactly five cannot have $z=q_v\le26-E$: as in the preceding paper's TT5 deletion test, discard the $z$ exterior contacts of the root. With $c$ internal contacts in the twelve anchors, the $n=24-z$ retained exterior words have budget $Q=E-z-c$. Hence $n-Q=24-E+c\ge c-2$ and $2n-Q=48-E-z+c\ge22+c$. This triggers the earlier negative clean and single-contact test against the same four removed pairs, before any completion. In particular if $2E+e\le56$ then $z\le(e-4)/2\le26-E$, ruling out TT5.

When $i=j=f=0$, write $d=l-x\ge0$. The number of TT4 roots with exactly four marks is at most $\lfloor3d/2\rfloor$, by the deficit weighting at 7eef29a. A TT4 root with two saturated cubic neighbours ($p_v=l_v$ on both) and all four grandchildren of degree two or three is impossible by f1a0326. This latter test applies even if leaves occur elsewhere.

The following are the counts from screen.py. File TABLE.txt gives all surviving tuples and their grouped counts.

| $E$ | Initial | Joint/projection and $h<36$ | Fixed lists | Deficit |
|---:|---:|---:|---:|---:|
|22|5,154|4,988|4,988|1|
|21|25,615|25,024|24,985|119|

## 2. End cases

All these tuples have $i=f=0$. The script checks the following case split and numerical properties.

**$h=4$ (four tuples, including the sole one for 22).** We have $j=0$, $l=2k$, $B=5k$ and $R\le1$. Every K-row is a TT5 with at most one contact, impossible by the deletion test even though the energy threshold $2E+e\le56$ need not hold.

**One leaf (four tuples).** We have $j=1$, $e=0$, $l=x=2k+1$, $B=4k+5$ and $k\ge8$. The leaf has at most five marks by $22-4p_v-2q_v=0$, and each K-row at most four. Thus all K-rows are TT4, all cubic rows saturated, and each lower incidence leads to a cubic. The leaf is a grandchild of at most two TT4 roots, since its only neighbour is cubic. Choose any other TT4 root to contradict the two saturated sides test.

**$e=8$ (39 tuples).** Here $j=0$ and $x=l$. Hence each TT root has at most three marks. The only other K-rows are endpoints of the $s=(2k-l)/2$ arms between K-rows. On any such arm the endpoints cannot both have six marks. Indeed if both did then their sum would have product at most $-16$ with $a$, whereas its squared norm is twenty and $20\cdot8<16^2$. Each endpoint has at most six marks, so the sum of positive excesses above three on an arm is at most five. Summing over the arms, with double counts harmless, gives $B\le3k+5s$. All 39 tuples violate this.

**$e=4$ (73 tuples).** Here $j=0$, $0\le d\le2$, $r=2k-l\ge6$, and $B=3k+2r+d$. Write $c$ for the number of non-TT K-rows, so $c\le r$. They have at most five marks each. Consequently
$$
 3k+2r+d=B\le3k+2c+\lfloor3d/2\rfloor .
$$
This forces $c=r$: each non-TT row lies on just one of the $r/2$ K-K arms. Of the $r$ involved rows at most $\lfloor d/2\rfloor\le1$ can have fewer than five marks. There is therefore a K-K arm $v,w$ with both rows marked five times and a third K-row $z$ with five marks.

For any of these three, the product with $a$ is $-4$, so $\|a\|_1=e=4$ by integrality. Thus $a$ has four unit slots and the three rows have the same sign at each of them, opposite to $a$. The half-sum $(v+w)/2$ is supported on the five agreement slots of the arm. Four of these give product $+1$ each against $z$, so the product is at least three. But $v\cdot z,w\cdot z\le1$ by minimum distance. This contradiction completes the proof.

## Replay

Run **sh replay.sh** with Python 3, sha256sum and cmp. The enumeration is entirely integral and compares all 120 final rows to TABLE.txt. No long graph replay is part of this step.
