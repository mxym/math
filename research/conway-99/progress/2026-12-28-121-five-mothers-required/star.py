"""Fivefold-port charge, standard library."""
from math import comb
def C(n,j):return comb(n,j)if n>=j else 0
kv=(-20,5,-6);pv=(20,-5,0);ww=((0,-10,-20,0,20,40),(0,15,30,15,0,-15))
wr=(105,45);wu=(-40,-15);blocks=[]
for s in range(5):
 for a in range(3):
  if a>s or 2-a>4-s:continue
  w=-234+wr[1]*s+wr[0]*(4-s)+wu[1]*a+wu[0]*(2-a)+kv[2]*C(s,2)+kv[1]*s*(4-s)+kv[0]*C(4-s,2)+pv[a]+57*C(s,3)
  blocks.append(w);assert w>=0
for h in (0,1):
 for k in (0,1):
  assert -kv[h+k]-pv[h+k]>=0
  for j in range(1,6):assert -j*kv[h+k]+ww[h][j]+ww[k][j]>=0
for j in range(1,6):assert 60-15*j-ww[1][j]==30*(j==1)
def part(n,j=0):
 if j==5:yield (n,);return
 for a in range(n+1):
  for v in part(n-a,j+1):yield (a,)+v
cost=[]
for r in range(5):
 for n in part(12):
  d=12-n[0];u=3*r-sum(i*z for i,z in enumerate(n))
  if not 0<=u<=min(r,n[0]) or sum(C(i,2)*z for i,z in enumerate(n))>C(r,2) or any(i>r and z for i,z in enumerate(n)):continue
  w=-r*wr[0]-u*wu[0]+60*d-sum(k*v for k,v in zip(n,ww[0]))
  assert w>=0;cost.append(w)
def ok(m,h):
 X=max(0,4*m-4*(14-h))
 if X>m*min(4,h):return False
 a,l=divmod(X,max(1,m));b=max(0,h-7);p=C(h,2)-b;t=C(h,3)-b*(h-2)
 def lo(j):return (m-l)*C(a,j)+l*C(a+1,j)
 return lo(2)<=4*p+min(p,h) and lo(3)<=t
assert [(m,h)for m in range(24)for h in range(15)if ok(m,h) and 64*h<53*m-857]==[(23,5)]
assert -234*23+60*(168-4*23)+57*C(5,3)==-252
assert (16*16417-857*99-64*2772+127)//128==4
print('PASS',blocks,len(cost),'low port profiles; -252 at (23,5); hence M5>=4')

