from domain import *
from pathlib import Path
import json
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def siteallow(z,allow):
 E=makeE(z);se,ps=profiles();ss=[];mm=[]
 for k,m,ok in zip(se,ps,allow):
  if not ok or any(m[j]>E[k][j]for j in range(9)):continue
  if k<6:
   for i,j,g in ((0,2,q[k]==1),(1,4,q[k]==-1),(0,3,w[k]==1),(1,5,w[k]==-1),(2,5,q[k]>w[k]),(3,4,q[k]<w[k])):
    if g and (E[k][i]+E[k][j]==0 and m[i]+m[j]>0 or E[k][i]+E[k][j]==ns[k] and m[i]+m[j]<1):break
   else:ss.append(k);mm.append(m)
  else:ss.append(k);mm.append(m)
 return ss,mm
def prove(rows,site,cert):
 keep=[];C={tuple(z):(s,v)for z,s,v in json.loads(Path(cert).read_text())}
 for z in rows:
  if z not in C:keep.append(z);continue
  kind,du=C[z];ss,ms=siteallow(z,site[z]);E=makeE(z);b=[v for k in range(9)for v in (ns[k],*E[k][:6])]
  if kind=='moment':
   b+= [12*ns[i]*(i==j)-E[i][j]+2*ns[i]*ns[j]for i,j in K]
   assert dot(du,b)<0 and all(du[7*k]+dot(du[7*k+1:7*k+7],m[:6])+sum(du[63+l]*m[i]*m[j]for l,(i,j)in enumerate(K))>=0 for k,m in zip(ss,ms))
  else:
   assert kind=='edges'and len(du)==63+15*len(ss) and dot(du[:63],b)<0
   for x,(k,m)in enumerate(zip(ss,ms)):
    d=du[63+15*x:63+15*(x+1)]
    assert du[7*k]+dot(du[7*k+1:7*k+7],m[:6])-dot(d[:9],m)-dot(d[9:],[12*(k==j)-m[j]+2*ns[j]for j in range(6)])>=0
   for x,(k,m)in enumerate(zip(ss,ms)):
    for y in range(x,len(ss)):
     l=ss[y];r=ms[y]
     if not m[l]or not r[k]or sum(max(0,m[j]+r[j]-ns[j])for j in range(9))>1:continue
     val=du[63+15*x+l]+dot(du[63+15*x+9:63+15*(x+1)],r[:6])
     if x!=y:val+=du[63+15*y+k]+dot(du[63+15*y+9:63+15*(y+1)],m[:6])
     assert val>=0
 assert set(C)==set(rows)-set(keep) and len(keep)==2
 return keep
