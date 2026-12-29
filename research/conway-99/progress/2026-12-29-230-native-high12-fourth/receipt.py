from itertools import repeat
from heapq import heapify,heappush,heappop
def getcheck(B,n,word,data):
 d,z,K,NN,C,types,D,L,den,iq,axes,sh,orth,p3=B['make'](n,word)
 qs=[4,0,0,0,0,0]
 Q=[[9*(76 if i==j==0 else 44 if i==j else 0)-21*sum(K[u]*D[u][i]*D[u][j]for u in C)+3*(49*L[i]*L[j]-42*qs[i]*qs[j])//7 for j in range(6)]for i in range(6)]
 seen=set()
 def check(v,block,g):
  key=str(v)+'/'+','.join(map(str,block));assert key not in seen;seen.add(key)
  w,sg,q,mu,k=data[key];assert len(w)==6 and all(type(t)==int for t in w) and sum(w)%2==0 and sg in (1,-1) and (q,k) in {(1,27),(0,24),(2,26)}
  X={u:sum(t*s for t,s in zip(w,D[u]))//2 for u in C}
  assert all(sum(t*s for t,s in zip(w,D[u]))==2*X[u]for u in C)
  charge=2*w[0];s=sum(K[u]*X[u]for u in C);assert (3*charge-s)%7==0
  muF=(3*charge-s)//7+1
  residues=[]
  for u in C:
   nb=block.count(u)
   assert 0<=nb<=K[u]
   residues += [sg*(X[u]+muF-1)-mu]*nb+[sg*(X[u]+muF)-mu]*(K[u]-nb)
  x=[(v+1)%3-1 for v in residues];s=3*q-7*mu;dif=s-sum(x);assert dif%3==0;step=1 if dif>=0 else -1
  heap=[(9+6*step*t,i)for i,t in enumerate(x)];heapify(heap)
  for _ in range(abs(dif)//3):
   pr,i=heappop(heap);x[i]+=3*step;heappush(heap,(pr+18,i))
  assert sum(x)==s and all((r-t)%3==0 for r,t in zip(residues,x))
  target=sum(w[i]*Q[i][j]*w[j]for i in range(6)for j in range(6));assert target%4==0
  norm=target//4+126+21*sum(t*s for t,s in zip(w,g))
  assert norm+21*(sum(r*r for r in x)-mu*mu)+18*q*q==9*k
  return True
 return check,seen
