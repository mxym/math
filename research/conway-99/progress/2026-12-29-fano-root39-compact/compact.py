import sys
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
def sm(k):return 0 if k%7==0 else (1 if k%7 in (1,2,4) else -1)
def rankdet(A):
 X=[[u%7 for u in row]for row in A];r=0;d=1
 for j in range(len(X)):
  v=next((i for i in range(r,len(X))if X[i][j]),None)
  if v is None:continue
  if v!=r:X[r],X[v]=X[v],X[r];d=-d
  a=X[r][j];d=d*a%7;X[r]=[u*pow(a,-1,7)%7 for u in X[r]]
  for i in range(r+1,len(X)):
   if X[i][j]:
    a=X[i][j];X[i]=[(v-a*u)%7 for v,u in zip(X[i],X[r])]
  r+=1
 return r,d if r==len(X) else 0
def bal(n,s):return (n-s%n)*comb(s//n,2)+(s%n)*comb(s//n+1,2) if n>0 and 0<=s<=3*n else (0 if n==s==0 else 1000000)
def bound():
 vals=[bal(12,32+i-j)+bal(24,32-i+j)+bal(1,i)+bal(22,32-i-j)+bal(1,j)for i in range(4)for j in range(4)]
 assert min(vals)==43
 assert 14+43>2*comb(8,2)
 assert 18+bal(12,36)+bal(24,36)+bal(24,36)>2*comb(9,2)
def main():
 prs=list((i,j) for j in range(10)for i in range(j));tw=[(4,5),(6,7),(8,9)];Mhist=Counter();disc=Counter();ch=Counter()
 with open('spectra.txt')as f:
  for line in f:
   m,r1,r2,r7=map(int,line.split());edge=lambda x,y:(m>>prs.index(tuple(sorted((x,y)))))&1
   h=(m&63).bit_count(); A=[[0]*4 for i in range(4)];A[0][0]=3+h
   for i,(x,y)in enumerate(tw,1):
    A[0][i]=A[i][0]=4*sum(edge(t,x)-edge(t,y)for t in range(4));A[i][i]=1
    for j,(u,v)in enumerate(tw[:i-1],1):A[i][j]=A[j][i]=2+4*(edge(u,x)-edge(u,y)-edge(v,x)+edge(v,y))
   r,d=rankdet(A);assert 32+r==r7
   assert r1==(8 if h==6 else 9) and r2==9
   Mhist[h]+=1;disc[r,sm(d)]+=1;ch[h,r,sm(d)]+=1
 print('norm classes',sorted(disc.items()));print('charts',sorted(ch.items()))
 assert list(Mhist[i]for i in range(7))==[2647,13371,13723,3519,242,5,1]
 bound()
if __name__=='__main__':main()

