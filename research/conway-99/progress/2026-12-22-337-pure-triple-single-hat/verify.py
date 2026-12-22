
from itertools import combinations, product



S=list(range(14));L=[x for x in combinations(S,2) if x[0]//2!=x[1]//2]
O={0,2,4,6};q=(8,10);Z={1,3,5,7,8,10}
def build(s):
 H=[x for x in L if x!=q and x!=s];m=9+14*3;tar=[]
 for a in S:tar.extend([21-12*(a not in O)-3*((a^1) not in O)+3*(a in q),2-int(any(k//2==a//2 for k in q))-int(a in s),2-int(any(k//2==a//2 for k in s))-int(a in q)])
 tar.extend([1-len(set(s)&set(q)),24,21-3*sum(v not in O for v in s),5,8-sum(v not in Z for v in s),52])
 assert len(tar)==48
 blocks=[]
 for x in H:
  oo=sum(v in O for v in x);nz=sum(v not in Z for v in x);block=[]
  for l,k,u in product(range(2),range(2),range(4)):
   z=oo+l-u
   if z not in (0,-1) or (z==-1 and nz>k):continue
   A=[(3*v+j,val) for v in x for j,val in enumerate((u,l,k)) if val]+[(42+j,val) for j,val in enumerate((l*k,l*u,k*u,-l*z,-k*z,int(0<u<3))) if val]
   block.append((A,int(l and 0<u<3)))
  assert block;blocks.append(block)
 return tar,blocks
def verify(s,coef,lambda0,cap):
 tar,blocks=build(s)
 return sum(c*t for c,t in zip(coef,tar))-cap*lambda0+sum(min(lambda0*b-sum(coef[k]*v for k,v in a) for a,b in block) for block in blocks)

certs=[[[1,3],12,[-3,0,0,3,-9,-6,-3,0,0,3,-9,-6,-3,0,0,-3,0,0,-3,0,0,-3,0,0,0,-3,-3,-3,2,0,0,-3,-3,-3,2,0,-3,2,0,-3,2,0,-5,2,0,5,6,0],0,14],[[1,8],12,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],0,2],[[1,12],6,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1,0,-1,0,0,1,0,0],1,1],[[8,12],12,[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],0,1]]
for s,cap,y,l,expected in certs:
 gap=verify(tuple(s),y,l,cap)
 assert gap==expected and gap>0
 print(tuple(s),cap,gap)
