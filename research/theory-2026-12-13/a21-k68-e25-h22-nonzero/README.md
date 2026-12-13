# Zero sum is impossible at 22 H-endpoints on the energy-68, 25-contact boundary

**Theorem.** Take 44 even binary words of length 21, minimum distance at least ten, with exactly four unordered pairs at distance twenty. Append a constant column of ones to the sign matrix, giving $U$, and put $U^\top U=44I+2P$, $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Suppose $K=68$. Delete the eight paired endpoints, leaving $Z$ with exactly $E=25$ unordered pairs at distance twelve and exactly $h=22$ endpoints of pairs at distance eighteen. Then **the ordinary 21-coordinate sign rows of $Z$ cannot sum to zero**.

This is an exclusion of the zero-sum case only. The nonzero-sum cases, other contact counts and the overall code bound are not settled here. Run **sh replay.sh** for an optional integer check of the short profile split (Python 3.10+ with assertions enabled). No earlier proof is rerun.

## 1. Why the index is eight

Within $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms, H-pairs. All unqualified degrees refer to arms. H-pairs are disjoint and their endpoints $H$ have no arm by the triangle perimeter bound 42. In $W=Z\setminus H$, let $i,j,k,t,f$ count arm degrees zero, one, two, three and four respectively; these total 14. Each arm-neighbour agrees with its parent on five positions and the agreement sets are disjoint, so degree four is maximal. A degree-four vertex is the centre of an isolated four-arm star by Four108 Section 1, d4bf565dc8279714fbfb5506d689b38e16950fa1. In particular $j\ge4f$.

Write $e=\|\frac12\sum_{v\in Z}v\|^2$ using ordinary sign rows, and set $b=3i+2j+k-f$. The **four-pair** identity of that section, before any additional energy restriction, is
$$
 3b+h+2E+e=130-K/2.
$$
Suppose $e=0$. Then $3b=130-34-22-50=24$, so $b=8$. The arm degree sum is $3\cdot14-b=34$; all **17** arms lie in $W$.

Let $q_v,p_v$ be contact and mark degrees. Dotting with the zero sum gives
$$
 q_v=14-3\deg(v)-4[v\in H]-2p_v.
$$
Consequently the total mark degree is $(14\cdot36-3\cdot34-4\cdot22-2\cdot25)/2=132$. Write this as $A+x+B$, the sums on $H$, on the cubic vertices $T$, and on $W\setminus T$ respectively. The mark bounds on degrees $0,1,2,4$ in $W$ are $7,5,4,1$ directly from this identity; the last bound can be weakened to one even though a degree-four vertex has no marks.

For a cubic $v$ write $l_v$ for the number of lower-degree arm neighbours. We use the local bounds recalled in d830af2f6d528224493b83fed287ea21974a2b5c Section 1, applicable at four pairs and $E\le25$:

* $p_v\le l_v$ on $T$, by Four108 Section 2 for two or more marks and the full-marked exclusion at 552d3c6ecdeea26eacda5a246d8b43137ed912ec for one. Thus $x\le l=\sum_T l_v\le j+2k-4f$.
* Each H-pair has at most nine incident marks; call one with nine an H9. Hence $A\le99$ and there are at least $A-88$ H9. For any $D$ exterior to an H9 anchor (the pair and all its marked rows),
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23=2
$$
  where $c(D)$ is the number of contacts internal to $D$. These are the inputs in 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4. When a set within $W$ has total mark degree below the H9 count, some H9 anchor omits it.

## 2. The complete split

From $j\ge4f$ we have $8=b\ge7f$, so $f\le1$. If $f=1$ the equation $3i+2j+k=9$ forces $j=4,i=0,k=1$. The four leaves are already used, so $x\le2$ and $B\le4\cdot5+4+1=25$. This gives $A\ge105$, impossible.

For $f=0$ we have
$$
 k=8-3i-2j,\quad t=6+2i+j,\quad l\le16-6i-3j,\quad
 B\le32-5i-3j,\quad A\ge84+11i+6j .
$$
The cases $i=0,j=0$ and $i=0,j=1$ are respectively the two earlier exclusions:

* Six cubics and eight degree-two rows: e731b1b7da787a81e4c8e96dc0c6f8369fcb8446.
* Seven cubics, six degree-two rows and one leaf: d830af2f6d528224493b83fed287ea21974a2b5c.

Both inputs require exactly four deleted pairs, zero sum, $h=22$ and $E\le25$, as assumed.

Every other case has $i\ge1$ or $j\ge2$. Hence $t\ge8$, $l\le10$, and $A\ge95$. Unless already impossible by $A\le99$, this gives at least seven H9. Each cubic has at least one mark: otherwise $q_v=5$ and the singleton violates the exterior inequality. Thus $l_v\ge1$ and the graph induced by $T$ has maximum degree two. Every vertex of degree two within $T$ has $l_v=1$ and $p_v=1$.

No three consecutive one-mark cubics are possible: their mark degrees total three, they therefore miss some anchor, and their contact degrees equal three each. They have no internal contacts because the two outer rows are siblings at distance ten. Thus $F=3>2$. This excludes cycles and paths on five or more vertices. The resulting disjoint paths, including isolates, have at most four vertices each. If their number is $c$, then $c\ge\lceil t/4\rceil$ and
$$
 l=3t-2(t-c)=t+2c\ge12,
$$
contradicting $l\le10$. This exhausts the zero-sum arm profiles.

Reproduction archive: `binary-a21-k68-25-contacts-22-nonzero-20261213.zip`, SHA-256 `b7519b6ed90bdf7f5889a0c9989c5c0653c6d9c61633f0c6abc2a0d8b02c1248`.
