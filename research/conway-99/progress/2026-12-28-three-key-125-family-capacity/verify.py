from itertools import combinations
from functools import lru_cache
from math import comb
from pathlib import Path
import json
# Station classes: marked positives K, extra common positive C, common negative N, Y-only positive A,
# U-only positive B, Y-only negative X, U-only negative V, double zero Z.
Y=(1,1,-1,1,0,-1,0,0); U=(1,1,-1,0,1,0,-1,0); F=tuple(x-y for x,y in zip(Y,U))
T=range(8); pairs=list(combinations(T,2))
def comps(n,k):
 if k==1:yield (n,);return
 for a in range(n+1):
  for z in comps(n-a,k-1):yield (a,)+z
def num(v,d):return sum(x*y for x,y in zip(v,d))
def verify(t,a,lam):
 n=(3,4-a,18-t+a,a,a,t-a,t-a,74-t)
 assert sum(n)==99 and min(n)>=0
 rhs=[*n]+[0]*28+[4*comb(l,2) for l in n]+[2*n[i]*n[j] for i,j in pairs]+[0,0]
 assert len(lam)==len(rhs)
 minimum=10**30;counts=0
 for d in comps(14,8):
  p=tuple(sum(d[j] for j in T if ww[j]==1) for ww in [Y,U])
  when=(num(d,Y),num(d,U))
  h=sum(d[j] for j in T if F[j]==1)
  for i in T:
   if not n[i] or any(d[j]>n[j]-int(j==i) for j in T):continue
   if i==0 and d!=(0,0,6,0,0,0,0,8):continue
   if i not in (2,7) and d[0]:continue
   if when!=(-4*Y[i]-2,-4*U[i]-2):continue
   if not all(pp<=({1:1,0:3,-1:4}[ww[i]]) for pp,ww in zip(p,[Y,U])):continue
   if F[i] and sum(d[j] for j in T if F[j]==F[i]):continue
   if not F[i] and h>(2 if t==8 else 3):continue
   col=[int(x==i) for x in T]+[int(x==i)*d[z]-int(z==i)*d[x] for x,z in pairs]
   col+=[2*comb(d[x],2)+int(i==x)*d[x] for x in T]+[d[x]*d[z]+int(i==x)*d[z] for x,z in pairs]
   col += [int(F[i]==s)*sum(d[j] for j in T if F[j]==s) for s in (1,-1)]
   v=num(col,lam);assert v>=0
   minimum=min(v,minimum);counts+=1
 assert num(rhs,lam)<0
 return counts,minimum,num(rhs,lam)
def collisions(s,n):
 if n<=0:return 10**9
 x,r=divmod(s,n)
 return n*comb(x,2)+r*x
P=json.loads((Path(__file__).parent/'prices.json').read_text())
for t,a,n in ((8,2,184),(8,3,148),(9,3,218)):
 v=verify(t,a,P[str((t,a,0))]);assert v[0]==n
 print(t,a,v)
for c in (12,13,14):
 feas=[]
 for m in range(2,16):
  if 60-4*m<18-c:continue
  for n8 in range(m//2+1):
   for n9 in range(m*m//4+1):
    n10=comb(m,2)-n8-n9
    if n10<0 or (c>=13 and n10) or (c==14 and n9):continue
    if (14-c)*n8+(13-c)*n9+(12-c)*n10<collisions((18-c)*m,60-4*m):continue
    feas.append((m,n8,n9,n10))
 best=max(m for m,*q in feas)
 assert best=={12:8,13:4,14:2}[c]
 print('common negatives in the three keys, sample-independent occupancy upper',c,best)
print('PASS: marked positive intersection exactly three; four other positives disjoint; 016 matching, 018 triangle-free, triple-key occupancy <=8/4/2.')
