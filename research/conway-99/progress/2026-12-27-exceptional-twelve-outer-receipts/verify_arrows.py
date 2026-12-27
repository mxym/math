from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from collections import Counter
B=run_path(str(Path(__file__).with_name('verify.py')))['BOARDS']
check=[]
for typ,num,blocks,matching in B:
 zedge=[(7+a,7+b) for a,b in matching if not (blocks[a]&blocks[b])]
 assert len(zedge) in (0,1)
 if not zedge:continue
 A=[0]*25
 for j,mask in enumerate(blocks):
  A[7+j]=mask
  for i in range(7):
   if mask>>i&1:A[i]|=1<<(7+j)
 for i,j in matching:
  a=7+i;b=7+j;A[a]|=1<<b;A[b]|=1<<a
 pc=int.bit_count; cand=bad=0
 T=[(set(P),sum(1<<x for x in P)) for P in combinations(range(7),3)];Z=[sum(1<<x for x in N)for N in combinations(range(7,25),5)]
 # Pre-reject pair conflicts independently from row inequalities.
 forbidden=[sum(1<<j for j in range(25) if j!=i and pc(A[i]&A[j])>=2-(A[i]>>j&1)) for i in range(25)]
 for pts,s in T:
  if any(forbidden[i]&s for i in pts):continue
  for neg in Z:
   m=s|neg
   if any(forbidden[i]&m for i in range(25)if m>>i&1):continue
   if any(pc(A[i]&m)>2-(m>>i&1) for i in range(25)):continue
   cand+=1
   for a,b in [zedge[0],zedge[0][::-1]]:
    if not(A[a]&s) and not(m&(1<<a|1<<b)) and pc(A[b]&s)==1:bad+=1
 check.append((typ,num,cand,bad))
assert check==[('T1',5,21,0),('T2',18,30,0)],check
# Exhaust directed graphs on <=4 positives, unique orientation per unordered pair.
for m in range(2,5):
 edges=list(combinations(range(m),2));M=0
 for s in product((0,1,2),repeat=len(edges)):
  arr=[e if c==1 else e[::-1]for e,c in zip(edges,s) if c]
  pay=[p for p,q in arr];re=[q for p,q in arr]
  if len(set(pay))<len(pay) or set(pay)&set(re) or any(n>=3 for n in Counter(re).values()):continue
  M=max(M,len(arr))
 assert M=={2:1,3:2,4:2}[m]
assert 6*21-14*(3+2)==56 and 6*21-14*(3+3)==42
print('PASS: directed path and three incoming arrows forbidden; maximum b1 inverse 2; rare star masks',check)
