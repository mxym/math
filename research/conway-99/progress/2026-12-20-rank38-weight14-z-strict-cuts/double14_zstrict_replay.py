"""Induced 31-vertex fixed certificates; no optimization library required."""
from double14_zcycle import forms,adj,det
from double14 import S
from collections import Counter
from pathlib import Path
import json

def L(n,t):
 q,r=divmod(t,n);return (n-r)*q*q+r*(q+1)**2
def verify(g,v,gate):
 n=len(g);s=sum(v);av=[sum(v[k]for k in range(n)if a>>k&1)for a in g]
 sq=sum(x*x for x in v);vAv=sum(a*b for a,b in zip(v,av))
 if gate=='M14':return s%9==0 and 3*sq-vAv+s*s//9==2
 degD=[0,2,2,2,2,3,3]*2+[x.bit_count()for x in g[14:]]
 sd=sum(a*b for a,b in zip(degD,v));ss=14*s-sum(av)-sd
 Q=12*sq-vAv+2*s*s-sum(a*a for a in av)
 return L(7,sd)+L(61,ss)>Q
def run():
 dd=json.loads(Path('strict-31.json').read_text());rows={tuple(r[:2]):r for r in dd};assert len(rows)==len(dd)
 got=Counter()
 for t in range(3):
  for i,(path,cycle)in enumerate(forms(t)):
   if (t,i)not in rows:continue
   _,_,q,zz,checks=rows[t,i];z=adj(t,path,cycle)
   mat=[[3*(i==j)-int(b>>j&1)for j in range(17)]+[1]for i,b in enumerate(z)]+[[1]*17+[20]]
   assert det(mat)>0
   g=S+[b<<14 for b in z];v=[-q*x for x in [7,4,4,4,4,3,3]*2]+zz
   for c in checks:assert verify(g,v,c);got[c]+=1
 print('distinct strict topologies:',len(dd),'receipts by selected gate:',dict(got))
if __name__=='__main__':run()
