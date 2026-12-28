from pathlib import Path
from itertools import combinations_with_replacement
import runpy,math,json,sys
from collections import Counter
Y=runpy.run_path('moments.py');g=Y['g'];A=g['A'];Z=g['zz'];ids=g['ids'];roles=Y['roles']
def data(b,a,ee):
 R,old,ofs,dx=Y['datasets'](b,a,0);p=b.index(0);q=b.index(1);x=next(i for i,t in enumerate(b)if t in (7,8))
 s=1 if x>=8 else -1
 def ds(i,t,m):
  ft=1 if 0<=i<8 else -1 if i>=8 else 0
  return s*((-Z[t]+(3 if i==p else -int(m>>p&1))-(3 if i==q else -int(m>>q&1)))//2-ft)-(3 if i==x else -int(m>>x&1))
 D=[ds(i,t,A[i])for i,t in enumerate(b)];nm=sum(1<<i for i,k in enumerate(D)if k==-1);pm=sum(1<<i for i,k in enumerate(D)if k==1)
 if sum(i<j and A[i]>>j&1 and D[i]==D[j]==-1 for i in range(16)for j in range(i))>ee:return None
 R=R+[17,6,2*ee]+[-sum(D[j]==z for j in ids(A[i]))for z in (1,-1)for i in range(16)]
 R+= [12*int(D[i]==z)+2*sz for z,sz in ((1,17),(-1,6))for i in range(16)]
 pairs=list(combinations_with_replacement(range(4),2));size=[14,14,17,6]
 R.extend(2*size[i]*size[j]for i,j in pairs)
 R.extend(2*size[i]*g['pop'][j]for i in (2,3)for j in roles)
 C=[]
 for base,(i,t,m,y,yp,yn,prof)in zip(old,dx):
  d=ds(i,t,m)
  if abs(d)>1:continue
  pn=(m&pm).bit_count();nn=(m&nm).bit_count();vs=[k for k in range(nn,nn+6-nm.bit_count()+1)if k<=6-(d==-1) and (d!=-1 or k<=ee)]
  for dn in vs:
   dp=dn+2-4*d
   if not pn<=dp<=pn+17-pm.bit_count()-(d==1 and i<0):continue
   if dn>nn+6-nm.bit_count()-(d==-1 and i<0):continue
   sh=[y==1,y==-1,d==1,d==-1];deg=[yp,yn,dp,dn]
   ex=[d==1,d==-1,dn*(d==-1)]
   ex.extend((int(m>>v&1)*(d==z)if i<0 else -int(i==v)*w)for z,w in ((1,dp),(-1,dn))for v in range(16))
   ex.extend((int(m>>v&1)+int(i==v))*w for w in (dp,dn)for v in range(16))
   ex.extend(deg[a]*deg[b]+sh[a]*deg[b]-12*sh[a]*sh[b]for a,b in pairs)
   ex.extend((deg[a]+sh[a])*prof[r]-12*sh[a]*(t==r)for a in (2,3)for r in roles)
   C.append(base+ex)
 return R,C,ofs,None
