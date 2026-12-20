from itertools import combinations
from binary_border import main,read
from pathlib import Path
thin,good,_=main();sides=read('pair-11.txt');good1=[]
for v in good:
 c=0
 for i,t in enumerate(thin):
  if v>>i&1:c^=t
 k=c&1;sm=c>>1;L=sm%2**18;R=sm>>18
 if L and R:good1.append(v);continue
 t=L or R;D=sides[int(not L)][2]; ok=True
 for i in range(18):
  h=t>>i&1;n=sum(D[i][x]for x in range(18)if x!=i and t>>x&1)
  ok&= n==10 if h!=k else n%2==0
 if ok:good1.append(v)
s={(0,)};allsets=[];good1=set(good1)
while s:
 print('dimension',len(next(iter(s))).bit_length()-1,'subspaces',len(s));allsets+=sorted(s);w=set()
 for U in s:
  for b in good1.difference(U):
   W=set(U)|{v^b for v in U}
   if W<=good1:w.add(tuple(sorted(W)))
 s=w
def indep(U):
 ret=[];S={0}
 for x in U:
  if x not in S:ret.append(x);S|={y^x for y in S}
 return ret
with open('binary-planes.txt','w')as o:
 print(*thin,file=o)
 for idx,U in enumerate(allsets):
  B=indep(U);print(idx,len(B),*B,file=o)
print('max cases',allsets[-2:])
