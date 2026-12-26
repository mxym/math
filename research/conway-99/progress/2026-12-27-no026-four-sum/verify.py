from itertools import combinations,product
from collections import Counter
def families(n=8):
    # Every component of the positive-pair graph is a path or a simple cycle.
    # Store (order,kind,edge-color word); reversing paths or rotating/reversing cycles is harmless.
    parts=[]
    for k in range(1,n+1):
      for cycle in range(1+(k>=3)):
        l=k if cycle else k-1
        for w in product((1,2),repeat=l):  # +1/+2 means real +2/+4
          if sum(w)>6:continue
          if any(w[i]+w[i+1]==4 for i in range(l-1)) or (cycle and w[0]==w[-1]==2):continue
          images={w,w[::-1]}
          if cycle:images={u[i:]+u[:i] for u in images for i in range(l)}
          if min(images)!=w:continue
          parts.append((k,cycle,w))
    def rec(start,left,price,p):
      if left==0:yield p;return
      for i in range(start,len(parts)):
        k,c,w=parts[i]
        if k<=left and sum(w)<=price:yield from rec(i,left-k,price-sum(w),p+[parts[i]])
    yield from rec(0,n,6,[])
def rank7(M):
    A=[[x%7 for x in r]for r in M];i=0
    for j in range(len(A)):
      p=next((k for k in range(i,len(A))if A[k][j]),None)
      if p is None:continue
      A[i],A[p]=A[p],A[i];q=pow(A[i][j],-1,7)
      for k in range(i+1,len(A)):
       if A[k][j]:
        z=A[k][j]*q%7
        for m in range(j,len(A)):A[k][m]=(A[k][m]-z*A[i][m])%7
      i+=1
    return i
def mats(p):
  n=8;A=[[7 if i==j else -1 for j in range(n)]for i in range(n)];d=[0]*n;s=0
  for k,c,w in p:
    for j,x in enumerate(w):
      a,b=s+j,s+(j+1)%k;A[a][b]=A[b][a]=x;d[a]+=x+1;d[b]+=x+1
    s+=k
  def rec(i):
    if i==n:
      assert all(sum(r)==0 for r in A)
      yield [r.copy()for r in A];return
    elig=[j for j in range(i+1,n)if A[i][j]<0 and d[j]>0]
    if not 0<=d[i]<=len(elig):return
    for S in combinations(elig,d[i]):
      for j in S:d[j]-=1;A[i][j]=A[j][i]=-2
      yield from rec(i+1)
      for j in S:d[j]+=1;A[i][j]=A[j][i]=-1
  yield from rec(0)
def run():
 H=Counter();ranks=Counter();simplex=None
 for p in families():
  H['patterns']+=1
  for A in mats(p):
   H['row-sum']+=1
   if any(A[i][j]*A[i][k]*A[j][k]<0 and sum(abs(t)==2 for t in (A[i][j],A[i][k],A[j][k]))==1 for i,j,k in combinations(range(8),3)):continue
   H['clean']+=1
   ranks[rank7(A)]+=1
   assert all(A[i][j]==-1 for i,j in combinations(range(8),2))
   simplex=A
 assert dict(H)=={'patterns':93,'row-sum':3509,'clean':1} and ranks=={7:1}
 print(H, 'six-space rank filter',ranks)
 for k in (4,5,6,7):
  pairs=list(combinations(range(k),2));N=len(pairs);hist=Counter()
  # A graph without an induced single edge is complete multipartite.
  # Enumerate all set partitions of labeled roots by restricted growth words.
  def rp(w):
   if len(w)==k:yield w;return
   for x in range(max(w)+2):yield from rp(w+[x])
  for w in rp([0]):
   m=sum(w[i]!=w[j] for i,j in pairs)
   n=14*k-4*N-4*m
   if n<14 or n==14:continue # zero and Fano outputs tested in text
   hist[m,n]+=1
  print('negative clique',k,sorted(hist.items()))
 print('PASS')
if __name__=='__main__':run()
