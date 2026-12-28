from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import os,sys,shutil,hashlib
p=Path(__file__).resolve().parent
with TemporaryDirectory() as t:
 os.chdir(t)
 for f in ['one.py','sym.py']:shutil.copy(p/f,f)
 run([sys.executable,'one.py'],check=True)
 assert len(Path('gamma3.txt').read_text().splitlines())==752
 for name,src,inp,out in [('pos','positive.cpp','gamma3.txt','label'),('canon','gamcanon.cpp','label','rep'),('join','glue37.cpp','rep','arcs')]:
  run(['c++','-std=c++17','-O2',str(p/src),'-o',name],check=True)
  with open(inp,'rb')as a,open(out,'wb')as b:run(['./'+name],stdin=a,stdout=b,check=True)
 l=[x.split()for x in Path('arcs').read_text().splitlines()];E=[tuple(map(int,t[1:]))for t in l if t[0]=='E'];S={int(t[1]):(int(t[2]),int(t[3])) for t in l if t[0]=='R'};H={int(t[0]):list(map(int,t[1:]))for t in (v.split()for v in Path('rep').read_text().splitlines())};P=15|7<<14;N=((1<<25)-1)^P
 assert len(H)==2004 and len(S)==118 and len(E)==801 and [sum(int(t[i])for t in l if t[0]=='R')for i in (4,5,6)]==[2642,2077,1928]
 def reach(i):
  z={i}
  while (u:=z|{v for k,v in E if k in z})!=z:z=u
  return z
 V=set(S);results={}
 while V:
  k=min(V);T={j for j in reach(k) if k in reach(j)};V-=T
  if len(T)==1:
   assert (k,k) not in E;continue
  W={}
  for i in T:
   j,e=S[i];a=H[j];L=a[2*e]&N&~(1<<(4+e));R=a[2*e+1]&N&~(1<<(4+e));bb=sum((a[z]&R).bit_count()for z in range(25)if L>>z&1)
   W[i]=[a[4]>>5&1,bb,(a[4+e]&N).bit_count()]
   if len(T)==52:assert not (a[4]|a[5])&N
   if len(T)==28:assert (a[4]|a[5])&N
  n=len(T);cost=[];edges=[(i,j)for i,j in E if i in T and j in T]
  for q in range(3):
   z=[{i:0 for i in T}]
   for s in range(n):
    nex={j:min(z[-1][i]+W[i][q]for i,h in edges if h==j)for j in T};z.append(nex)
   cost.append(min(max(F(z[n][j]-z[k][j],n-k)for k in range(n))for j in T))
  for q,price in enumerate(cost):
   # A potential inequality also verifies the lower bound without any cycle-mean formula:
   d={i:0 for i in T}
   for _ in range(n-1):
    dd=dict(d)
    for i,j in edges:dd[j]=min(dd[j],d[i]+price.denominator*W[i][q]-price.numerator)
    d=dd
   assert all(d[j]<=d[i]+price.denominator*W[i][q]-price.numerator for i,j in edges)
  results[n]=cost
 assert results=={52:[0,3,0],28:[F(1,3),F(7,3),F(2,3)]}
 print('PASS: 59 marked tight mothers; 2642 -> 2077 -> 1928 marked gluings; 801 transitions; recurrent weights',results)
