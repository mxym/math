# Exact triangle-line allocation excludes V=6 at n=1605,g=54

Research progress, 2026-12-20. Zhang, Yongxian. Conditional endpoint exclusion only.

Write c=(57/130,1826/4095,809/1365), U=18, V=6, delta=12, B=300/13. In the notation of [the g=53 proof](2026-12-20-endpoint-g53/README.md) the six counts z,w,a,b,p,q record 0,1,2 adjacent,2 opposite,3,4 active corners. Retain sum t=4V; L=a+2p+4q marks adjacent pairs and O=b+p+2q counts opposite switched pairs, with multiplicity. E is the number of V-pairs sharing two U: max(0,a+b+3p+6q-binomial(V,2))<=E<=floor(V/2). The E partners are the only possible duplicates and both repeated switched pairs have opposite centers on the U. Thus precisely O-E unordered V pairs have opposite centers in a shared U.
**These O-E pairs have disjoint core squares.** At opposite corners 0 and 2 of U the inverse doubles have respective cores {p0,A3,A0,y0} and {p2,A1,A2,y2} in the notation of the g=53 proof. The two y are not any U vertex or cap: they have no U-neighbors, by their own K plus the outside opposite corner that already sees two K tips. Furthermore A1 is outside K0: it meets two U sites, whereas each of the two other cap tips of K0 meets only one U site, and A1 is neither of the central A0,A3 nor a U point. As A1 sees the K0 tip p1, it cannot also see K0 core y0. It does touch y2, so y0!=y2. Hence the core sets are disjoint. Such pairs can share no triangle line (two sides in a 3-point triangle have a common point).
**Two distinct V squares share at most one triangle line.** If they share just one core x, each common line must pass through x. Two such axes would put both squares in the same rooted cell at x, impossible since a nongrid four-cell has at most one degree-two point. If they share two core sites, those sites must be a shared side xy: two nonneighbors determine a unique square. The common side already provides one common axis at x and y; any other common line must pass through x or y and would again give the same two axes there. More shared sites also determine the same square. Thus sum over active lines T of binomial(k_T,2)<=binomial(V,2)-O+E, with k_T all V-side occurrences on T.
**Local option list.** On a T supporting V sides, sort their three multiplicities v_0>=v_1>=v_2>=0. Write m_i for the respective U-side counts, and l_i for the number of U on that side active at both ends. Each V uses any fixed line at most once, hence 1<=k=sum v<=V. Also v_0+v_1<=6, since at their common endpoint the given axis can join only six other axes and there is at most one V in each such cell. For side i let j,k denote the other two side labels (not k_T). Switching the V sides j and k at the two endpoints of side i gives two sets of v_j and v_k distinct U sides, whose intersection is exactly l_i. Consequently
0<=l_i<=min(v_j,v_k),  m_i>=v_j+v_k-l_i.
All m_i+v_i have the same parity. At the common endpoint of sides i,j there are m_i-v_j and m_j-v_i unmatched incidences on them. In each cell pair the unmatched corners as described in [the extra-eight note](2026-12-20-endpoint-extra8/README.md) (one-flip gives its two adjacent zeros, zero-flip gives any matching of the four zeros). A pair that keeps this line's side contributes two to one number, a pair that reverses this line's sign contributes one to each. Thus the two numbers have the same parity. This proves the assertion at all three endpoints. For k_T=1, [the earlier single-side argument](2026-12-20-endpoint-v7.md) additionally requires m1+m2>=4. For each l and each common parity take minimal m (on this last singleton case distribute the requisite increment between coordinates 1 and 2 arbitrarily: all downstream totals depend only on m1+m2 here).
The number r of different V-core sites on T equals 2 when all V sides occupy the same edge and 3 otherwise. The line accounts for r0=2k-r repeated site occurrences, M=sum m U-side incidences, and h unmatched corner-axis incidences on its V sites. Precisely h=2(M-k) when r=3; when r=2 take i=0 the only nonempty side, then h=2m0+m1+m2-2k. Using minimum m gives necessary simultaneous lower bounds on M and h for its option. In a global profile sum k=4V, sum l=L, and sum binomial(k,2)<=the V-pair cap above. Retain the three additive quantities rep=sum r0, M=sum M, H=sum h. The unbounded knapsack in profiles covers every collection of such lines, without assuming realizability, and discards only profiles weakly worse in all three quantities at a fixed (k,L,pair budget). Smaller rep,M,H can only increase the allowed support y.
At a core x with t incident V, the 2t core-axis incidences use at least A(t) different graph lines, where A(t) is the least integer with binomial(A(t),2)>=t (again two axes support at most one V). Thus rep<=sum_x(2t_x-A(t_x)) with sum t_x=4V, 1<=t_x<=V for all used x. Enumerate all such t multiplicities, maximizing w=#V core sites, then intersect with w<=4V-ceil(2L/3) from the g=53 proof. The low-support bound gives ell<=min(floor(2delta/3),floor((4U-M)/7),floor(U/2)); the 7ell U-side incidences lie on V-free lines. H counts any unmatched corner at a V site at most twice, and their total Dv is even, so Dv>=2ceil(H/4). Consequently y<=w+floor((4delta+2ell-Dv)/4). Maximize the right side over all admissible profiles.
Finally Hcov>=max(0,99-y-floor(9g/10),ceil(2*(2079-9g-14*99-7y)/3)). The necessary charge is
(2z+w+b)c0+(w+2a+p)c1+(b+p+2q)c2 + 48V/91 +61L/1170 +2Hcov/13 + 2(1-1/32-c2)E .
Here w inside the first two coefficients means the one-active histogram count, not the core-support count. Separate E values are explicitly iterated, not minimized before computing the shared-pair cap. Run python3 hist_lines.py 6 with line_budgets.py in the same directory (stdlib). Result: 0 survivors; exact least charge 4541/195 > 300/13 = 4500/195 by 41/195. No claim about V<=5 follows. SHA256 line_budgets.py 64c10320d87ac1d7f597ebe9800446e8202cb87dc27cc3c3c58b6bcaf2cba819; hist_lines.py bc244ac7af3f4729936c6c21fe6bd737f0490ce4c810aa223ecfc9bf662fe496.

