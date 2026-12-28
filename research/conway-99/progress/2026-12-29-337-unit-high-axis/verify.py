"""Integer replay of the boundary counts and optional six-term price."""
from itertools import product
from functools import lru_cache
def choose(x):return x*(x-1)//2
for j,e,oz,occ in [(0,9,2,18),(1,10,6,9)]:
 assert 2*17**2-43*17+301-14*(e-j)==22
 assert 2*17**2-47*17+396-14*e==[49,35][j]
 assert 272-e-102-8*e-oz-(170-4*e-65)==occ
for v in range(3):assert 2+v+18-3*v-2*(2-v)==16
assert 9+47+9==65 and 9+2*47+3*9==130
assert 2*13>8*(4-1)
# check optional Farkas row: columns defined by SRG size, edge reversal,
# and all pair common-neighbour counts, with groups (delta,b,K).
cs=[(-1,0,0),(-1,0,1),(-1,1,1),(1,-1,0),(1,-1,1),(1,0,1),
    (0,1,1),(0,-1,1),(0,-1,0),(0,0,1),(0,0,0)]
pop=[15,1,1,15,1,1,1,13,6,4,41]
p=range(11); pairs=[(i,l)for i in p for l in p if i<l]
pairs2=[(i,l)for i in p for l in p if i<=l]
w={16:4,40:1,60:-5,72:1,119:4,121:-1}
@lru_cache(None)
def alloc(deg,caps):
 if not caps:return [()] if deg==0 else []
 return [(h,)+u for h in range(min(deg,caps[0])+1)for u in alloc(deg-h,caps[1:])]
ncol=0; worst=10**8
for x,(d,b,k) in enumerate(cs):
 order=([3,4,5],[0,1,2],[6,7,8,9,10])
 sp=2+b+k+3*(d==-1);sn=sp+4*d
 bs=[alloc(h,tuple(pop[a]-(a==x)for a in group))for group,h in zip(order,[sp,sn,14-sp-sn])]
 for a,z,v in product(*bs):
  y=z+a+v
  if sum(u*kk for u,(_,_,kk)in zip(y,cs))!=4*(1-k):continue
  if sum(u*bv for u,(_,bv,_)in zip(y,cs))!=-6-4*b:continue
  posb=sum(u for u,(_,bv,_)in zip(y,cs)if bv==1)
  posc=sum(u for u,(dv,bv,_)in zip(y,cs)if dv+bv==1)
  def cap(f):return 2 if f==-1 else 1 if f==0 else 0
  if posb>cap(b) or posc>cap(b+d):continue  # a common neighbour of both positives is negative
  col=[int(x==i)for i in p]+[(x==i)*y[l]-(x==l)*y[i]for i,l in pairs]+[y[i]*(y[l]-(l==i))+(x==i)*y[l]for i,l in pairs2]
  val=sum(vv*col[ii]for ii,vv in w.items());assert val>=0
  worst=min(worst,val);ncol+=1
t=pop+[0]*len(pairs)+[2*pop[i]*(pop[l]-(i==l))for i,l in pairs2]
assert ncol==211 and worst==0 and sum(t[i]*v for i,v in w.items())==-4
print('PASS: high-edge lifts globally <=1 (e9,j0) and <=3 (e10,j1,d>=14,no026); 26>24; 211 columns, six prices, target -4.')
