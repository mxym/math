"""Construct (and check) an integral negative-four field on the labelled mixed chart."""
from pathlib import Path
import json,sys
import numpy as np
j,f=map(int,sys.argv[1:3]);key=f'{j}-{f}';z=np.array(json.loads(Path('short-z.json').read_text())[key],dtype=int)
a=Path('mixed'+key+'.in').read_text().splitlines();n,dr=map(int,a[0].split());assert dr==4 and n==len(a)-73
X=np.array([list(map(int,l.split()[:6]))for l in a[1:-72]],int);W=np.array([list(map(int,l.split()))for l in a[-72:-36]],int);Q=np.array([list(map(int,l.split()))for l in a[-36:]],int)
colors=np.r_[np.arange(24)//8,np.arange(12)//4];G=np.zeros((39,39),int);G[:3,:3]=1-np.eye(3,dtype=int);G[3:,3:]=W;G[colors,np.arange(36)+3]=G[np.arange(36)+3,colors]=1
a=(3*np.eye(39,dtype=int)-G)@np.r_[np.zeros(3,dtype=int),z];v=-z[X].sum(1);assert z.sum()==0 and not np.any(a%7)and not np.any(v%7);rr=a//7;v//=7;assert not np.any(rr[:3])and np.max(abs(rr))==np.max(abs(v))==1 and rr.sum()==0
energy=int(z@(3*z-W@z)//7);m=energy//2;k=(energy-int(rr@rr))//2;assert energy==2*m and energy-int(rr@rr)==2*k and m in(12,13)and k in(5,6);dd=-(4*rr+G@rr)[3:]
osame=[int((rr==s).astype(int)@G@(rr==s))//2 for s in (1,-1)];assert osame==[0,0]
lower=0;fixed=[]
for i in np.flatnonzero(rr==0):
 p=int(G[i]@(rr==1));q=int(G[i]@(rr==-1));L=max(2,p,q)
 if L>2:fixed.append((int(i),p,q))
 lower+=(L-1)*(L-2)//2
print('field',key,'norm',energy,'old +/-',(rr==1).sum(),(rr==-1).sum(),'far/side',k,'zero-cost-lower',lower,'forcing',fixed,'e<=',(m*m-19*m+99-lower)//5)
with open('supp'+key+'.in','w')as o:
 def wr(x):print(*map(int,x),file=o)
 wr([n,sum(v==1)]);wr(dd);wr(rr[3:]);wr(v);wr(z)
 for x in X:wr(x)
 for row in Q:wr(row)
 for row in W:wr(row)
