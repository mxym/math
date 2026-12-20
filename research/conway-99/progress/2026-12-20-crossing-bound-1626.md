# Unmatched corner pairs on blue-active axes exclude n=1623

Research progress, 2026-12-20. Zhang, Yongxian.

Theorem: in a putative SRG(99,14,1,2), n≥1626, P≤844 and the number of induced hexagons is at least 210912 (using n+3P=4158 and the [induced hexagon identity](2026-12-20-crossing-bound/README.md) 209286+n). Existence is undecided. No rank or symmetry assumption. Prior result: [n≥1623](2026-12-20-crossing-bound-1623.md), n divisible by three. Inputs: eight-flag balance, root pairing and low-root side budget, 2/7/13 covered-point table, and the [joint grid packing](2026-12-20-joint-packing-1623.md) 3T+I≤2g.

**Red and blue cells.** At any root x having a V, draw the simple blue graph on the seven axes: one edge for each V through x. For an axis-pair cell, if it has unmatched U occurrences at x, call it red. The pointwise flip classification gives a red cell either zero flips (four unmatched U) or one flip (two unmatched U). It cannot be blue: a blue cell has touching flips, exactly one V and its one opposite matched U. Distinct red cells contribute disjoint unmatched U occurrences at x; each occurrence has a unique axis pair. Put D_x=u_x−v_x. Mark an axis at x iff its blue degree is positive AND some red cell uses that axis; s is the number of marked axes (not the multiplicity of red U on them).
Let a count axes of positive degree, v=v_x, and q=binom(a,2)−v, the number of unordered pairs of active axes not already joined by a blue edge. The number C of red cells at x obeys
C≥s−min(floor(s/2),q).
Proof: assign each marked axis to just one red cell using it. At most two axes are assigned to one cell. If b cells receive two, they use 2b different assigned axes, and those cells are b distinct nonblue unordered pairs among the a active axes. Thus b≤min(floor(s/2),q); at least s−b distinct red cells are used. This argument does NOT match all intersecting red edges or double-count them. Therefore D_x≥2C.

**Exact mark transfer to lines.** At a line with sorted side V-counts v_i and U-counts m_i, k=sum v_i and M=sum m_i, the corner opposite i has blue degree d_i=k−v_i on this axis. The total unmatched count on that axis at that corner is exactly M−m_i−d_i: each local V has its own opposite U on the same two axes, so remove precisely d_i matched U among the incidences on the two incident graph edges. Thus s_T counts precisely those i with d_i>0 and M−m_i>d_i. Every marked axis at every root occurs once on its defining line. No k=0 line is charged in this ledger.

**Two elementary integer certificates.** Let (scale,p(0),...,p(6),B,A,E) be either (28; 0,14,11,10,9,8,7; 11,9,2) or (18; 0,9,6,5,5,4,4; 6,4,2). For any blue core with degrees d_j and s marks,
sum p(d_j)−B s≥scale·(1−D_x/4).
It suffices to check 2(sum p−Bs)≥2scale−scale·(s−min(floor(s/2),q)) by the previous lemma. Exhaust all nondecreasing sequences of 7 entries 0..6, positive even degree sum, with max≤a−1, and all s from 0 to a: 4162 instances including nongraphical sequences, so no graph realization theorem is needed.
On every k>0 line the matching certificate is
sum_i p(d_i)≤B s_T+A k+E M.
The same 58 base (v triple, parity) profiles as the [previous reciprocal charge](2026-12-20-joint-packing-1623.md) prove this: m_i≥max(v_j,v_l), all m_i+v_i same parity, and when v=(1,0,0), m1+m2≥4; use coordinatewise minimal choices once for each common parity. For the singleton, if both initially 1, at least one of m1,m2 is 3, and swapping the two equivalent endpoints lets us always increment m1; if both base entries are 2 no extra increment. Since B,E are positive, both M and the number of marked active corners are monotone as any m_i is increased, so all actual profiles are included.

