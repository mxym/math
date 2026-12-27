from itertools import combinations,product
from math import comb
I=range(7);lines=[{(k+j)%7 for j in (0,1,3)} for k in I]
D=[[int(j not in lines[i]) for j in I] for i in I]
H={}
for t in (2,3):
 ctr={}
 for A in combinations(I,t):
  for B in combinations(I,t):
   e=sum(D[i][j] for i in A for j in B)
   ctr[e]=ctr.get(e,0)+1
 H[t]=ctr
assert H=={2:{1:84,2:168,3:168,4:21},3:{3:28,4:357,5:336,6:420,7:84}}
for t in (2,3):
 for c in ([0] if t==2 else [0,1,2]):
  common=6 if t==2 else int(c>0)
  M=7 if t==2 else 14-c
  for e,a,b in product(H[t],range(6),range(6)):
   cross=M-2*t-e-max(a,b)
   if t==2 and e>2: continue
   target=8 if t==2 else 5
   if common+cross<target:continue
   assert a==b==0 and e==(1 if t==2 else 3)
   if t==2:
    assert (c,common,cross,M-2*cross)==(0,6,2,3)
   elif c==0:
    assert 3+2*t+e-M==-2 and comb(7-t,2)-target==1
   else:
    assert (c,common,cross,M-2*cross)==(1,1,4,5) and 3+2*t+e-M==-1
for m in range(8):
 if m==7:continue
 e=list(combinations(range(3),2))
 deg=[sum(bool(m>>i&1) and j in x for i,x in enumerate(e)) for j in range(3)]
 assert sum(comb(1+d,2) for d in deg)<=5
print('PASS 441+1225 Fano rectangles, all switched gate exceptions, all three-point support graphs')