# An unconditional weighted tariff on high-angle 020 pairs and opposite cost-28 directions

In any selected family of n physical true020 lines on the final rank-38 palette, with b-sum B, the total following nonnegative weighted (pair,physical square,assigned private site) incidences is at least 408240+1080(n−5922)+72B. Unlike the no-high subfamily argument, high angles are **permitted at every stage** and no deletion or maximum square occupancy is assumed.

For an aligned physical pair on Q with real product a and j opposite sites, assign weight j on a=6, j+2(a−6) on a≥7, and zero otherwise. Count this pair once for each corner and each outside private neighbor **occupied by both fields with the corner-opposite sign**; these are the very same square/private labels as before. The j term is counted once per qualifying flag, not once more separately as a difference-line count. By no024/no018 the possible high weights are 3 or 4 at a=7 (one or two opposite sites; no genuine026 rules out j=0), and 6,8,12,14 at a=9,10,12,13 (unit short difference, so j=0). The product-six weight corresponds to actual nonunit norm28 difference lines with one or two doubles.

Fix any corner/private 5-site square key with m occupants, with their common orientation. The displayed integer functionals for m=9,10,11,12 prove O+||Σ f||²−6m²−14m≥9,20,31,49 respectively. Here O=Σ_{pairs}j, with contact columns as in a82c7827e4965fce53606ea6e624949f7e9732f3; *no inequality assuming low pairs* is input. Since ||Σ f||²−6m²−14m=Σ_pairs 2(a−6), terms at a≤5 can be discarded on the right as their individual contribution j−2(6−a) is nonpositive. For d=6−a=1,2,3,4 this follows from the translated-double proof in that source; for integer d≥5 at most floor((28+2d)/4) doubles fit, ≤2d. Thus the nonnegative tariff is at least the four stated numbers. For m≥12, sum the m=12 certificate on all 12-subsets. Each unordered pair occurs C(m−2,10) times, so the tariff is ≥49m(m−1)/132. This is ≥9(m−8) for all real m since 49m²−1237m+9504 has negative discriminant. For 9,10,11 it also follows from the particular values; for m≤8 the bound is trivial. Summing 9(m−8) at each of the 40 available corner/private sites per physical square, noting that each line on a square enters 8 of those keys, yields 72Σ_Q m_Q−2880·2079=408240+1080(n−5922)+72B. The certificate does not upper-bound the first part by the 10/9/10 no-high stock in a full family containing high pairs; those root-key count corrections must be charged separately before any full contradiction.

```python
from itertools import combinations

from collections import Counter

def probe(m,ctype=0):
 root=[1,-1,1,-1,-1];n=len(root);E=[(0,1),(1,2),(2,3),(0,3),(0,4)];A=[set()for _ in root]
 for i,j in E:A[i].add(j);A[j].add(i)
 ps=list(combinations(range(n),2));left=[2-(j in A[i])-len(A[i]&A[j])for i,j in ps]
 C=[];vals=[];op=[];both=[];R=[99-n,10*m-root.count(1)*m,10*m-root.count(-1)*m]+[14-len(a)for a in A]+[m*(4-(len(a)))for a in A]+left
 for mask in range(1<<n):
  sites={i for i in range(n)if mask>>i&1}
  if any(w==0 and i in sites and j in sites for w,(i,j)in zip(left,ps)) or any(len(sites&a)>2-(i in sites)for i,a in enumerate(A)):continue
  for p in range(m+1):
   for t in range(m+1-p):
    if any((root[i]>0 and p) or (root[i]<0 and t)for i in sites):continue
    C.append([1,p,t]+[int(i in sites)for i in range(n)]+[((p if root[i]<0 else t) if i in sites else 0)for i in range(n)]+[int(i in sites and j in sites)for i,j in ps]);vals.append((p-t)**2);op.append(p*t);both.append(min(p,t))
 ub=[vals];bu=[20*m+6*m*(m-1)-n*m*m]
 dual={9:[0,0,1,-2,-2,-6,-2,-6,2,3,4,3,5,4,0,4,8,8,0,-8,8,12,-8],10:[0,0,1,-2,-2,-6,-2,-6,2,3,4,3,5,4,0,4,8,8,0,-8,8,12,-8],11:[-1,0,2,-1,-1,-5,-1,-8,1,3,3,3,6,3,0,3,10,7,0,-10,7,14,-10],12:[-1,0,2,-1,-3,-5,-3,-11,1,4,3,4,7,5,0,5,13,9,0,-15,9,17,-15]}
 d=dual[m]; dot=lambda a,b:sum(x*y for x,y in zip(a,b))
 assert len(d)==len(R)==23 and min(o+v-dot(d,c)for o,v,c in zip(op,vals,C))>=0
 c=dot(d,R)+n*m*m-6*m*m-14*m
 assert c=={9:9,10:20,11:31,12:49}[m]
 print(m,len(C),c)
for m in [9,10,11,12]:probe(m)
assert 1237**2-4*49*9504<0
print('PASS unconditional multi-size high-angle tariff.')

```


Independent exact JavaScript enumeration reproduced the four integer lower bounds 9,20,31,49, with 133,151,170,190 locally admissible contact states, respectively, and minimum column slack zero in each size. The extrapolating quadratic has discriminant −332615. The statement is a full-family necessary demand; no unconditional supply contradiction is asserted yet.
