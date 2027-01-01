from fractions import Fraction as F
from pathlib import Path
import sys
P=Path(__file__).resolve().parent
def inv(X):
 n=len(X);T=[[F(x) for x in r]+[F(i==j)for j in range(n)]for i,r in enumerate(X)]
 for i in range(n):
  a=T[i][i];assert a>0
  T[i]=[x/a for x in T[i]]
  for j in range(n):
   if i!=j:
    a=T[j][i];T[j]=[x-a*y for x,y in zip(T[j],T[i])]
 return [r[n:]for r in T]
def gen(code):
 n=12;M=[[14*(i==j)for j in range(n)]for i in range(n)]
 for i in range(n):
  for j in range(i):
   z=ord(code[i*(i-1)//2+j])-67;assert abs(z) in (1,2);M[i][j]=M[j][i]=z*abs(z)
 K=[[F(70 if i==j else 7 if abs(M[i][j])==1 else 16,63)for j in range(n)]for i in range(n)]
 S=1<<36;chunks=[]
 for ib,A in enumerate((M,K,inv(M),inv(K))):
  q=[round(x*(S if ib else 1))for r in A for x in r];chunks.append(' '.join(map(str,q)))
 return '\n'.join(chunks)+'\n'
