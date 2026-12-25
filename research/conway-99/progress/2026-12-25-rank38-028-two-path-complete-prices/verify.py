from pathlib import Path
from itertools import combinations
from tempfile import TemporaryDirectory
import subprocess
here=Path(__file__).resolve().parent
def bal(n,x):
 q,r=divmod(x,n)
 return n*q*q+r*(2*q+1)
for m,z0,z1,z2,target in [(2,-1,-1,-2,12),(7,-3,-5,-6,195),(8,-4,-7,-9,252),(9,-4,-7,-9,321)]:
 s=8*z0+4*z1+2*z2
 n2=12*(8*z0*z0+4*z1*z1+2*z2*z2)-8*z1*z2+2*s*s
 xK=-16*z0-4*z1
 onT=4*z2*z2+2*(2*z1)**2
 sumS=32*z0+20*z1+12*z2
 sumV=80*z0+32*z1+12*z2-19*m
 assert (23*m*m+2*m*xK+n2-onT-bal(14,sumS)-bal(71,sumV))//2==target
def determinant(G):
 A=[[v%7 for v in row]for row in G];d=1
 for j in range(len(A)):
  k=next((i for i in range(j,len(A))if A[i][j]),None)
  if k is None:return 0
  if j!=k:A[k],A[j]=A[j],A[k];d=-d
  d=d*A[j][j]%7;iv=pow(A[j][j],-1,7)
  for i in range(j+1,len(A)):
   z=A[i][j]*iv%7;A[i]=[(v-z*w)%7 for v,w in zip(A[i],A[j])]
 return d%7
with TemporaryDirectory() as tmp:
 for n,source,k,expected in [(9,'nine',6,(1670,2681,3137,0)),(8,'eight',6,(11963,46633,159747,2)),(7,'seven',4,(236,3113,271352,26))]:
  exe=Path(tmp)/'audit'
  subprocess.run(['c++','-std=c++17','-O2',str(here/(source+'.cpp')),'-o',str(exe)],check=True)
  lines=subprocess.check_output([str(exe)],text=True).splitlines();out=lines[-1].split()
  assert out[0:2]==['blue','graphs'] and (int(out[2]),int(out[5]),int(out[7]),len(lines)-1)==expected
  ranks=list(map(int,out[9:17]));assert sum(ranks)==expected[2] and ranks[k]==expected[3]and not any(ranks[:k])
  for row in lines[:-1]:
   name,h,f,l=row.split();assert name=='candidate';h,f,l=map(int,(h,f,l))
   G=[[5]*n for _ in range(n)]
   for j,(a,b)in enumerate(combinations(range(n),2)):G[a][b]=G[b][a]=(5-(8 if h>>j&1 else 7 if f>>j&1 else 11 if l>>j&1 else 10))%7
   ds={determinant([[G[a][b]for a in w]for b in w])for w in combinations(range(n),k)}-{0}
   assert ds and (ds<={3,5,6}if n==8 else ds<={1,2,4})
  print(n,'analytic blue domain and all modular Gram/discriminant checks:',expected)
print('PASS: any fixed 2P3 terminal-four 028 across all positive pairs <=7, and nonnative <=6.')
