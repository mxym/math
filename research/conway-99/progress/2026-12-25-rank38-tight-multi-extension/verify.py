from fractions import Fraction as F
from itertools import product,combinations_with_replacement
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mat(A,x):return [dot(r,x)for r in A]
def solve(A,b):
 v=[[F(t)for t in z]+[F(k)]for z,k in zip(A,b)];n=len(v)
 for i in range(n):
  jj=next(j for j in range(i,n)if v[j][i]);v[i],v[jj]=v[jj],v[i];d=v[i][i];v[i]=[k/d for k in v[i]]
  for j in range(n):
   if j!=i and v[j][i]:
    d=v[j][i];v[j]=[k-d*h for k,h in zip(v[j],v[i])]
 return [w[-1]for w in v]
def gram(ed):
 n=(3,3,3,4,4,4);gp=[i for i,k in enumerate(n)for _ in range(k)];p=0;mate={}
 for k,e in zip(n,ed):
  for j in range(e):a=p+2*j;mate[a]=a+1;mate[a+1]=a
  p+=k
 return [[99,-22,-22]+[-33]*21,[-22,50,-20]+[26]*21,[-22,-20,50]+[-2]*21]+[[-33,26,-2]+[37-(0 if i==j else 14 if mate.get(i)==j else 21 if gp[i]==gp[j]else 19)for j in range(21)]for i in range(21)]
def check(ed):
 G=gram(ed);Y=[[-33,26,-2]+[37-(21 if k==s else 14 if k//3==s//3 else 19)for k in range(21)]for s in range(9)]
 alpha=[solve(G,x)for x in Y];h=[[dot(y,a)for y in Y]for a in alpha];R=37-h[0][0]
 for i,j in product(range(9),repeat=2):
  d=(0 if i==j else 1 if i//3==j//3 else 2)
  exp=([F(87853,2700),F(81553,2700),F(79813,2700)]if ed[-2]==2 else [F(17074,585),F(15709,585),F(15332,585)])[d]
  assert h[i][j]==exp
  # Different live residues give r = 19 mod seven; same residue gives r = 0 mod seven.
  # 12 is a genuine forbidden 024 difference; 7 within one residue is native 014, impossible.
  rs=[r for r in range(7,26)if r!=12 and (r%7==(5 if d==2 else 0)) and r!=7 and abs(37-r-exp)<=R]
  assert rs==([14]if ed[-2]==1 and d<2 else [])
 if ed[-2]==1:
  for ids in combinations_with_replacement(range(3),3):
   val=3*37+6*23-sum(h[i][j]for i in ids for j in ids)
   if len(set(ids))<3:assert val<0
   else:assert val==F(21,65)
  # Static exact certificate for the sole surviving three-profile word.
  z=[12,-24,-2,2,2,2,3,3,3,3,3,3,2,2,3,3,2,2,3,3,2,2,2,2]
  v=[sum(Y[j][i]for j in (0,1,2))for i in range(24)]
  assert 3*37+6*23+2*dot(z,v)+dot(z,mat(G,z))==51
  assert 9+dot(z,[-9,2,2]+[3]*21)==5
  # Same-label cheap pair, together with its distinguished old vertex, gives exactly the same cost.
  zz=z[:];zz[3]+=1
  assert 2*37+2*23+4*dot(zz,Y[0])+dot(zz,mat(G,zz))==51
  assert 6+dot(zz,[-9,2,2]+[3]*21)==5
  assert 3+dot(z,[1,3,-2]+[1]*21)==-1
  assert -3+dot(z,[1,-2,3]+[-1]*21)==-1
 print('PASS layout',ed,'squared one-source residual',R,'maximum cheap multiplicity',1 if ed[-2]==2 else 2)
if __name__=='__main__':
 assert __debug__
 check((0,0,0,0,2,2));check((0,0,0,1,1,2))
 print('PASS full interval for every group and label; same-label 112 pair and distinct-label 112 triple cost norm 51 at charge 5, impossible.')
