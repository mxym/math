from collections import Counter
from math import comb
from pathlib import Path
def types(p):
    for r in range(12):
        for a in range(max(1 if p else 8,r),23):
            for c in range(2,13-p-r):
                h2=3*(c-a)+r
                if not (0<=h2<=min(4,c)):continue
                if 3*a>comb(c+r,2)-max(c+r-6,0):continue
                if 3*a-2*r>comb(c,2)-max(c-6,0):continue
                # independent minimum over how many of the h2 and h3 edges must see a paired partner in the same full neighborhood
                need=max(0,2*c-12)
                cost=999
                for k in range(max(0,need-c+h2),min(h2,need)+1):
                    L=[(2,1)]*k+[(2,0)]*(h2-k)+[(3,1)]*(need-k)+[(3,0)]*(c-h2-need+k)
                    possible=[next((x for x in range(min(n,r)+1) if x+a-r>=n and 2*n-x+b<=c-1),999)for n,b in L]
                    cost=min(cost,sum(possible))
                if cost<=2*r:yield (a,r,h2)
# Count all unordered lists by adding a class in increasing multiplicity.
T=sorted(types(1),key=lambda x:(x[1],-x[0]));U=set(types(0));D=[Counter()for _ in range(13)];D[0][0,0,0,0]=1
for a,r,k in T:
    for d in range(1,13):
        for (A,R,K,z),f in D[d-1].items():
            if A+a<=80 and R+r<=44 and z+(not r)<=2 and K+k<=8:
                D[d][A+a,R+r,K+k,z+(not r)]+=f
hist=Counter()
for (A,R,K,z),freq in D[12].items():
    t=(88-A,44-R,8-K)
    if t in U:hist[t]+=freq
print('independent populations',sum(hist.values()),len(hist),flush=True)
from runpy import run_path
gen=run_path(str(Path(__file__).resolve().with_name("verify.py")))["populations"]
seen=Counter((t[0],t[1],t[4]) for t,*tail in gen((0,4,34,0,0)))
assert sum(hist.values())==330142 and len(hist)==29 and hist==seen
print('PASS: independent population counts for each singleton type')
