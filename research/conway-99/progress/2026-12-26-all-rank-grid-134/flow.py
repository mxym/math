from fields import *
from anchor import deg
def system(E,g,B):
 zero=(0,0,0);F=tuple(v for v in product(range(-3,4),repeat=3)if v>zero and form(g,v,v)==2);P=Counter()
 for t,m in enumerate(B):
  for z in m:P[t,z]+=1
 for h in range(7):P[21+h,zero]=2
 P[28,zero]=1;rows={};rhs=[];K=sorted(P);extra=[];ub=[];col=[]
 def row(q,v,e=False):
  if q not in rows:rows[q]=len(rhs);rhs.append(v);extra.append(e)
  return rows[q]
 for i,(t,z)in enumerate(K):
  siz=P[K[i]]
  for p in range(29):
   d=deg(E,t,z,p)
   if d:row(('d',i,p),siz*d)
  for k in range(3):row(('e',i,k),-4*siz*z[k])
  for j,v in enumerate(F):
   x=dot(v,z)
   for e,w in zip((1,-1),((0,4)if x>0 else(4,0)if x<0 else(1,1))):row(('u',i,j,e),siz*w,not x and not 21<=t<28)
 for i,(t,z)in enumerate(K):
  for j in range(i,len(K)):
   p,w=K[j];cc=Counter();d=deg(E,t,z,p);e=deg(E,p,w,t)
   if not(d and e)or any(dot(v,z)*dot(v,w)==1 for v in F):continue
   hi=min(P[K[i]]*d,P[K[j]]*e,P[K[j]]*P[K[i]])if i!=j else min(P[K[i]]*d//2,P[K[i]]*(P[K[i]]-1)//2)
   if not hi:continue
   for h,a,r,b in ((i,z,p,w),(j,w,t,z)):
    cc[rows['d',h,r]]+=1
    for k in range(3):
     if b[k]:cc[rows['e',h,k]]+=b[k]
    for k,v in enumerate(F):
     w2=dot(v,b)
     if w2:cc[rows['u',h,k,w2]]+=1
   ub.append(hi);col.append(tuple(cc.items()))
 for i,x in enumerate(extra):
  if x:ub.append(rhs[i]);col.append(((i,1),))
 return col,rhs,ub
def recheck(exe,E,g,B,ids,tmp,limit):
 import subprocess
 from pathlib import Path
 fname=Path(tmp)/'flow-output'
 with fname.open('w')as output:
  with subprocess.Popen([str(exe),str(limit)],stdin=subprocess.PIPE,stdout=output)as pr:
   for j in ids:
    c,b,u=system(E,g,B[j]);h=['%d %d %d'%(j,len(b),len(c)),' '.join(map(str,b))]
    h.extend('%d %d %s'%(n,len(row),' '.join('%d %d'%t for t in row))for n,row in zip(u,c))
    pr.stdin.write(('\n'.join(h)+'\n').encode())
   pr.stdin.close();assert pr.wait()==0
 out=[tuple(map(int,l.split()))for l in fname.read_text().splitlines()]
 assert [i for i,z,n in out]==ids and all(z in (0,1,2) and 1<=n<=limit+1 for j,z,n in out)
 return [j for j,z,n in out if z],sum(n for j,z,n in out)
