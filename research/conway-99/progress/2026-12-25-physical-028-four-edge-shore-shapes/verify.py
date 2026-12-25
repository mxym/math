from pathlib import Path
import json
def sq(n,s):
 q,r=divmod(s,n)
 return n*q*q+r*(2*q+1)
def pr(a,b,E,tt):
 n=(a,b,14-a,14-b,71);M=[[0]*5 for _ in n]
 for i,j,v in [(0,1,E),(0,3,4*a-E),(1,2,4*b-E),(2,3,64-4*a-4*b+E)]:M[i][j]=M[j][i]=v
 M[2][2]=M[3][3]=8
 for i in range(4):M[i][4]=M[4][i]=14*n[i]-sum(M[i])
 M[4][4]=14*71-sum(M[4]);assert all(sum(row)==14*v for row,v in zip(M,n))
 if min(min(row) for row in M)<0:return 'invalid'
 if tt is None:return 'open'
 t,l1,l2,l3=tt;assert t>=1;u=(l1+l3,l2,l3,0,0);tot=sum(m*v for m,v in zip(n,u))
 mu=[sum(c*v for c,v in zip(row,u))for row in M]
 norm=12*sum(m*v*v for m,v in zip(n,u))-sum(v*x for v,x in zip(u,mu))+2*tot*tot
 rhs=23*t*t+2*t*(-2*a*l1-2*b*l2-20*l3)+norm-sum(sq(m,j+t*v)for m,j,v in zip(n,mu,(0,0,0,0,-19)))
 assert rhs<0
 return 'closed'
for m,deg in [(5,None),(6,[3,1,1,1,1,1])]:
 cost=91+31*m+2*m*m-224
 lower=sq(14,14-16-4*m)+(sq(m,4*m-16) if deg is None else sum((4-2*k)**2 for k in deg))+14-m+sq(71,-17-10*m+32)
 assert lower>cost
p=json.loads((Path(__file__).with_name('prices.json')).read_text())
out={};used=0
for a in range(6,9):
 for b in range(a,9):
  vals=[]
  for E in range(4*a+1):
   tt=p.get('%d,%d,%d'%(a,b,E));v=pr(a,b,E,tt)
   used+=v=='closed'
   if v=='open':vals.append(E)
  assert vals==list(range(min(vals),max(vals)+1))
  out[(a,b)]=(min(vals),max(vals))
assert used==len(p) and out=={(6,6):(0,12),(6,7):(2,12),(6,8):(5,12),(7,7):(4,13),(7,8):(7,12),(8,8):(8,13)}
print('PASS: five-point tree and star+edge excluded at every rank;',used,'exact integer prices; all four-edge isolated cross-edge ranges:',out)
