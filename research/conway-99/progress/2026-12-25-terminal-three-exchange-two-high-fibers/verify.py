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
 allkeys={'%i-%i-%i'%(i,n,j)for i,n,j,C in dom()}
 rem={(21,n,j)for n in (1,2,3)for j in(9,31,39)}
 assert allkeys-done=={'%i-%i-%i'%r for r in rem} and len(done)==532
 for i,n,j,C in dom():
  if(i,n,j)not in rem:continue
  H=[(f,N)for f,N in C if f[3]>=3];assert sum(N for f,N in H)==4 and all(f[3]==3 and N==1 for f,N in H)
  pc=[(f[0],f[1])for f,N in H]
  common=[e for c,e in pc if c==(-1,-1,-1)];assert sorted(e.bit_count()for e in common)==[1,2] and common[0]^common[1]==7
  single=[c.index(-1)for c,e in pc if c.count(-1)==1 and e==0];assert len(single)==2 and len(set(single))==2
  lift=[f[0].index(1)for f,N in C if f[3]==2 and max(f[0])==1 for _ in range(N)]
  assert sorted(lift)==sorted(single)
 print('PASS last nine labelled patterns: two common-negative high3 and two free private-negative high3; two private-positive height-two roots identified.')
 print('PASS real height branches',len(done),'of',domain,dict(T),'unclosed',domain-len(done))
if __name__=='__main__':main()
