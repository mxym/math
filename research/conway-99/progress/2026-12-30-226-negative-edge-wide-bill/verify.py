from math import comb,ceil
from itertools import combinations
from collections import Counter
C=lambda n:comb(n,2)
B=lambda x,n:sum(C((x+i)//n) for i in range(n))
L=[max(0,C(m)-m+(21<=m<=23))for m in range(25)]
dv=[y-x for x,y in zip(L,L[1:])]
assert dv==sorted(dv)and min(dv)>=0
for m in range(25):
 d=B(2*m,24)+B(2*m,12)+B(20*m,60)-6*C(m)
 assert d>=16*m-264
m,r=divmod(2*7944,693)
assert (m,r,(693-r)*L[m]+r*L[m+1],32*7944-264*693)==(22,642,159012,71256)
assert 159012-6*693==154854 and ceil(71256/9)==7918
def test(parts):
 n=sum(parts);l=[i^1 for i in range(n)];r=list(range(n));start=0
 for d in parts:
  for i in range(0,d,2):
   j=start+(i-1)%d;k=start+i;r[j]=k;r[k]=j
  start+=d
 R=[(u,l[u])for u in range(n)if l[u]!=r[u]]+[(u,r[u])for u in range(n)if l[u]!=r[u]]
 E=set(R);four=sum(len({v for u,v in R if u==i}&{v for u,v in R if u==j})==2 for i,j in combinations(range(n),2))
 assert four<=n//2
 # Complete role enumeration incl shared base mate cells removed.
 patt=Counter()
 for (u,v),(i,j) in combinations(R,2):
  a=(u==i)+(v==j)
  du=l[u]==i;dv=r[v]==j;cross=(u==j)+(v==i)
  nedge=du+dv+cross
  assert (a,nedge) in {(1,0),(0,0),(0,1),(0,3)}
  if nedge==3:
   assert (du,dv,cross) in {(True,True,1),(True,False,2),(False,True,2)}
  patt[a,nedge]+=1
 for u,v in R:
  if v==l[u]:assert (l[u],u)in E
  else:assert (r[u],u)in E
 if len(R)==24:
  assert (patt[0,0],patt[0,1],patt[0,3],patt[1,0])==(204,24,24,24)
 return four
def parts(n,lo=2):
 if not n:yield ()
 for j in range(lo,n+1,2):
  for q in parts(n-j,j):yield (j,*q)
pp=list(parts(12));assert len(pp)==11
ff=[test(p)for p in pp];assert max(ff)==6
for s in range(7,25):
 assert 99+36+104-2*s-24-132==83-2*s
 assert 83-2*s+23+2*(-14+6)==90-2*s
 assert (90-2*s>=50)==(s<=20)
assert [k for k in range(7,23) if k in {9,10,11,14,15,16,17,18,19,20,21,22} and 29-k in {9,10,11,14,15,16,17,18,19,20,21,22}]==[9,10,11,14,15,18,19,20]
print('PASS',len(pp),'two-matching partitions; role diagrams, max 6 ambiguity rectangles; 25 convex/moment rows, 159012 / 154854 / 71256 / 7918')
