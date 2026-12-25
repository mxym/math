import json,sys,subprocess,tempfile
from pathlib import Path
from physical import dom,mixing,starinput,starrows
from itertools import combinations
def arithmetic(p):
 y=dict(p);assert len(p)==len(y)and all(type(i)is int and type(v)is int for i,v in p)
 return y
def vMix(C,p):
 R,eq,edges,B=mixing(C);y=arithmetic(p);assert all(0<=i<len(B)for i in y)and sum(y.get(i,0)*b for i,b in enumerate(B))<0
 assert all(y.get(i,0)>=0 for i in range(eq,len(B)))
 mult=[(s,r,t)for i,(s,r,b)in enumerate(R)if (t:=y.get(i,0))]
 for j,(i,k)in enumerate(edges):
  val=y.get(len(R)+j,0)
  for source,r,c in mult:
   if source==i:val+=c*r[k]
   if source==k:val+=c*r[i]
  assert val>=0
 return len(edges)+len(B)-eq
def vStar(C,p,exe):
 F=[a for a,n in C];m=len(F);raw=subprocess.run([str(exe)],input=starinput(C).encode(),stdout=subprocess.PIPE,check=True).stdout
 L=[];v=0
 for i in range(m):
  n=int.from_bytes(raw[v:v+4],sys.byteorder);v+=4;L.append((n,memoryview(raw)[v:v+n*m]));v+=n*m
 assert v==len(raw)
 if p and p[0]=='empty':assert L[p[1]][0]==0;return 0
 R=starrows(C);y=arithmetic(p);assert all(0<=i<len(R)for i in y)and sum(R[i][-1]*c for i,c in p)<0
 for t,(n,Z)in enumerate(L):
  i0=0;lin=[0]*m;quad=[]
  for r,scale in p:
   typ,i,j,b=R[r]
   if typ==0:i0+=scale*(i==t)
   elif typ==1:
    if t==i:lin[j]+=scale
    elif t==j:lin[i]-=scale
   elif typ==2:
    if t==i:lin[j]+=scale
    quad.append((i,j,scale))
   elif F[t][0][typ-3]==1:
    if i!=j:quad.append((i,j,scale))
  pp=[(i,j,z)for r,z in p for typ,i,j,b in [R[r]] if typ>=3 and i==j and F[t][0][typ-3]==1]
  lin=[(j,z)for j,z in enumerate(lin)if z]
  for h in range(0,m*n,m):
   s=Z[h:h+m]
   w=i0+sum(z*s[j] for j,z in lin)+sum(z*s[i]*s[j]for i,j,z in quad)+sum(z*(s[i]*(s[i]-1)//2)for i,j,z in pp)
   assert w>=0,(t,h//m,w)
 return sum(n for n,s in L)
def main():
 from collections import Counter
 if len(sys.argv)>1:directory=Path(sys.argv[1])
 else:directory=Path('.')
 manifest=directory/'prices.json'
 if manifest.exists():allp=json.loads(manifest.read_text())
 else:allp={p.stem:json.loads(p.read_text())for p in directory.glob('*.json')}
 T=Counter();domain=0;done=set()
 with tempfile.TemporaryDirectory()as d:
  exe=Path(d)/'hstar';subprocess.run(['c++','-O3','-std=c++17',str(Path('hstar.cpp').resolve()),'-o',str(exe)],check=True)
  for i,n,j,C in dom():
   domain+=1;k='%i-%i-%i'%(i,n,j)
   if k not in allp:continue
   h,p=allp[k];done.add(k)
   t=vMix(C,p)if h=='mix' else vStar(C,p,exe)
   T[h]+=1;T['columns']+=t
 assert domain==541 and done==set(allp)
 assert done=={'%s-%s-%s'%(i,n,j)for i,n,j,C in dom()if i==50} and len(done)==106
 print('PASS: seven-family terminal mixed 10/10/11 entire mother 50, 58+48=106 height tables ruled out.',dict(T))
if __name__=='__main__':main()
