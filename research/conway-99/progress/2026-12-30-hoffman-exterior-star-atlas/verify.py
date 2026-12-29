from itertools import combinations,product
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import subprocess
from fractions import Fraction as F
here=Path(__file__).resolve().parent
def rankQ(G):
 A=[r.copy() for r in G];n=0;old=1
 while A:
  i=next((i for i in range(len(A))if A[i][i]),None)
  if i is None:assert all(not any(r)for r in A);return n
  p=A[i][i];assert p>0
  J=[s for s in range(len(A))if s!=i]
  V=[[(p*A[a][b]-A[a][i]*A[i][b])for b in J]for a in J]
  assert all(x%old==0 for r in V for x in r)
  A=[[x//old for x in r]for r in V];n+=1;old=p
 return n
def finite(G):
 A=[[x%7 for x in r]for r in G];n=0;det=1
 while A:
  l=len(A);i=next((i for i in range(l)if A[i][i]),None)
  if i is None:
   s=next(((i,j)for i,j in combinations(range(l),2)if A[i][j]),None)
   if s is None:break
   i,j=s;R=[(a+b)%7 for a,b in zip(A[i],A[j])];a=(R[i]+R[j])%7
   for k in range(l):A[i][k]=A[k][i]=R[k]
   A[i][i]=a
  p=A[i][i];J=[s for s in range(l)if s!=i];A=[[(A[a][b]-A[a][i]*pow(p,-1,7)*A[b][i])%7 for b in J]for a in J]
  n+=1;det=det*p%7
 return n,('sq' if det in (1,2,4) else 'ns')
def polar(q,n,s,m):
 a=F(3*q-s,7)
 proj=(n-F(11*q*q,9))-F(7,3)*(m+F(2*q*s,9)+F(22*q*q,81)-(s+F(22*q,9))**2/49)
 assert 9*proj==9*(n-2*q*q)-21*(m-a*a)
 return 9*proj
def main():
 with TemporaryDirectory()as t:
  exe=Path(t)/'atlas';subprocess.run(['g++','-O3','-std=c++17',str(here/'atlas.cpp'),'-o',str(exe)],check=True)
  p=subprocess.run([str(exe)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);print(p.stderr.decode().strip())
 data=[list(map(int,r.split()))for r in p.stdout.splitlines()];edges=list(combinations(range(10),2));R=Counter();S=Counter();weak=[];orbs=Counter()
 for m,k in data:
  A=[[0]*10 for i in range(10)]
  for b,(i,j)in enumerate(edges):
   if m>>b&1:A[i][j]=A[j][i]=1
  assert tuple(map(sum,A))==(3,)*4+(4,)*6 and all(not A[i][i+1]for i in (4,6,8))
  L=[[5*int(i==j)+1-A[i][j]-3*int(i>=4 and (i^1)==j)for j in range(10)]for i in range(10)]
  n=rankQ(L);R[n]+=1;z=finite(L);S[z]+=1;orbs[(n,z)]+=k
  if n!=10:weak.append((m,k));v=[1]*4+[-1]*6;assert all(sum(a*b for a,b in zip(row,v))==0 for row in L)
 assert sum(k for m,k in data)==3386147 and len(data)==3417 and R=={9:1,10:3416}
 exceptional=sum(1<<b for b,(i,j) in enumerate(edges)if (j<4 or i>=4 and i//2!=j//2))
 assert weak==[(exceptional,1)]
 for a in range(4):assert -2-3*(-1)-(1+2*(a-(3-a)))!=0
 print('real',sorted(R.items()),'F7 nondegenerate part',sorted(S.items()),'labelled',sorted(orbs.items()))
 for q,n,s,m in product(range(-4,5),range(60),range(-24,25),range(4)):polar(q,n,s,m)
 assert [polar(1,21,-4,2*k+4)for k in range(4)]==[108,66,24,-18]
 assert polar(1,21,3,3)==108 and polar(0,18,0,6)==36
 print('low121 residues 108,66,24; the last forces actual 024. high121=108; t3 018=36. PASS')
if __name__=='__main__':main()
