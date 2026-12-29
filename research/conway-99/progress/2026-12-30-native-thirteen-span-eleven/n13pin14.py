from itertools import combinations
from collections import Counter
from pathlib import Path
def kernel(A,p=7):
 m=[r[:]for r in A];t=0;P=[]
 for j in range(len(m[0])):
  r=next((k for k in range(t,len(m))if m[k][j]%p),None)
  if r is None:continue
  m[t],m[r]=m[r],m[t];v=pow(m[t][j],-1,p);m[t]=[x*v%p for x in m[t]]
  for k in range(len(m)):
   if k!=t:
    h=m[k][j];m[k]=[(x-h*y)%p for x,y in zip(m[k],m[t])]
  P.append(j);t+=1
 return [[int(i==j)if i not in P else (-m[P.index(i)][j])%p for i in range(len(A[0]))]for j in range(len(A[0]))if j not in P]
def scan():
 G=list(open('cubic14.tsv'));z=[]
 for l in open('pin14bad.tsv'):
  idx,*mate=map(int,l.split());a=list(map(int,G[idx].split()));H=[(i,j)for i,j in combinations(range(14),2)if a[i]>>(13-j)&1];K=[(i,j)for i,j in combinations(range(14),2)if (i,j)not in H and mate[i]!=j];M=[[6 if i==j else -3 if mate[i]==j else -int(tuple(sorted([i,j]))in H)for j in range(14)]for i in range(14)];ker=kernel(M);assert len(ker)==6 and len(H)==21 and len(K)==63
  ev=[tuple((w[i]+w[j])%7 for w in ker)for i,j in H];words=Counter(tuple(sum(z)%7 for z in zip(*(ev[j]for j in Q)))for Q in combinations(range(21),4));target=[tuple((sum(w)-3*(w[i]+w[j]))%7 for w in ker)for i,j in K];z.append((idx,sum(words[t]==0 for t in target)))
 assert sorted(z)==[(110,57)]*4+[(530,42)]*8;return len(z)
if __name__=='__main__':scan()
