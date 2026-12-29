from itertools import product
from collections import Counter
def one(n,det):
 def dot(x,y):return (sum(a*b for a,b in zip(x,y))+(det-1)*x[-1]*y[-1])%7
 V=[x for x in product(range(7),repeat=n)if dot(x,x)==4 and next(u for u in x if u)in(1,2,3)]
 u=V[0];W=[x for x in V if dot(x,u)in(0,1,6)]
 a=[];ort=[]
 for i,v in enumerate(W):
  a.append(sum(1<<j for j in range(i+1,len(W))if dot(v,W[j])in(0,1,6)))
  ort.append(sum(1<<j for j in range(i)if dot(v,W[j])==0))
 cnt=Counter()
 def go(S,cl,m,oc):
  cnt[m,oc]+=1
  while S:
   b=S&-S; S-=b; i=b.bit_length()-1
   go(S&a[i],cl|b,m+1,oc+(cl&ort[i]).bit_count()+(dot(u,W[i])==0))
 go(2**len(W)-1,0,1,0)
 print(n,det,len(V),len(W),[(m,min(c for (s,c)in cnt if s==m),max(c for (s,c)in cnt if s==m))for m in range(1,max(k[0]for k in cnt)+1)],flush=True)
 return len(V),len(W),[(min(c for (s,c)in cnt if s==m),max(c for (s,c)in cnt if s==m))for m in range(1,max(k[0]for k in cnt)+1)]
if __name__=='__main__':assert one(4,3)==(175,84,[(0,0),(0,1),(0,3),(0,4),(0,6),(3,7),(6,6),(8,8)])
