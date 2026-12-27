"""Exact finite core and blind-forest counts. Standard library only."""
from itertools import combinations, product
from collections import Counter
def bm(a):
 return sum(1<<i for i in a)
L=(53,77,83,106,154,166,169,212)
R=tuple(sum(((m>>i)&1)<<j for j,m in enumerate(L)) for i in range(8))
pairs=list(combinations(range(8),2))
Cs=[(a,b) for a in pairs for b in pairs if all(not (L[i]>>j)&1 for i in a for j in b)]
assert len(Cs)==20
for a,b in Cs:
 assert (L[a[0]]&L[a[1]]).bit_count()==(R[b[0]]&R[b[1]]).bit_count()==2
cells=Counter()
for vals in product(range(3),repeat=4):
 a,b,c,d=vals
 if a+b==a+c==b+d==c+d==2:
  cells[vals]=2**vals.count(1)
assert sum(cells.values())==18

# The proven 016 blind-forest components of positive edge size: P2,P3,P4,claw.
comps=(((2,1),1),((2,5,2),2),((2,5,10,4),3),((14,1,1,1),3))
def boards():
 for ns in product(range(6),repeat=4):
  if sum(n*e for n,(C,e) in zip(ns,comps))!=5:continue
  A=[]
  for n,(C,e) in zip(ns,comps):
   for _ in range(n):
    k=len(A);A.extend(v<<k for v in C)
  if len(A)<=11:yield ns,tuple(A+[0]*(11-len(A)))
def b2(d):return d*(d-1)//2
def solve(A,mode):
 # Mode 3: no G point with >=4 H neighbors. Mode 4: one G has degree 4.
 W=(1<<11)-1; deg=[a.bit_count() for a in A]
 budget=9-sum(map(b2,deg))
 if mode==4 and budget<6:return 0,0,0,[]
 covers=[]; hasI=False
 for Q in combinations(range(11),4):
  S=bm(Q); rest=W^S
  if any(A[i]&rest for i in range(11) if rest>>i&1):continue
  hasI=True
  cand=set()
  for p in Q:
   d=deg[p]
   if A[p]&S:continue
   for z in (1,2): # positive H sites of the original pair
    if z==2 and any(A[j]&S for j in Q): continue
    if z==1 and not any(deg[j]==0 for j in Q if j!=p):continue
    if any(deg[i]>z for i in range(11) if A[p]>>i&1):continue
    for u in range(z+1): # z exceptional high points also adjacent p
     if 6-z-d+u>3:continue
     need=max(0,9-2*z-d+u)
     if need>mode or b2(need)>budget:continue
     cand.add(p)
  if cand:covers.append((S,bm(cand)))
 L0=3*sum(d==2 and all(deg[j]==1 for j in range(11) if A[i]>>j&1) for i,d in enumerate(deg)) if hasI else 0
 # At most two genuine inverse pairs per admissible (h,p); a leaf globally <=1.
 # If mode 4 and a degree-two p is allowed, there can only be one possible g.
 # If budget=9 then W is five disjoint edges (no independent seven-set).
 leaf=bm(i for i,d in enumerate(deg) if d==1)
 d2m=bm(i for i,d in enumerate(deg) if d==2)
 Hlim=tuple(2+d for d in deg)
 pairlim={(i,j):2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count() for i,j in combinations(range(11),2)}
 best=0; witness=()
 def rec(start,sel,leaves,count):
  nonlocal best,witness
  price=leaves.bit_count()+count
  if price>best:
   best=price;witness=tuple(i for i,S in sel)
  if len(sel)==8:return
  for v in range(start,len(covers)):
   S,c=covers[v]
   if any((T&S).bit_count()>2 for _,T in sel):continue
   if any(1+sum((T>>i)&1 for _,T in sel)>Hlim[i] for i in range(11) if S>>i&1):continue
   if any(1+sum((T>>i)&(T>>j)&1 for _,T in sel)>pairlim[i,j] for i,j in combinations(range(11),2) if ((S>>i)&(S>>j)&1)):continue
   rec(v+1,sel+[(v,S)],leaves|(c&leaf),count+2*(c&~leaf).bit_count()-(c&d2m).bit_count()*(mode==4))
 rec(0,[],0,0)
 return L0,best,len(covers),witness
if __name__=='__main__':
 vals=[]
 for ns,A in boards():
  r=[solve(A,m) for m in (3,4)]
  print(ns,[(tuple(x[:3])) for x in r])
  vals+= [x[0]+x[1] for x in r]
 assert len(vals)==14 and max(vals)==18
 print('PASS: 20 cross-free cuts, 18 cell selections; 7 blind forests / 14 high-degree modes; cap 18')