**Sum.** The two marked-axis sums cancel, leaving scale(w−D_V/4)≤4AV+E(4U−7ell), because sum_{k>0}k=4V and the 7ell low-root side incidences all lie on k=0 lines. (Here D_V=sum_{v_x>0}D_x.) Insert y≤w+delta+ell/2−D_V/4. The first certificate gives y≤(11V+9delta)/7; the second y≤(12V+13delta)/9−5ell/18, for which dropping the negative ell term suffices. With h_cov≥min(13X−6T−5I), X=99−y, 0≤I≤T≤X, 3T+I≤2g, 3I−2floor(I/2)≤g, and h_cov+12V+2U≤9(2n−2772−8g), the attached integer-only replay excludes every g,V at n=1623. It does not even invoke the former nine-pair table to exclude the other cases. The old nine profiles have signed remaining budgets −55,−56,−44,−32,−33 at g55 and −25,−13,−14,−2 at g56. The new n=1626 endpoint has 42 arithmetic outer profiles under these particular tests, not 42 realizable graphs.

## `check_marked_axis.py`

```python
"""Two integer charges for roots and lines, including the 1623 endpoint. Python standard library."""
from itertools import combinations_with_replacement as cw
# scale, weight at a blue-active axis of each degree 1..6, cost per marked axis,
# cost per V-side, cost per U-side
BILLS=((28,(0,14,11,10,9,8,7),11,9,2),(18,(0,9,6,5,5,4,4),6,4,2))
def check():
 count=0;ln=0
 for ds in cw(range(7),7):
  a=sum(d>0 for d in ds);v=sum(ds)//2
  if not a or sum(ds)%2 or ds[-1]>=a:continue
  q=a*(a-1)//2-v
  for s in range(a+1):
   C=s-min(s//2,q)
   for scale,p,B,A,E in BILLS:
    assert 2*(sum(p[d]for d in ds)-B*s)>=2*scale-scale*C,(ds,s)
   count+=1
 for c,b,a in cw(range(7),3):
  v=(a,b,c);k=sum(v)
  if not k or a+b>6:continue
  deg=tuple(k-h for h in v)
  for parity in range(2):
   m=[max(v[(i+1)%3],v[(i+2)%3])for i in range(3)]
   m=[z+(z+v[i]-parity)%2 for i,z in enumerate(m)]
   if k==1:m[1]+=max(0,4-m[1]-m[2])
   M=sum(m);s=sum(d>0 and M-m[i]>d for i,d in enumerate(deg))
   for scale,p,B,A,E in BILLS:
    assert sum(p[d]for d in deg)<=B*s+A*k+E*M
   ln+=1
 print('root degree/mark profiles (including nongraphical sequences allowed):',count,
       '; line parity profiles:',ln)
def rows(n,include_failed=False):
 out=[]
 for g in range(232):
  d=n+9*g-2079;cap=9*(2*n-2772-8*g)
  if min(d,cap)<0:continue
  iso=max(i for i in range(100)if 3*i-2*(i//2)<=g)
  for v in range(cap//12+1):
   u=v+d
   y=min(99,(11*v+9*d)//7,(12*v+13*d)//9)
   X=99-y;h=min(13*X-6*T-5*I for T in range(min(X,2*g//3)+1)
     for I in range(min(T,iso,2*g-3*T)+1))
   gap=cap-12*v-2*u-h
   if include_failed or gap>=0:out.append((g,v,y,h,gap))
 return out
if __name__=='__main__':
 check();assert not rows(1623)
 old={(55,v)for v in range(9,14)}|{(56,v)for v in range(3,7)}
 print('previous nine pairs: (g,V,y upper,h lower, remaining budget)')
 for r in rows(1623,True):
  if r[:2]in old:print(r)
 for n in [1626]:
  good=rows(n)
  print('at n=',n, 'outer profiles',len(good))
  for g in sorted({r[0]for r in good}):print(g,[r[1]for r in good if r[0]==g])
```
