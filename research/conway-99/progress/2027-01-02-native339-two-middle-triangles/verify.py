"""Small Gram/coordinate proof and full 54-primary-mark check, no optimizer."""
from pathlib import Path
import hashlib,sys
from itertools import combinations
import numpy as np
here=Path(__file__).resolve().parent
mirror=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else here.parent/'2027-01-02-native339-weak-star-mirrors'
fork=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else here.parent/'2027-01-02-native339-five-matched-fork'
file=mirror/'verify.py';raw=file.read_bytes();assert hashlib.sha256(raw).hexdigest()=='ead05d23a9fd2ee005aa42599c51f8f4b99bf9cbe311970c8eaa9b0de5dc4d8d'
ctx=dict(__name__='mirror_ingress',__file__=str(file));sys.argv=[str(file),str(fork)]
exec(compile(raw,str(file),'exec'),ctx)
def gram():
 # Ordered A,B,C,T,T',Z,1 in the ordinary physical inner product.
 G=np.array([[39,18,18,4,4,18,-33],[18,39,18,4,4,18,-33],
  [18,18,39,4,4,18,-33],[4,4,4,39,18,25,-33],[4,4,4,18,39,25,-33],
  [18,18,18,25,25,39,-33],[-33,-33,-33,-33,-33,-33,99]])
 co=np.array([1,1,1,2,2,-3,1])
 assert co@G@co==39 and co@G[:,-1]==-33
 for i in range(3):
  col=np.array([int(j==i)for j in range(3)]+[-1,-1,0,1]);assert co@col==-2
 assert 4*(4-2)>39-33
 # Two-middle neutral S and charge-three reflected Z': products with Z,A,T,T'.
 c=np.array([1,1,0,1,1,-1,1]);d=np.array([0,0,0,0,0,1,0])-c
 assert (c@G@c,c@G[:,-1],d@G@d,d@G[:,-1],d@G[:,5])==(28,0,39,-33,25)
 print('PASS seven-column Gram, four negative sites, two-middle reflection')
def status():
 B=ctx['boards'];E=ctx['E']
 tab=list(B.rec([],list(range(64))));f=ctx['roles']()
 q=sec=0;dups=set();hit=[]
 for ix,j,A,b,ne,opts,marks in f:
  if j%2 or not marks:continue
  L,g=tab[ix];tri=lambda t:[t,6+2*t,7+2*t];h,=[h for h in (3,4,7,8)if L[h].bit_count()==1]
  u=(j+3)%6;other=next(i for i in B.blocks[h] if i!=j)
  assert u and ix not in dups;dups.add(ix);ad=np.array(g)[:,None]>>np.arange(18)&1
  ts=[tri(i)for i in range(1,6)]
  G=np.zeros((8,8),dtype=np.int64);G[:2,:2]=[[39,18],[18,39]];G[-1,:7]=G[:7,-1]=-33;G[-1,-1]=99
  for i in range(1,6):
   h=4 if i%2 else 25;G[0,i+1]=G[i+1,0]=h;G[1,i+1]=G[i+1,1]=29-h;G[i+1,i+1]=39
  for i,k in combinations(range(5),2):G[i+2,k+2]=G[k+2,i+2]=18-7*ad[np.ix_(ts[i],ts[k])].sum()
  def receipt(i):
   sg=(-1)**i;c=np.zeros(8,dtype=int);c[i+1]=1;c[0]=-sg;c[1]=sg;return c
  found=0
  for co,m,ee in marks:
   c=np.array(co,dtype=int);v=tuple(int(c@G@receipt(i))for i in (j,other))
   if v==(11,4):
    found+=1;q+=1;assert [sum(m[tri(i)])for i in (other,u)]==[-2,-2]
   else:assert v==(18,18);sec+=1
  assert found==1
 assert q==len(dups)==54 and sec==8
 print('PASS all 95 roles; 54 distinct marked boards, 54 even (11,4) endpoints with triangle sums -2,-2; 8 separate (18,18) marks')
if __name__=='__main__':gram();status()
