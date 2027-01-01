"""Integer 339 double-pivot and rare-446 dot audit, independent of the exterior prices."""
from itertools import combinations
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
args=sys.argv[1:];p=Path(args[0]) if args else here.parent/'2027-01-02-native339-five-matched-fork'
import hashlib
assert hashlib.sha256((p/'boards.py').read_bytes()).hexdigest()=='c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'
sys.path.insert(0,str(p))
from boards import rec
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def vG(v,A):return [dot(v,t)for t in A]
T=[(1<<i)|(3<<(6+2*i)) for i in range(1,6)]
checked=0
for L,g in rec([],list(range(64))):
 if any(L[k].bit_count()!=2 for k in [3,4,7,8]):continue
 sz=lambda i,j:sum((g[u]&T[j]).bit_count()for u in range(18)if T[i]>>u&1)
 S=[[39 if i==j else 18-7*sz(i,j)for j in range(5)]for i in range(5)]
 f=[4,25,4,25,4];h=[29-a for a in f]
 Gr=[[39,18,*f,-33],[18,39,*h,-33]]+[[a,b,*row,-33]for a,b,row in zip(f,h,S)]+[[-33]*7+[99]]
 X=[1,0,0,-1,-1,-1,0,-1];Y=[-1,2,-1,0,-1,0,-1,-1]
 assert [dot(vG(X,Gr),X),dot(vG(X,Gr),Y),dot(vG(Y,Gr),Y)]==[39,11,39]
 for c,sol in [(34,[-2,0]),(20,[0,-2])]:
  # A good tip at i cannot see this double unless its required opposite root is hit;
  # test the known two common-neighbor payments to the other hit root directly.
  for i in range(1,6):
   if not (c>>((i+3)%6)&1):continue
   other=next(r for r in range(6)if c>>r&1 and r!=(i+3)%6)
   for tip in [6+2*i,7+2*i]:assert (g[tip]&g[other]).bit_count()==2 and not(g[tip]>>other&1)
  row=[-1,-1,*[-(c&t).bit_count()for t in T],1]
  assert [dot(X,row),dot(Y,row)]==sol
 for e in [0,1]:assert 11+2*6+2-7*e==25-7*e
 assert vG(X,Gr)[:2]==vG(Y,Gr)[:2]==[18,18]
 Z=[]
 for j in range(5):
  z=[0]*8;z[0]=(-1)**j;z[1]=-z[0];z[2+j]=1;Z.append(z)
 assert [(dot(vG(X,Gr),z),dot(vG(Y,Gr),z))for z in Z]==[(18,4),(4,18),(4,4),(4,18),(18,4)]
 for k,j in [(0,4),(1,3)]:assert dot(vG(Z[k],Gr),Z[j])==18 and sz(k,j)==0
 for k,j in [(0,3),(1,4)]:
  assert dot(vG(Z[k],Gr),Z[j])==4 and sz(k,j)==2
  for a,b in [(k,j),(j,k)]:
   assert g[a+1]&T[b]==0
   assert all((g[h]&T[b]).bit_count()==1 for h in [8+2*a,9+2*a])
 checked+=1
assert checked==31
print('PASS all 31 unpriced four-prism parents, two unique double contacts per rim, signed norms 39/39, products 11 and 25/18.')