**Simpler proof variant.** In the replay, replace `top=comb(V,2)-opp+E` by `top=comb(V,2)`. The resulting strict relaxation again gives zero survivors and exactly the same minimum, 4541/195. Thus neither the classification of pairs with opposite centers nor their core disjointness is needed for the exclusion; it suffices that two distinct V squares share at most one triangle line. The original stronger option is retained for possible use at other V values.

## `line_budgets.py`

```python
"""Unlabelled graph-line budgets for the endpoint, not an enumeration of graphs."""
from functools import lru_cache
from math import comb,ceil
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
@lru_cache(None)
def options(V):
 # k=number of V sides on one triangle. d=number of repeated core-site occurrences on that line.
 ans=set()
 for c,b,a in combinations_with_replacement(range(V+1),3):
  v=(a,b,c);k=sum(v)
  if not k or k>V or a+b>6:continue
  r=2 if b==0 else 3;d=2*k-r
  for l in product(*(range(min(v[(i+1)%3],v[(i+2)%3])+1)for i in range(3))):
   # l_i=double-active incidences across side i (0 if not contributing here)
   lo=[v[(i+1)%3]+v[(i+2)%3]-l[i] for i in range(3)]
   for par in (0,1):
    m=[lo[i]+((lo[i]+v[i]-par)%2)for i in range(3)]
    # left/right lower parity extrema; single V on the line demands m1+m2>=4.
    if k==1 and m[1]+m[2]<4:m[1]+=4-m[1]-m[2]
    um=sum(m)
    # number of unmatched U corner incidences on this T at participating V sites
    unmatched=2*(um-k) if r==3 else 2*m[0]+m[1]+m[2]-2*k
    ans.add((k,d,comb(k,2),sum(l),um,unmatched))
 ret=[]
 for t in sorted(ans):
  if not any(s[:4]==t[:4] and s[4]<=t[4] and s[5]<=t[5] and s!=t for s in ans):ret.append(t)
 return tuple(ret)
@lru_cache(None)
def profiles(V,L,cap):
 # key: (used V sides, observed adjacent-active pairs, used unordered V-pairs)
 # Pareto minimize (line repetitions, U side incidences, V-root unmatched corner-axis incidences).
 # Fixed total V <= 7 (small integers).
 rows={(0,0,0):[(0,0,0)]}
 def add(key,v):
  b=rows.setdefault(key,[])
  if any(all(w[i]<=v[i]for i in range(3))for w in b):return
  b[:]=[w for w in b if not all(v[i]<=w[i]for i in range(3))]
  b.append(v)
 for k,d,o,l,m,h in options(V):
  for u in range(4*V-k+1):
   for j in range(L-l+1):
    for q in range(cap-o+1):
     for dp,mp,hp in rows.get((u,j,q),[]):
      add((u+k,j+l,q+o),(dp+d,mp+m,hp+h))
 return tuple((d,m,h,q)for q in range(cap+1)for d,m,h in rows.get((4*V,L,q),[]))
@lru_cache(None)
def wmax_from_repeat(V,rep):
 # For v_x distinct axes pairs, at least a(v_x) distinct axes at any core x.
 def a(t):
  for j in range(2,8):
   if comb(j,2)>=t:return j
 q={(0,0):0}
 for i in range(4*V):
  for (n,unused),w in list(q.items()):
   for t in range(1,min(V,4*V-n)+1):
    rr=unused+2*t-a(t)
    if n+t<=4*V:q[n+t,rr]=max(q.get((n+t,rr),0),w+1)
 return max([w for (n,r),w in q.items()if n==4*V and r>=rep]or[-1])
def Y(V,D,L,opp,E):
 U=V+D
 if not V:return D+min(4*U//7,U//2)//2
 top=comb(V,2)-opp+E
 if top<0:return -100
 rows=profiles(V,L,comb(V,2));vals=[]
 for rep,m,hm,pair in rows:
  if pair>top:continue
  ell=min(2*D//3,(4*U-m)//7,U//2)
  if ell<0:continue
  Dv=2*ceil(F(hm,4))
  w=min(4*V-ceil(F(2*L,3)),wmax_from_repeat(V,rep))
  vals.append(w+(4*D+2*ell-Dv)//4)
 return max(vals or[-100])

```

