from large22 import *
from math import comb
from fractions import Fraction as F
def psd(G):
 a=[list(v)for v in G];den=1
 for i in range(len(a)):
  p=a[i][i]
  if p<0:return False
  if p==0:
   if any(a[i][j]for j in range(i+1,len(a))):return False
   continue
  for j in range(i+1,len(a)):
   for k in range(j,len(a)):
    s=p*a[j][k]-a[i][j]*a[i][k];assert s%den==0
    a[j][k]=a[k][j]=s//den
  den=p
 return True
def maxh():
 mx={};dists={};nn=0
 for B in fam():
  n=len(B);G=[]
  def go(ww):
   nonlocal nn
   if len(ww)==n:
    nn+=1;h=max(ww);d=sum(comb(t,2)for t in ww)
    if d>=mx.get(h,-1):mx[h]=d;dists[h]=(ww,B)
    return
   i=len(ww)
   for m in range(2,8):
    xx=ww+(m,)
    Q=[[(28*x-3*x*x)if j==k else (3 if B[j][k]==6 else 5)*x*y for k,y in enumerate(xx)]for j,x in enumerate(xx)]
    if psd(Q):go(xx)
  go(())
 print('weighted positive family',nn,'max native pairs by top',mx)
 assert nn==7023 and mx=={2:6,3:18,4:30,5:25,6:25,7:22};return mx
if __name__=='__main__':maxh()
