# Nonnative doubled box stock from true 123s and marked Fanos

Zhang, Yongxian. At rank 38 with $G_{016}=G_{026}=0$, let $T_1$ count the actual nonnative 028 boxes and $D_1$ the sum of the numbers of doubled stations on their 028 axes, as in the [private 020/024 split price](https://github.com/mxym/math/commit/b9e152c0f8dc35af8691bec62646aa03b10b35c0). No restriction on $B$ is used. There are two global stock bounds:
\[
 D_1\le120(G_{123}-C_{123})-588G_{014},\qquad
 T_1\le10(G_{028}-C_{028})-84G_{014}.
\]
In particular $6E_6-75G_{024}$ and $8E_8-395G_{020}$ are both at most the *same* actual $D_1$, not independent payable costs. Every 028 with two **nonadjacent** doubles is a marked Fano and admits at most six true 018 decompositions, hence at most twelve boxes. This strengthens the unconditioned nonnative 8/20 price. None of these bounds excludes existence on its own.

## Actual unoriented axes

Put $J_1=G_{123}-C_{123}-7G_{014}$ and $E'=693\cdot344(a_{769}-a_{770})$. These are the number of nonnative true 123s and the total of their positive edges, respectively. Use the [ordinary 123 classification](../2026-12-22-123-ordinary-edge-stock/README.md) and [native correction](../2026-12-21-last-six-native28-unit/README.md); $C_{014}=0$ at rank 38. Write $H_1,H_{2a},H_{2f}$ for the unoriented nonnative 028 axes with one double, adjacent opposite doubles, and nonadjacent opposite doubles. Then
\[
 H_1=6J_1-2E',\qquad H_{2a}=E',\qquad H_{2f}=21G_{014}/2.
\]
Indeed, if $h_p=2$, then $b=d_p-h$ has charge one, cost 23 and $b_p=1$. A station field has no positive singles, so it cannot appear. A true $b$ has six positive singles. A negative double of $h$ occurs exactly at a positive neighbor of $p$; the positive shore of $b$ has at most one edge. In the adjacent-double case the two orientations correspond to the two marked endpoints counted over the genuine 123-edge inventory, giving $H_1+2H_{2a}=6J_1$ and $H_{2a}=E'$. This argument also rules out a second *positive* double since no 123 has a negative double. A raw neutral 028 cannot have magnitude three: a station shift would give a nonzero-charge norm at most nine. The only remaining $b$ is a translated Fano $b=d_q+f$, with $f_q=-1$. Its $+1$ at $p$ forces $f_p=+1$ and $p\nsim q$. Conversely every such signed Fano and pair gives $h=d_p-d_q-f$: its norm is $42+14-28=28$, with precisely the two displayed doubles. Reversal swaps $p,q$ and reverses $f$. Each choice of sign of an unoriented Fano has $7\cdot3=21$ eligible pairs, so the unoriented number is $21G_{014}/2$.

## Local geometry of the last class

The two Fano shores are independent and their four-regular cross graph is the complement of point-line incidence in the Fano plane. In detail, the zero-height second binomial moment of a true 014 is zero by $A^2=12I-A+2J$, so each exterior site sees at most one vertex of each shore; any two vertices in one shore therefore have their two common neighbors on the other shore. The complementary incidence is the $2$-$(7,3,1)$ design. Identify $p$ as a point on the line $q$.

The positive singleton shore of $h$ consists of eight exterior neighbors of $q$ not adjacent to $p$ and the two other lines through $p$. Its negative shore is the dual: eight exterior neighbors of $p$ not adjacent to $q$ and the two other points of $q$. Call each two-site group $R$ and each eight-site group $X$. The two $R$ groups have all four cross edges, since the noncentral points and lines are nonincident. A site of $R$ has no same-shore neighbor in $X$: it and the double adjacent to $X$ are in the same Fano shore and have both their common neighbors in the Fano.

The seven-edge matching in the neighborhood of $q$ pairs its four Fano neighbors with four exterior sites. The other six exterior sites are matched in three edges. The two common neighbors of $p,q$ must belong to these six, since each exterior site sees at most one Fano positive. They cannot form one matching edge, as that edge would have two common neighbors $p,q$. Removing them leaves exactly one matching edge in the eight exterior sites; dually the same holds at $p$. Each singleton shore thus has size ten and just one internal edge, on $X$. Its two endpoints each have three opposite-singleton neighbors ($4+1-2$, subtracting the opposite double). There are exactly 26 cross-singleton edges: on one side the eight sites of $X$ see $2+d$ each and the two $R$ sites see four each.

There are ten forbidden zero sites: the eight Fano zeros adjacent to one double, and the two common neighbors of the doubles. For $h$, the former have height exactly two: their one double contributes two, and they have no additional neighboring opposite-sign exterior singleton since the two same-shore Fano sites already share two internal neighbors. For a common neighbor the height is exactly three: its adjacent double contributes two and its unique mate in the other double's neighborhood contributes one. It has no other Fano neighbor of that sign. No private station of any split of $h$ can touch either double. In the [private height identities](../2026-12-24-rank38-028-private-splits/README.md), the total two moments over 77 zeros are 116 and 47 ($j=2,e=g=1,V=0$); removing these ten leaves 94 and 33 over 67 stations. The attached exhaustive integer census of disjoint six-station private graphs gives $\sum\ell_i\ge47$ for any seven splits, with $\ell_i$ the edge counts on their private stations. It also gives 38 for six, 56 for eight. This is not an enumeration of actual Conway graphs.

## Seven splits contradict real covariance

For a putative seven splits $h=x_i+y_i$ use the ownership sign vectors $a_i=2h\,(x_i-y_i)/2$ coordinatewise on the 20 singleton sites and zero elsewhere. The two matched sites of any shore have opposite ownership. At the opposite double, each true 018 must see exactly four negative (or four positive) neighbors: thus each $X$ contains four of each owner, and its six unmatched sites also have owner sum zero. Finally $f\cdot x_i=0$, since $(d_p-d_q)\cdot x_i=14=h\cdot x_i$. The two doubles contribute $+2$ to $f\cdot x_i$, precisely the singletons in the two $R$ can contribute $-1$, and no Fano zero is private. Hence on the four $R$ stations exactly two owners are positive and two negative.

The trace on the singleton-induced graph is $a_i^TAa_i=-24+8\ell_i$. For clarity let $C_i$ count cross-singleton edges with unlike owners and let $d$ be the same-shore degree at a singleton. At that singleton, with $c$ cross-singletons of different owner and $b\in\{0,1\}$ neighboring opposite doubles, exactly $c+b-d$ neighbors lie in the private six of its split, by the four-opponent row of the owning 018. Summing gives $2C_i+16-4=2(24-2\ell_i)$ because the private height is four minus internal private degree. Thus $C_i=18-2\ell_i$; among the 28 physical edges the two internal edges are also unlike. This proves the trace. After removing their inside-shore contributions, the lower bound on the cross trace in $S=\sum_i a_i a_i^T/20$ is $L=(-20\cdot7+8\cdot47)/20=59/5$.

Represent a matching edge by the alternating unit vector on its endpoints and other sites separately, on both shores. This is an orthonormal compression preserving all $a_i$. Remove the $2\times2$ all-one $R,R$ block from cross adjacency: by the opposite $R$ sums its contribution to $\langle C,S_{PN}\rangle$ was nonpositive. There remain 22 physical cross edges. If $u$ run between the matched pairs on both sides, $12-u$ touch a matched pair and $10+u$ touch none. Each cell touching a pair has squared compressed entry at most half its raw edge count (check $1\times2$ and $2\times2$ binary matrices). Thus its total squared Frobenius norm is at most $16+u/2$. Subtract also $k\mu_P\mu_N^T$, where $\mu$ is one on the eight unmatched singleton coordinates of that shore, zero on its compressed edge. The two unmatched shore sums are opposite since $\sum a_i=0$ and each matched pair cancels, so this too cannot lower the cross trace. With $k=(10+u)/64$ the new norm squared satisfies
\[
 Z\le16+u/2-(10+u)^2/64\le15.
\]

By the [complete nonnative angular spectrum](../2026-12-24-rank38-028-private-splits/README.md), every seven splits make exactly 15 actual box pairs. Their ownership products are $0,\pm4$ with 15 nonzero pairs, since distinct splits have disjoint privates. Thus $\operatorname{tr}S^2=7+2\cdot15\cdot16/400$. The squared diagonals charge $7^2\cdot24/400$ (each shore has eight singleton components and a pair of weight two). Within-shore off-diagonals charge at least $(200-24)/400$ by odd word parity. On each of the six unmatched $X$ coordinates the other five same-$X$ word products are odd and sum to $-7$; their squares sum to at least 13 instead of five. This contributes a further $2\cdot6\cdot8/400$. Consequently
\[
 2\|S_{PN}\|_F^2\le229/50,\qquad
 L^2-2Z(229/50)\ge46/25>0,
\]
contrary to Cauchy--Schwarz. A seven-element subfamily excludes all larger ones. At six splits the angular spectrum allows at most 12 boxes.

## Using the inventories together

Each non-Fano nonnative 028 pays at most 20 boxes by the general spectrum, each Fano-type at most 12. Weight these bounds by $j=0,1,2$ for the first inequality and by 1 for the second, giving the two displayed claims. If both the number and the cost are needed, use four nonnegative integer box counts $X_0,X_1,X_{2a},X_{2f}$ with caps $20H_0,20H_1,20H_{2a},12H_{2f}$, where $H_0=(G_{028}-C_{028})/2-H_1-H_{2a}-H_{2f}$. Then $T_1=\sum X$, $D_1=X_1+2X_{2a}+2X_{2f}$ (e.g. $D_1\le T_1+20E'+126G_{014}$). These describe a shared stock, not two independent assumptions of simultaneous saturation.

## Standard-library exact verifier

```python
from itertools import combinations, product
from fractions import Fraction as F
# Seven cyclic lines, use their complements for positive-negative adjacency.
lines=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
assert all(len(lines[i]&lines[j])==1 for i,j in combinations(range(7),2))
pairs=0
for j,L in enumerate(lines):
 for p in L:
  positive=L-{p};negative={t for t,N in enumerate(lines)if p in N and t!=j}
  assert len(positive)==len(negative)==2 and all(i not in lines[t]for i in positive for t in negative)
  pairs+=1
assert pairs==21
# Six private vertices, arbitrary sign partitions up to swapping.
vals=set()
for p in range(1,4):
 E=list(product(range(p),range(p,6)))
 for m in range(1<<len(E)):
  adj=[set()for _ in range(6)]
  for j,(x,y)in enumerate(E):
   if m>>j&1:adj[x].add(y);adj[y].add(x)
  if any(len(q)>4 for q in adj)or any(len(adj[i]&adj[j])>2 for i,j in combinations(range(6),2)):continue
  k=[4-len(q)for q in adj];vals.add((sum(k),sum(i*(i-1)//2 for i in k)))
def add(vals,n):
 S={(0,0)}
 for _ in range(n): S={(a+x,b+y)for a,b in S for x,y in vals if a+x<=94 and b+y<=33}
 return S
# Total zero moments are 116,47; the ten forbidden zeros contribute 22,14.
# All remaining 67 zeros have height <=4.
out={}
for n in [6,7,8]:
 P=add(vals,n);Z=add([(k,k*(k-1)//2)for k in range(5)],67-6*n)
 out[n]=(24*n-max(a for a,b in P if(94-a,33-b)in Z))//2
assert out=={6:38,7:47,8:56},out
n=7;L=F(-20*n+8*out[n],20)
V=n+F(2*15*16,400)-F(n*n*24+(200-24)+96,400)
assert (L,V)==(F(59,5),F(229,50))
for u in range(5):
 Z=16+F(u,2)-F((10+u)**2,64)
 assert Z<=15 and L*L>2*Z*V
print("PASS Fano incidence classes, 21 oriented pairs, complete six-private moments",out,"and covariance",L,V,L*L-2*15*V)

```
