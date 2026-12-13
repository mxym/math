# Zero sum and 22 H-endpoints: the nine-support obstruction

Consider 44 even binary words of length 21 and minimum distance at least ten with exactly four unordered pairs at distance twenty. Delete their eight endpoints, leaving $Z$ of size 36. In $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms, H-pairs. Degree and adjacency alone refer to arms. Write $q_v,p_v$ for contact and mark degrees. Let $H$ consist of the H-endpoints, $W=Z\setminus H$, and $A=\sum_{v\in H}p_v$. An H$p$ is a pair incident to $p$ marks.

**Theorem.** Suppose the ordinary sign rows of $Z$ sum to zero, there are at most 25 unordered contacts in $Z$, and $|H|=22$. Assume one of the following arm profiles on $W$:

* six cubics and eight degree-two rows;
* seven cubics, six degree-two rows and one leaf.

Then **$A\le95$**. This result does not exclude the lower values of $A$ and does not change the overall bound for a length-21 code. The proof is by counting; the included small script checks the final numerical bounds but is not required.

## 1. Inputs and the ninth support

Use 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa, Sections 1–4. Its hypotheses hold: in addition to the stated code and deletion assumptions we have zero sign sum and at most 25 contacts. Thus H-pairs are disjoint, an H-pair has at most nine marks, and $A\le97$. For an H9 anchor (pair with its nine marked rows) and any exterior set $D$,
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le 2,
$$
where $c(D)$ counts internal contacts. In particular this holds for any $D\subseteq W$ with total mark degree below the number of H9 pairs, since at least one such anchor omits $D$.

A support is the three agreement positions of a pair. A star of $b$ supports has one common centre position and $2b$ other places, all distinct, two petals per support. These are supports of H-pairs, not arms.

If $A=97$, the eleven pairs are ten H9 with one H7, or nine H9 with two H8. If $A=96$, they are ten H9 with one H6, nine H9 with an H8 and an H7, or eight H9 with three H8. In every case at least eight H9 form a star by the cited theorem. If necessary add an H8 to the eight. Its support meets each H9 support in at most one place, and each disjoint support costs one of its four contacts. Avoiding the centre would meet at most three supports and thus cost at least five contacts. It therefore uses the centre and two fresh places. This gives nine supports in a star.

## 2. Why a nine-support star is impossible

In fact, under the stated assumptions **any** such star is impossible provided there are at least seven H9. We use only $A\le97$ and at least seven H9 from this point on.

For $v\in W$ let $c_v$ count its contacts to the nine chosen pairs. On an arm $uv$ with opposite signs at the centre,
$$
 16\le 1+9+c_u+c_v+2,\qquad q_u+q_v\ge c_u+c_v\ge4.
$$
Indeed there is one difference at the centre. On any support with no contacts from either row, both mismatch counts against its common pattern are odd (one or three). Thus on the two petals there is exactly one difference, as the centre signs differ. A touched support contributes at most one more, so the nine petal pairs contribute at most $9+c_u+c_v$. Only two further positions remain. Every row has at most one arm with the **same** centre sign, since the agreement five-sets on incident arms are disjoint. In particular every cubic has at least two opposite-sign arms, every degree-two row at least one.

Write $t,k,j$ for the number of cubics, degree-two rows and leaves. An H-endpoint cannot touch an arm by the triangle bound. Dotting a sign row with the zero sum gives
$$
 q_v=14-3\deg(v)-4[\,v\in H\,]-2p_v.
$$
At cubics the only possibilities $(p_v,q_v)$ are $(1,3),(2,1)$: $(0,5)$ would violate $F\le2$ on one row. At degree two the possibilities are $(2,4),(3,2),(4,0)$, and at a leaf $(4,3),(5,1)$, since all smaller mark degrees would likewise give at least five contacts. Two degree-two rows with $(2,4)$ are impossible: the sum of their mark degrees is four, and $F\ge4-1=3$. An exceptional row of this kind, if present, must have a contact to each one-mark cubic: their combined mark degree is three, and without the contact $F=3$.

Let $s$ count one-mark cubics. If $s=0$, each cubic has one contact and must have at least two opposite-sign arms to rows with at least three contacts. Only the exceptional degree-two row and possibly the leaf can qualify, with **total** arm degree at most three, less than $2t$. Thus $s\ge1$.

The exceptional row, if present, now has $c_v\le3$, since at least one of its contacts goes to a cubic in $W$. Hence all rows in $W$ have $c_v\le3$. No degree-two row can have four marks: it would have no contacts but would need at least one opposite-sign arm to a row with $c_v\ge4$.

For both profiles, summing the zero-sum identity gives the total mark degree in $Z$
$$
 A+\sum_{v\in W}p_v=\frac{20\cdot22+10t+16k+22j}{4}-E
 =157-E\ge132
$$
for $E$ unordered contacts. Therefore
$$
 35\le\sum_{v\in W}p_v\le 2t-s+3k+5j,
$$
so $s\le1$ in the first profile and $s\le2$ in the second. The $t-s$ two-mark cubics each require at least two opposite-sign arms to rows with three or more contacts to the star. Such rows can only be the $s$ one-mark cubics, the single possible exceptional degree-two row, and the leaf if present. Their combined arm degree is at most $3s+2+j$. This bounds the number of demanded incidences, since none of these partners is itself a two-mark cubic. In the first profile at least ten incidences are needed and at most five are available; in the second at least ten are needed and at most nine are available. This contradiction excludes a nine-support star, and hence $A=96,97$.

Reproduction archive: `binary-a21-zero-sum-nine-spoke-contact-20261213.zip`, SHA-256 `4a66eab0ef59bf0bdf15e569bb2b830b2b9420a924d222fe3f5257e17e35cfa2`. Extract and run `sh replay.sh`.
