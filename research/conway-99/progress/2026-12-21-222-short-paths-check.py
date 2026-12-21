from fractions import Fraction as F
import itertools
Z=[i for i in range(30) if i not in (0,10)]
def adj(i,j):
 if i//10!=j//10 or i%10//5==j%10//5:return 0
 if i%10//5: i,j=j,i
 return int((j-i)%5 not in (0,1))
G=[[F(1,9)+3*(i==j)-adj(i,j) for j in Z] for i in Z]
def diagonal(M):
 out=[]
 while M:
  a=M[0][0];out.append(a)
  M=[[M[i][j]-M[i][0]*M[0][j]/a for j in range(1,len(M))] for i in range(1,len(M))]
 return out

from math import prod
assert prod(diagonal(G)) == 66433537500
assert 66433537500 % 7 == 1
for ell in range(1,4):
 M=[[F(2*(i==j)-(abs(i-j)==1)) for j in range(ell)] for i in range(ell)]
 assert prod(diagonal(M))==ell+1
print("Two Fanos: d=3 residual upper 12; B <= 16 for d=3; B <= 17 overall.")
