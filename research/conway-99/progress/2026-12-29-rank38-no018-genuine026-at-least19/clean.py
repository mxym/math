"""Test every F7 vector against both literal 14-clean-Fano templates."""
from fractions import Fraction
from itertools import combinations,product
from collections import Counter,defaultdict
from math import lcm
from sys import argv
MAXCOST=1
W=['aaaaaaaaaaaaaabaaaabdaaabcdaaaabcadbaaacbbccaaaacbcbacbaacbbaabbbbacabbaabbbbacaabbaabbbbaa','aaaaaaaaaaaaaabaaacbbaabdaacaacabbaaaadbaaaacacaabbababacbbbbaaaadcaaabbabababcabbbbaaaabad']
def inverse(A,p):
 n=len(A);T=[[Fraction(x) if not p else x%p for x in row]+[int(i==j) for j in range(n)]for i,row in enumerate(A)]
 for k in range(n):
  h=next((i for i in range(k,n)if T[i][k]),None)
  if h is None:return
  T[k],T[h]=T[h],T[k];s=T[k][k]
  T[k]=[x/s if not p else x*pow(s,-1,p)%p for x in T[k]]
  for i in range(n):
   if i!=k:
    a=T[i][k];T[i]=[x-a*y if not p else (x-a*y)%p for x,y in zip(T[i],T[k])]
 return [row[n:]for row in T]
def principal(A,ids):return [[A[i][j]for j in ids]for i in ids]
def mul(v,M):return [sum(a*b for a,b in zip(v,col)) for col in zip(*M)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def psd_recipe(A):
 ids=[]
 for i in range(len(A)):
  new=ids+[i];s=inverse(principal(A,new),0)
  if s is not None:ids=new
 B=inverse(principal(A,ids),0);den=lcm(*(x.denominator for row in B for x in row));B=[[int(x*den)for x in row]for row in B]
 coeff=[[A[i][j]for i in ids]for j in range(len(A))]
 def ok(t,di):
  u=[t[i]for i in ids];z=mul(u,B)
  return all(dot(z,coeff[j])==den*t[j]for j in range(len(t)) if j not in ids) and dot(z,u)<=den*di
 return ok
if not __debug__: raise RuntimeError('assertions required')
for word in W:
 n=14;G=[[14*int(i==j)for j in range(n)]for i in range(n)];k=0
 for i in range(n):
  for j in range(i):G[i][j]=G[j][i]={'a':2,'b':-2,'c':4,'d':-4}[word[k]];k+=1
 assert k==len(word)==91
 gu=[[70 if i==j else -2 if abs(G[i][j])==2 else -20 for j in range(n)]for i in range(n)]
 realok=psd_recipe(G);unsok=psd_recipe(gu)
 ids=None
 for id0 in combinations(range(n),6):
  S=inverse(principal(G,id0),7)
  if S is not None:ids=id0;break
 assert ids is not None
 cons=tuple(tuple(G[i][j]%7 for j in ids) for i in range(n));base=Counter();succ=Counter();hist=Counter()
 for v in product(range(7),repeat=6):
  if not any(v) or next(x for x in v if x)>3:continue
  prod=tuple(dot(v,y)%7 for y in cons)
  if 0 in prod or sum(prod[i]*a for i,a in zip(ids,v))%7:continue
  t=tuple([0,1,2,-4,4,-2,-1][a]for a in prod);h=sum(abs(a)==1 for a in t)
  if h>MAXCOST:continue
  base[h]+=1
  if not realok(t,14):continue
  a0=[7 if abs(a)==1 else -2 if abs(a)==2 else -20 for a in t];big=[i for i in range(n)if abs(t[i])==4];m=0
  for c in range(MAXCOST+1-h):
   for sel in combinations(big,c):
    aq=a0.copy()
    for i in sel:aq[i]=16
    if unsok(aq,70):succ[h,c]+=1;m+=1
  if m:hist[h]+=1
 assert not succ and not hist and base==({0:7,1:20} if word==W[0] else {0:10,1:24})
 print('TEMPLATE',ids,'BASIC',sorted(base.items()),'TYPES',sorted(succ.items()),'DISTINCT',sorted(hist.items()),flush=True)
