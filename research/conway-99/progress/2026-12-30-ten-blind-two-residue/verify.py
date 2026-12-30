from itertools import product,combinations
def neivals(p,n,t):
 return {(i,j,4-i-j) for i,j in product(range(5),repeat=2) if i+j<=4 and (p*i+n*j-3*t)%7==0}
assert neivals(1,2,0)=={(0,0,4),(1,3,0)}
assert neivals(1,-2,1)=={(3,0,1),(0,2,2)}
assert neivals(1,-2,-2)=={(0,3,1),(1,0,3),(3,1,0)}
assert neivals(1,-2,0)=={(0,0,4),(2,1,1)}
assert neivals(1,-1,1)=={(3,0,1),(0,4,0)}
assert neivals(1,-1,0)=={(0,0,4),(1,1,2),(2,2,0)}
assert {tuple(sorted({1,r, pow(r,-1,7)})) for r in range(2,7)}=={(1,2,4),(1,3,5),(1,6)}
same=[(x,y,z)for x,y,z in product(range(32),repeat=3)if x+y+z==31 and min(x,y,z)>0 and x+2*y==7*z and 3*z<=y];assert not same
symmetric=[]
for m in range(6,16,2):
 for z2 in range(32):
  z1=m-2*z2;z0=31-2*m-z2-z1
  if min(z0,z1)<0 or z0>2*z1 or z1 and z0+z1<3:continue
  symmetric.append((m,z0,z1,z2))
assert symmetric==[(8,7,8,0),(8,8,6,1),(10,1,10,0),(10,2,8,1),(10,3,6,2),(10,4,4,3)]
found=[]
for k,J in product(range(5),range(3)):
 d=4*k-k*k+J; e=d+2*k;b=2*d+3*k
 for c in range(32):
  t=c+3*d; a=2*t-2*b;z=31-t-a-b-c-d-e
  if min(a,b,c,d,e,z,t)<0 or not (a+b and c+d+e):continue
  if k==0 and d>1:continue
  found.append((k,J,a,b,c,d,e,z,t))
assert sorted(row for row in found if row[0])==[(1,0,0,9,0,3,5,5,9),(1,0,2,9,1,3,5,1,10)]
assert {row[2:] for row in found if row[:2]==(0,0) and row[4]>=6 and row[4]%2==0}=={(12,0,6,0,0,7,6)}
for t in range(8):
 assert all(0<=i+j<=7 for i,j,_ in neivals(1,-2,0))
 vals={-(a-2*b)//7 for a,b in product(range(8),repeat=2) if a+b<=t and (a-2*b)%7==0}
 assert vals==({0} if t<5 else ({0,1} if t<7 else {-1,0,1,2}))
print('PASS neighborhood congruences; three ratios; mixed tails 2 at nonzero charge; signed shores:',symmetric)
