# Addendum: at most nine marks within W

Use the theorem setup and notation of README.md, including $A=69$, the same four deleted pairs, $K=68,E=25,h=16$. Sections 1 and 4 give the counts used below. Section 1 is unchanged from the initial equality packet (ZIP SHA-256 e58e9ee98eadc2891d19b2166579ce9e06af7fe3a64d0d80782b85ce246b9b54); that version is **not** an extra input.

**Bound.** The unordered number $M_W$ of marks within $W$ is at most nine. If it is nine, the unordered number $C_H$ of contacts within $H$ is two or three.

There are eight H-pairs, at least five of them H9, and the ordinary signs of $Z$ sum to zero. With $M_H$ the marks within $H$ and $V$ half the ordinary sign sum of $H$, one has
$$
 M_H=9+M_W,\qquad \|V\|^2+2C_H=44-4M_W .
$$
These two identities hold in **both** the five- and six-TT4 cases: subtract $120-A=51$ from $A=69$ to get $2(M_H-M_W)=18$. In the squared norm of the sixteen H-endpoints divide the baseline $16\cdot36$ by four, deduct eight per H-pair, four per mark and two per contact. Only the *lower* bounds on $M_W$ at the end of Section 4 require the five-TT4 subgraph.

### 1. The low-contact case

Suppose $C_H\le1$. We show $M_H\le16$, spelling out the application of 939862e5c53201c2af02dfa12acd396255e9106e Section 2 so as not to assume its energy or its $E=27$ arithmetic. In this geometric argument the total-contact condition is just $E<32$.

Write $g_i$ for the signed half-sum of H-pair $i$, on its triple $J_i$ of agreement positions. The four cross defects $(d-10)/2$ between pairs sum to $1-g_i\cdot g_j$. A row exterior to pair $i$ with $m$ mismatches on its triple has distances summing to $18+2m$, hence no contact implies odd $m$ and $m=2$ forces one contact. Two supports cannot coincide. In fact some row among the other 32 has no contacts to either pair since $E<32$. For identical supports, the signs must therefore differ evenly often. Zero differences give a negative defect sum; two differences give one contact to each endpoint of the second pair, impossible.

Thus all intersections have size at most two and all but possibly one have size one: an even intersection requires a contact by parity of the cross defects. Let $d$ be the maximum position multiplicity. If $d\le3$, counting pairwise intersections with multiplicity gives at most $8\cdot3=24$ meetings, fewer than 27. Take a most-used position and call the two other positions in each of its $d$ triples a petal. If petals are disjoint and $4\le d<8$, at least $(8-d)(d-3)>1$ pairs miss, impossible. A petal overlap consumes the sole possible exception. Every outside triple must then meet all $d$ petals. As just one pair of petals overlaps, this requires $d=4$ and each outside triple must use the shared petal position. That place has multiplicity at least $2+4=6$, contradicting maximality. Thus all eight triples share a centre.

With equal signs there, even a second shared position allows total cross defect at most one, hence no mark. Opposite signs allow at most three total defect because the supports are distinct, so at most one mark across the two pairs. Therefore $M_H\le\lfloor8^2/4\rfloor=16$ as claimed.

### 2. Why the halved sum cannot vanish when $C_H\ge2$

For each pair define the affine function on binary rows
$$
 L_i(v)=1+\#\{\text{mismatches with }g_i\text{ on }J_i\}\pmod2 .
$$
Indeed, each mismatch indicator is the coordinate bit plus a fixed bit modulo two. At the two endpoints $L_i=1$; at any exterior row with no contact to that pair $L_i=0$. This uses odd mismatch count as above. If $V=\sum_i g_i=0$, every position belongs to an even number of the eight supports, since the signed entries there sum to zero. Thus the XOR of the eight linear parts vanishes and $\sum_i L_i$ is **constant** modulo two.

At an H9 one endpoint is contact-free in all of $Z$: the two endpoints have even contact degrees $10-2p_v$ summing to two. That clean endpoint has its own component one and the other seven zero, so the constant would be one. Yet the total contact degree on $H$ is $16\cdot10-2A=22$. Only $22-2C_H\le18$ contacts go to the twenty rows of $W$. Some row of $W$ therefore has no contact to any H-pair; at this same row all eight components vanish. This is a contradiction.

### 3. Application and remaining cases

If $M_W\ge9$, then $M_H\ge18$, whence $C_H\ge2$ by Section 1 of this addendum and $V\ne0$ by Section 2. Thus $44-4M_W>4$, forcing $M_W\le9$. In the equality case $2\le C_H\le3$. In particular:

* The five-TT4 case $(z,u,y)=(3,0,1)$ required $M_W\ge10$ and is excluded.
* The five-TT4 case $(2,0,2)$ requires $M_W=9$. All nine marks inside $W$ then join the nine-row set of README Section 4 to its complement, since at least nine such crossing marks were required. The bound of seventeen marks from that set to $H$ is attained, with the unique three-row choice $c,d,ab$ on one H-pair.
* The six-TT4 possibilities $K_{2,3}$ and theta with lengths $1,2,3$ are not excluded. No nine-row lower bound has been applied to them.

This does not exclude $A=69$ or change the contact or code-size bound.