## `hist_lines.py`

```python
from itertools import product
from fractions import Fraction as F
from math import comb,ceil
from line_budgets import Y
c=[F(57,130),F(1826,4095),F(809,1365)]
def calc(G,V, extras=True):
 d=9*G-474; U=d+V; keep=[]; best=1000
 for z in range(U+1):
  for w in range(U+1-z):
   for a in range(U+1-z-w):
    for b in range(U+1-z-w-a):
     r=U-z-w-a-b; q=4*V-w-2*a-2*b-3*r; p=r-q
     if q<0 or p<0:continue
     # z,w,a,b,p,q : t0,1,2adj,2opp,3,4
     pairs=a+b+3*p+6*q; E=max(0,pairs-V*(V-1)//2)
     if E>V//2:continue
     L=a+2*p+4*q;
     op=b+p+2*q
     for ee in range(E,V//2+1):
      y=Y(V,d,L,op,ee)
      if y<0:continue
      hc=max(0,99-y-(9*G//10),ceil(F(2,3)*(2079-9*G-14*99-7*y)))
      ns=(2*z+w+b,w+2*a+p,b+p+2*q)
      cost=sum(u*v for u,v in zip(c,ns))+F(48,91)*V+F(2,13)*hc+F(61,1170)*L+2*(1-F(1,32)-c[2])*ee
      best=min(best,cost)
      if cost<=F(300,13):keep.append((z,w,a,b,p,q,ee,L,y,hc,cost))
 return len(keep),best,keep
if __name__=='__main__':
 import sys
 for v in map(int,sys.argv[1].split(',')):
  r=calc(54,v);print(v,r[0],str(r[1]),round(float(r[1]),5),r[2][:2],flush=True)
```
