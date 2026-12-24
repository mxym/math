from itertools import product
from collections import Counter
def makeprof():
 rr=[]
 for a,b,c,d in product(range(3),repeat=4):
  if a+b+c+d!=2:continue
  ot=[0,0,a,18-2*a,6+a];xt=[0,b,4-2*b+c,16+b-2*c,c];single=[d,24-2*d,12+d]
  for o2,o3 in product(range(a+1),range(7)):
   op=[0,0,o2,o3,6-o2-o3]
   if any(x<0 or x>y for x,y in zip(op,ot)):continue
   for x2,x3 in product(range(9),repeat=2):
    xp=[0,b,x2,x3,8-b-x2-x3]
    if any(x<0 or x>y for x,y in zip(xp,xt)):continue
    mass=Counter({(1,3,1):1,(0,0,1):12,(-1,0,0):6})
    for v,nn in enumerate(single):mass[1-v,0,0]+=nn
    for f,t,nn in [(-1,ot,op),(0,xt,xp)]:
     for v,(y,x) in enumerate(zip(t,nn)):
      mass[2-v,-1,f]+=x;mass[3-v,0,f]+=y-x
    mass=Counter({k:v for k,v in mass.items()if v})
    assert sum(mass.values())==99
    if sum(i*i*n for(i,j,k),n in mass.items())!=39:continue
    if sum(i*n for(i,j,k),n in mass.items())!=-33:continue
    if max(i for i,j,k in mass)>1:continue
    if any(i==-2 and j!=-1 for i,j,k in mass):continue
    rr.append((mass,(a,b,c,d,op,xp)))
 return rr
prof=makeprof();print('classes',len(prof),len(set(tuple(sorted(m.items())) for m,q in prof)),flush=True)

from itertools import product,combinations
from collections import Counter
ij=list(combinations(range(4),2))
from functools import cache
@cache
def rawD(a,hi):
 ss=[]
 for S in product(range(4),repeat=4):
  if sum(S)!=3:continue
  b=[8]*4;b[a]=1
  for q in product(range(2),repeat=6):
   if any(not 3<=3-S[j]-S[k]+v<=4 for v,(j,k) in zip(q,ij)if a not in (j,k)):continue
   x=tuple(b[j]-3+S[j]-sum(v for v,kl in zip(q,ij)if j in kl)for j in range(4))
   if min(x)<0:continue
   o=7 if hi==0 else 0
   x0=22-3-o-sum(q)-sum(x)
   if not 0<=x0<=20:continue
   ss.append((S,q,x,x0,o))
 return ss
def weights(pro):
 a,b,c,d,op,xp=pro;ot=[0,0,a,18-2*a,6+a];xt=[0,b,4-2*b+c,16+b-2*c,c]
 def xstats(tt,near):
  m=Counter()
  for i,(n,z) in enumerate(zip(tt,near)):
   if n>z:m[3-i]+=n-z
   if z:m[2-i]+=z
  return m
 return xstats(ot,op),xstats(xt,xp)
def incD(D,rj,oc,xc):
 # Every D has exactly three zero I sites. On each of the other 19 sites all s are -1, except possibly ONE -2 and 0 (not +).
 S,q,x,x0,o=D
 cc=[Counter({-1:y+3,0:6-2*y,1:y})for y in rj]+[xc,oc]
 nums=[*x,x0,o]
 for double in [-1]+[k for k in (4,5)if cc[k][-2] and nums[k]]:
  for zero in ([-1]if double<0 else range(6)):
   a0=tuple(n-int(i==double)-int(i==zero)for i,n in enumerate(nums))
   if any(n<0 or n>c[-1]for n,c in zip(a0,cc))or any(not z[0]for i,z in enumerate(cc)if i==zero):continue
   yield S,q,a0,double,zero

def main():
 accepted=set();profiles=set();admissible=0
 for mass,pro in prof:
  oc,xc=weights(pro)
  for rj in product(range(3),repeat=4):
   if sum(rj)!=pro[3]:continue
   for D in rawD(0,2):
    for S,q,neg,dob,ze in incD(D,rj,oc,xc):
     admissible+=1;accepted.add((S,q,neg,dob,ze))
     profiles.add(tuple(sorted(mass.items())))
 assert len(prof)==35 and len({tuple(sorted(m.items())) for m,p in prof})==27
 rigid=((3,0,0,0),(0,0,0,1,1,1),(1,3,3,3,6,0),-1,-1)
 assert accepted=={rigid} and admissible==6
 assert all(not any(k[0]==-2 for k,n in mass)for mass in profiles)
 print('Two-high: 6 coarse parameter choices; identical signed occupancy: ',rigid)
 print('Impossible: the negative X_0-singleton has two neighbors in the fully selected missed triple S_0.')
 zero=rawD(0,0);assert len(zero)==3
 for S,q,x,x0,o in zero:
  assert S==(3,0,0,0) and not x[0] and sorted(x[1:])==[2,3,3]
  assert x0==0 and o==7 and sum(q)==4 and q[3:]==(1,1,1)
 print('Zero-high: 3 raw alternatives, differing only in the one chosen double seat incident with the small old host.')
if __name__=='__main__':main()
