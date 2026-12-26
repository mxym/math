from itertools import product,combinations
from fractions import Fraction
from collections import Counter
W=["aaaaaaaaaaaaaabaaacccaacaccaacaaccaacaaaccaaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaacaacac","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]
CERT={"0,1,5":[288,[[[0],2],[[1],2],[[2],1],[[3,6],1],[[4,8],1],[[5],1],[[7],1]]],"0,1,6":[60,[[[0],1],[[1],1]]],"0,2,5":[332,[[[0],3],[[1],1],[[2,6],1],[[3,10],1],[[4],1],[[5],1],[[7],1],[[8],1],[[9],1]]],"0,2,6":[56,[[[0],2]]],"0,4,5":[316,[[[0],3],[[1],1],[[2],1],[[3],1],[[4],1],[[5],1],[[6],1],[[7],1],[[8],1]]],"0,4,6":[56,[[[0],2]]],"1,1,5":[282,[[[0],2],[[1],2],[[2],1],[[3,6],1],[[4,8],1],[[5],1],[[7],1]]],"1,1,6":[60,[[[0],1],[[1],1]]],"1,2,5":[324,[[[0],3],[[1],1],[[2,6],1],[[3,10],1],[[4],1],[[5],1],[[7],1],[[8],1],[[9],1]]],"1,2,6":[56,[[[0],2]]],"1,4,5":[308,[[[0],3],[[1],1],[[2],1],[[3],1],[[4],1],[[5],1],[[6],1],[[7],1],[[8],1]]],"1,4,6":[56,[[[0],2]]]}
def inv7(C):
 n=len(C); M=[list(r)+[int(i==j)for j in range(n)] for i,r in enumerate(C)]
 for j in range(n):
  k=next((k for k in range(j,n)if M[k][j]%7),None)
  if k is None:return
  M[j],M[k]=M[k],M[j];t=pow(M[j][j],-1,7);M[j]=[u*t%7 for u in M[j]]
  for k in range(n):
   if k!=j:
    t=M[k][j]%7
    if t:M[k]=[(u-t*v)%7 for u,v in zip(M[k],M[j])]
 return [r[n:] for r in M]
def rank(A):
 if not A or not A[0]:return 0
 M=[[Fraction(x)for x in r]for r in A];cnt=0
 for j in range(len(A[0])):
  k=next((k for k in range(cnt,len(A))if M[k][j]),None)
  if k is None:continue
  M[cnt],M[k]=M[k],M[cnt];u=M[cnt][j];M[cnt]=[v/u for v in M[cnt]]
  for k in range(cnt+1,len(A)):
   u=M[k][j];M[k]=[v-u*w for v,w in zip(M[k],M[cnt])]
  cnt+=1
 return cnt
def run(index):
 w=iter(W[index]); A=[[0]*10 for _ in range(10)]
 for i in range(10):
  for j in range(i):
   A[i][j]=A[j][i]={'a':1,'b':-1,'c':2,'d':-2}[next(w)]
 for I in combinations(range(10),6):
  JJ=inv7([[A[i][j] for j in I]for i in I])
  if JJ:break
 assert JJ
 basis=[[A[i][j]for i in I]for j in range(10)]
 rows=[];hist=Counter()
 for X in product(range(7),repeat=6):
  first=next((t for t in X if t),0)
  if first not in (1,2,3):continue
  v=[sum(j*t for j,t in zip(row,X))%7 for row in JJ]
  if sum(j*t for j,t in zip(X,v))%7!=1:continue
  z=[2*sum(j*t for j,t in zip(row,v))%7 for row in basis];k=z.count(0);hist[k]+=1
  if k>=6:rows.append((X,v,[t if t<=3 else t-7 for t in z],k))
 assert sum(hist.values())==8428
 for thr in (5,6):
  R=[r for r in rows if r[-1]>thr]
  for no in (0,1):
   value,cert=CERT[f'{no},{index},{thr}'];multiplicity=[0]*len(R);cost=0
   for subset,mult in cert:
    T=[R[i]for i in subset]
    for x,y in combinations(T,2):assert sum(s*t for s,t in zip(x[0],y[1]))%7==0
    columns=list(zip(*[x[2]for x in T]))
    E=[j for j,col in enumerate(columns)if set(col)<={-2,0,2}]
    I=E if not no else [j for j,col in enumerate(columns)if set(col)<={-2,-1,0,1,2}]
    C=[[x[2][j] for j in I]for x in T]
    cost+=mult*(44-len(E)-len(I)+rank(C))
    for i in subset:multiplicity[i]+=mult
   assert cost==value and all(m>=r[-1]-thr for m,r in zip(multiplicity,R))
   print('PASS mother',index,'no018',no,'base',thr,'price',cost)
 print('actual F7 norm-one projective sample',sorted(hist.items()))
for i in (1,2,4):run(i)
