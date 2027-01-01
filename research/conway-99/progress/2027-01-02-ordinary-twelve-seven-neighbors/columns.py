"""Zhang, Yongxian. The physical 84-key signed-column equations."""
from itertools import combinations
def mat(s,g):
 n=len(s);G=[[16 if i==j else 0 for j in range(n)]for i in range(n)];q=iter(-1 if c=='6'else int(c) for c in g)
 for i in range(n):
  for j in range(i):G[i][j]=G[j][i]=next(q)
 return G
def price(S,g,pi,y):
 n=len(S);G=mat(S,g);rh={}
 keys=[(i,j)for i in range(14)for j in range(i)if pi[i]!=j]
 for k in keys:rh[k]=1
 for i,f in enumerate(S):
  rh['s',1,i]=7;rh['s',-1,i]=4
  for j in range(i):rh['g',i,j]=G[i][j]-1-(f&S[j]).bit_count()
  for j in range(14):rh['a',i,j]=4*((f>>j)&1)-1+((f>>pi[j])&1)
 assert len(rh)==84+2*n+n*(n-1)//2+14*n and len(keys)==84
 L=[0]*len(rh);assert len(set(k for k,v in y))==len(y)
 for k,v in y:assert 0<=k<len(L)and isinstance(v,int)and v;L[k]=v
 Y=dict(zip(rh,L));cost=sum(rh[k]*v for k,v in Y.items());assert cost<0
 count=0
 for a,b in keys:
  f=(1<<a)|(1<<b);r=[(s&f).bit_count()for s in S];old=[i for i in range(n)if r[i]==2]
  PP=([tuple(old)]if len(old)>1 else [()]+[(i,)for i in range(n)if r[i]])
  ne=[i for i in range(n)if not r[i]]
  NN=[()]+[(i,)for i in ne]+[t for k in (2,3)for t in combinations(ne,k)if all(not(S[i]&S[j])and G[i][j]>=0 for i,j in combinations(t,2))]
  for P in PP:
   for N in NN:
    if any(G[i][j]>=2 for i in P for j in N):continue
    s={i:1 for i in P};s.update({i:-1 for i in N});v=Y[a,b]
    for i,h in s.items():v+=Y['s',h,i]+h*(Y['a',i,a]+Y['a',i,b])
    for i,j in combinations(s,2):v+=s[i]*s[j]*Y['g',max(i,j),min(i,j)]
    assert v>=0;count+=1
 return count,-cost

