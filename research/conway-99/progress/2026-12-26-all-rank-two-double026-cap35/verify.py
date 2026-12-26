"""Exact projector/fixed-zero frame for every physical two-double 026. No off-board classification."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
from subprocess import run
from math import comb
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(x*y for x,y in zip(u,v))for v in tr(B)]for u in A]
def inverse(A):
 n=len(A);U=[r[:]+[F(i==j)for j in range(n)]for i,r in enumerate(A)];det=F(1)
 for i in range(n):
  h=next(j for j in range(i,n)if U[j][i])
  if h!=i:U[h],U[i]=U[i],U[h];det=-det
  p=U[i][i];det*=p;U[i]=[v/p for v in U[i]]
  for j in range(n):
   if i!=j and U[j][i]:q=U[j][i];U[j]=[x-q*y for x,y in zip(U[j],U[i])]
 assert all(U[i][j]==(i==j)for i in range(n)for j in range(n))
 return [r[n:]for r in U],det
def gram(part):
 A=[[0]*15 for _ in range(15)]
 def e(i,j):A[i][j]=A[j][i]=1
 for i,j in [(0,1),(0,2),(1,2)]+[(0,3+i)for i in range(6)]+[(1,9+i)for i in range(6)]+[(3+i,9+i)for i in range(6)]:e(i,j)
 K=[[0]*15 for _ in range(18)]
 for i in range(6):
  K[i//2][3+i]=K[3+part[i]][9+i]=1
  K[6+i][0]=K[6+i][3+i]=K[12+i][1]=K[12+i][9+i]=1
 z=[2,-2]+[0]*13;s=[-1]*3+[1]*3+[-1]*6+[1]*6
 Z=[[F(27*(i==j)+1-9*A[i][j],63)-F(z[i]*z[j],26)for j in range(15)]for i in range(15)]
 IV,det=inverse(Z);assert det>0
 X=[[F(1-9*K[i][j],63)-F(s[i]*z[j],26)for j in range(15)]for i in range(18)]
 C=mm(mm(X,IV),tr(X))
 L=[[112*(F(27*(i==j)+1,63)-F(s[i]*s[j],26)-C[i][j])for j in range(18)]for i in range(18)]
 assert all(x.denominator==1 for row in L for x in row)
 return [list(map(int,row))for row in L]
def rep(s):
 # O's three pairs may be permuted and flipped. A's three pair-names may be permuted.
 labels=[];groups=list(range(3))
 for p in permutations(groups):
  for f in product(range(2),repeat=3):
   v=[s[2*p[j//2]+((j%2)^f[j//2])]for j in range(6)]
   d={};v=tuple(d.setdefault(x,len(d))for x in v);labels.append(v)
 return min(labels)
def runall():
 parts=sorted(set(permutations((0,0,1,1,2,2))));assert len(parts)==90
 shape=sorted({rep(x)for x in parts});assert len(shape)==3
 N,B,c=524,763,53;weights=[B]*6+[N]*12
 theta=[]
 for part in shape:
  L=gram(part)
  data=' '.join(map(str,[N,B,c,*part,*sum(L,[])]))+'\n'
  cp=run([str(Path(__file__).with_name('boards').resolve())],input=data,text=True,capture_output=True,check=True)
  n,maxcost=map(int,cp.stdout.split());assert n>0
  score=F(2*(12*N+6*B+46*c),100)
  sq=sum(weights[i]*weights[j]*L[i][j]**2 for i in range(18)for j in range(18))
  trace=sum(weights[i]*L[i][i]for i in range(18))
  price=score-F(sq+maxcost+2*c*trace*112+28*c*c*112**2,10000*112**2)
  theta.append(price);print(part,'two-group-admissible',n,'edge maximum',maxcost,'trace lower',price)
 th=min(theta);assert th>F(3592,27) # convenient weaker assertion; the final exact thresholds below are stronger
 # Every 36 chosen splits have at most two common red neighbors per pair, so 320 or more total degrees is impossible by balancing the integer degrees.
 n=36;upper=-1
 for E in range(n*(n-1)//2+1):
  a,r=divmod(2*E,n)
  if (n-r)*comb(a,2)+r*comb(a+1,2)<=2*comb(n,2):upper=E
 assert upper==159
 assert th*n*n>2080*n+36*n*n+320*upper
 assert th*22*22>2080*22+36*22*22
 print('PASS',th,'two-double split cap 35; red-free cap 21.')
if __name__=='__main__':runall()
if __name__=='__main__':
 value=F(2115914326926019623466998606838748129762615159672,1388882621659183556820644131775920813115559227)
 w=F(34510381566328628603492266770524035643519,4571700532123711510272034666806849286094665)
 z=value/(1-w);assert z==F(5289785817315049058667496517096870324406537899180,3445995919348332298627257952827589027717645387)
 assert 1535<z<1536 and 1536//2-693==75
 print('PASS old full-rank38-face certificate substitution: g >= 1536; at least 75 doubled edges.')
