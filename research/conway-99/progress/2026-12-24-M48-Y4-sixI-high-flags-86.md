# Six-point I: complementary high contacts form a matching; the four-zero inventory is impossible
Zhang, Yongxian

On the specified no-Fano rank-42 M48/Y4 face with six-point I, use the physical bins, signs and notation from the [88-flag theorem](https://github.com/mxym/math/commit/5e76a754b4550411ecb53b3efa71d95b0f1caad9). This note excludes z=4 zero-high hosts and bounds the six-point-I total by **86** high flags. It does not exclude z=5 or the 13-point I alternative.

### 1. Even eight 3I hosts cannot all meet a 4I host in one

Recall the 4I host C=W∪{o}∪(17 X), the two missed I points S, and the b∈{1,2,3,4} available sites of W. Every low two-high partner comprises both S sites, one of the b W sites, and 19 of at most 54−b X sites outside C and away from S. The point o∈O sees both S, no W, and therefore no other O because d_I(o)−d_O(o)=2. Its twelve X neighbors are outside C. For either s0∈S the adjacent pair o,s0 has exactly one common neighbor, so at most two of these twelve are disqualified by adjacency to S. Thus between j=10 and 12 **eligible** X seats are neighbors of o. In eight putative low partners their positive sum Y has Y(o)=0 and AY(o)=32, of which 16 comes from S. In the eligible o-neighbor X seats the total is exactly 16, and in the remaining at most 54−b−j X seats it is 136. Because all partners share both S, their true square is 8·8²+14·8=624. But
`2·8²+Q(8,b)+min_{10≤j≤12}[Q(16,j)+Q(136,54−b−j)]`
is respectively 656,636,638,644 (Q is the integral equal-distribution squared sum). Consequently a 4I host has at most **seven** two-high low partners. In particular for z≤5 every two-high host takes exactly 3I, no O and 19X: a 4I host cannot pay 13 low contacts, and larger I occupancy was already excluded.

### 2. A common physical root vector, and a matching between complementary triples

Fix one such two-high host C and P=I∩C. The [Hoffman cut](2026-12-24-M48-Y4-K4-22-local-root-code.md) has its actual 22-by-77 exterior adjacency B, with BBᵀ=12 Id+2J. Let s_ext denote s restricted to the 77 sites outside C and p=1_P on C. Because s is charge one, Bs_ext=−4p−2·1. The physical vector w=3s_ext+Bᵀp consequently satisfies Bw=0. Its square is 3 w·s_ext=3(3·20−18)=126 (s_ext²=23−3). Thus g=w/√21 has square six.

For a high-contact (eight-point overlap) two-high partner D, U=C∩D, V=D minus C, the established true root is r_D=(3·1_V+Bᵀ1_U−2·1)/√21, with square two; any two distinct high roots from two hosts have dot at most one, directly from the rooted pair formula and the triple-eight theorem. In the numerator of g·r_D the row-space parts vanish since Bw=0. With t=|P∩D|, the identity B1_V=4(1−1_U) gives
`g·r_D = [3(3−t)+4(3−t)]/7 = 3−t.`
If the I triple of D is complementary to P, then g·r_D=3. Two such high partners D,E would have ||r_D+r_E||²≤6 and g·(r_D+r_E)=6. Cauchy forces equality r_D+r_E=g. At any exterior site x∈I minus P, both D,E contain x and have no neighbor there among their traces in C. Their unnormalized coordinates are each 3−2=1, whereas w(x)=3+|N_C(x)∩P|≥3. This is impossible. Therefore between any two complementary footprint classes the intersect-eight pairs form a matching. This lemma requires only that the considered hosts have 3I/0O/19X; no assumption on the other hosts is made.

### 3. A simultaneous three-class inequality

Take complementary classes of sizes m,n with respective positive X-indicator averages A,B. Let h be their number of high cross pairs. The matching gives h≤min(m,n). On the **same 76 X sites**, put W=A+B−(1/2)·1_X. Using internal X intersections five and cross X contacts one or eight,
`||W||²=−7+14/m+14/n+14h/(mn) ≤ rho=−7+14/m+14/n+14/max(m,n).`
In particular the number of low cross contacts is both at least mn−min(m,n) and at most floor(mn/2)+m+n from the preceding theorem. For 6,6 the upper square is zero, so precisely six high cross edges form a perfect matching and the sum of all twelve full host indicators is literally 3(1+s).

Every external I triple R meets one of the two complementary triples in one point and the other in two. Let a∈{m,n} be the size of the side it meets in one. If the R class has r hosts with mean X indicator V, it can have low edges only to that single a-side. The two footprints determine a unique missing p; the preceding bound of two per host at that p gives at most 2 min(r,a) low edges between them. Write e for their actual count. Because A,B have separate I contributions one and two, their X dots with V sum to 13−7e/(ra). Hence
`W·(V−(1/4)·1_X) = 7/2 − 7 e/(ra).`
The other centered squared norm is 1/4+14/r. A necessary inequality for **every** external class and every complementary pair is
`[max(0,7/2−14/max(a,r))]² ≤ (1/4+14/r) rho.`
The test uses the actual a-side, not the larger side unless that is the side with one-point I intersection.

An optional additional cross-family check in the verifier: write Z for the sum of the z zero-high host indicators and let e_m,e_n count its low contacts to the two classes. W vanishes on I and O when interpreted as the full neutral A_full+B_full−(1+s)/2; thus it is orthogonal to 1,s. Its dot with Z is 7(z−e_m/m−e_n/n). The preceding theorem gives ||Z_perp||²≤3z²+14z, and hence 49[max(0,e_m/m+e_n/n−z)]²≤(3z²+14z)rho. The maximum total e_m+e_n over the two finite integer intervals supplies a valid, independent bound for that pair.

### 4. Complete integer coverage when z=4

There are M=44 hosts in the 3I/19X family; per-host required internal low count L=9. The previous two-family energy inequality at z=4 yields at most 132 cross-to-zero low contacts, requiring at least U=220 internal low edges. The same elementary packing bound caps every footprint class at 18, so a single complementary pair cannot accommodate M.

The standard-library verifier visits all t=2,…,10 and all complementary footprint selections up to permutations of six site labels. For every one, it ranges over **all** integer group sizes (1..18) summing to 44. It prunes a size only by the already proved necessary bounds: individual missing-label caps, complementary-pair upper/lower edges (including the new matching), and the displayed three-class squared inequality in both directions for every already placed pair. It sums upper bounds on U from complementary contacts and from each missing-p connected component exactly as in the preceding theorem, and checks whether 13M≤2U+e_cross can possibly hold. No combination survives.

For a separate audit of the strongest old bottleneck: before applying the cross-group squared inequality, the only footprint orbit capable of 220 low edges after the matching and the old edge budgets is represented by (7,11,21,25) in the preceding binary-mask convention. Its groups have three different missing labels each, capacities 2 min(r,a) per external live class. With each group at least three from its opposite partner requirement, exactly 4522 compositions obey the single complementary caps; 988 have a naive low upper bound at least 220. The verifier separately enumerates these 988 and checks that none passes the new squared inequality. (This supplementary orbit check is not needed for the full-domain verifier.)

Therefore z≥5 on the entire six-point-I subcase, giving **at most 86 high flags**. This remains a partial result on the full rank-42 problem.


## Exact standard-library verifier

```python
from itertools import combinations,permutations
from collections import Counter
from functools import lru_cache
import sys,math
P=sorted(a for a in range(64) if a.bit_count()==3 and a<63^a)
def pm(a,p):return sum(1<<i for i in range(6) if a>>p[i]&1)
ps=[{a:min(pm(a,p),63^pm(a,p)) for a in P} for p in permutations(range(6))]
@lru_cache(None)
def adm(m,n,a,r):
 # [7/2-14/max(a,r)]² <= (1/4+14/r) * 7[-mn+2m+2n+2min(m,n)]/(mn)
 D=-m*n+2*(m+n+min(m,n));c=max(a,r)
 return D>=0 and 7*max(0,c-4)**2*m*n*r<=(r+56)*D*c*c
@lru_cache(None)
def ce(m,n,z):
 D=-m*n+2*(m+n+min(m,n))
 return max((i+j for i in range(z*m+1) for j in range(z*n+1) if 7*max(0,i*n+j*m-z*m*n)**2<=(3*z*z+14*z)*D*m*n),default=-1000)
def solve(z):
 M=48-z;L=13-z
 Emax=max(e for e in range(M*z+1) if 49*(2*e-z*M)**2<=(3*z*z+14*z)*(7*M*M-308*M+28*e))
 tot=Counter()
 for t in range(2,min(11,M//4+1)):
  if M<4*t*(L-2*min(3,t-1)-2):continue
  seen=set()
  for aa in combinations(P,t):
   if aa in seen:continue
   seen.update(tuple(sorted(p[a] for a in aa)) for p in ps)
   A=tuple(s for a in aa for s in (a,63^a))
   edge=[(i,j,63^(A[i]|A[j])) for i in range(2*t) for j in range(i) if (A[i]&A[j]).bit_count()==1]
   deg=[len({p for i,j,p in edge if i==k or j==k}) for k in range(2*t)]
   comps=[]
   for bit in range(6):
    ee=[(i,j) for i,j,p in edge if p==1<<bit];rem=set(i for x in ee for i in x)
    while rem:
     g=set([rem.pop()]);b=0
     while b!=len(g):
      b=len(g);g|={v for i,j in ee if i in g or j in g for v in (i,j)}
     rem-=g;comps.append(tuple(g))
   options=[];mins=[]
   for i in range(0,2*t,2):
    li=L-2*deg[i];lj=L-2*deg[i+1];opt=[]
    for m in range(max(1,lj),19):
     for n in range(max(1,li),19):
      K=m*n//2+m+n
      if K<max(m*li,n*lj,m*n-min(m,n)):continue
      opt.append((m,n))
    if not opt:break
    options.append(opt);mins.append(min(m+n for m,n in opt))
   if len(options)!=t:continue
   cnt=Counter();best=-1;samples=[];sizes=[0]*(2*t)
   def rec(j,N):
    nonlocal best
    if j==t:
     if N:return
     cnt['joint']+=1
     comp=sum(sizes[i]*sizes[i+1]//2+sizes[i]+sizes[i+1] for i in range(0,2*t,2))
     # also no more than mn cross contacts
     comp=sum(min(sizes[i]*sizes[i+1],sizes[i]*sizes[i+1]//2+sizes[i]+sizes[i+1]) for i in range(0,2*t,2))
     cap=comp+sum(min(sum(sizes[i] for i in g),2*(sum(sizes[i] for i in g)-max(sizes[i] for i in g))) for g in comps)
     ecross=min(Emax,sum(ce(sizes[i],sizes[i+1],z) for i in range(0,2*t,2)))
     if 2*cap+ecross<13*M:return
     cnt['survive']+=1;best=max(best,2*cap+ecross);ss=tuple(sizes)
     if len(samples)<4:samples.append(ss)
     return
    i=2*j
    for m,n in options[j]:
     if m+n>N-sum(mins[j+1:]) or m+n<N-36*(t-j-1):continue
     sizes[i:i+2]=m,n;ok=True
     for p in range(0,i,2):
      for k in (i,i+1):
       aa0=int((A[k]&A[p]).bit_count()!=1)
       if not adm(sizes[p],sizes[p+1],sizes[p+aa0],sizes[k]):ok=False;break
      if not ok:break
      for k in (p,p+1):
       bb0=int((A[k]&A[i]).bit_count()!=1)
       if not adm(m,n,sizes[i+bb0],sizes[k]):ok=False;break
      if not ok:break
     if ok:rec(j+1,N-m-n)
   rec(0,M);tot.update(cnt);print('z',z,'t',t,aa,cnt,'max',best,samples[:1],flush=True)
 print('all',z,tot,flush=True); assert tot['survive']==0
assert min(2*64+sum(x*x for x in ([8//b+(i<8%b) for i in range(b)]+[16//j+(i<16%j) for i in range(j)]+[136//(54-b-j)+(i<136%(54-b-j)) for i in range(54-b-j)])) for b in range(1,5) for j in range(10,13))>624
solve(4)
def audit988():
 # Direct independent count in the only orbit hitting U>=220 before cross-group center tests.
 A=[u for a in (7,11,21,25) for u in (a,63^a)]
 E=[(i,j) for i in range(8) for j in range(i) if (A[i]&A[j]).bit_count()==1]
 # In this orbit the three r1 partners of each group have three distinct omitted p.
 assert all(len({63^(A[i]|A[j]) for j in range(8) if (A[i]&A[j]).bit_count()==1})==3 for i in range(8))
 def gen(N,j,prefix):
  if j==7:
   if N>=3:yield prefix+[N]
  else:
   for m in range(3,N-3*(7-j)+1):
    yield from gen(N-m,j+1,prefix+[m])
 pre=raw=kept=0
 for v in gen(44,0,[]):
  cs=[v[i]*v[i+1]//2+v[i]+v[i+1] for i in range(0,8,2)]
  if any(cs[i//2]<max(3*v[i],3*v[i+1],v[i]*v[i+1]-min(v[i],v[i+1])) for i in range(0,8,2)):continue
  pre+=1
  if sum(cs)+sum(2*min(v[i],v[j]) for i,j in E)<220:continue
  raw+=1
  if all(adm(v[i],v[i+1],v[i+int((A[i]&A[j]).bit_count()!=1)],v[j]) for i in range(0,8,2) for j in range(8) if i//2!=j//2):kept+=1
 print('separate perfect-orbit audit',pre,raw,kept)
 assert (pre,raw,kept)==(4522,988,0)
audit988()

```
