from itertools import product
from collections import Counter
from functools import lru_cache
from heavy22 import psd
V=[z for z in product(range(7),repeat=5)if sum(i*i for i in z)%7==1]
def dot(a,b):return sum(i*j for i,j in zip(a,b))%7
D=[bytes((a*f+b*g+c*h+d*i+e*j)%7 for f,g,h,i,j in V)for a,b,c,d,e in V]
A=[sum(1<<i for i,k in enumerate(row)if k in (3,6))for row in D]
sgn={6:3,1:-3,3:5,4:-5}
def reps(ids,cand):
 # For a fixed ordered set, a vector in its span is fixed; outside, the list of all products classifies under the pointwise stabilizer by Witt extension.
 span={(0,)*5}
 for i in ids:
  if V[i]not in span:
   span={tuple((v+k*w)%7 for v,w in zip(y,V[i])) for y in span for k in range(7)}
 keys=set()
 for j in ii(cand):
  k=(j,)if V[j]in span else (None,*[int(D[i][j])for i in ids])
  if k not in keys:keys.add(k);yield j
def ii(n):
 while n:
  x=n&-n; yield x.bit_length()-1; n-=x
def gmat(ids,types):
 return [[(28*m-3*m*m) if i==j else sgn[int(D[u][v])]*m*l for j,(v,l)in enumerate(zip(ids,types))]for i,(u,m)in enumerate(zip(ids,types))]
def color(n,gs):
 colors=[]
 # largest degree first; greedy partition into independent sets
 order=sorted(range(n),key=lambda u:-gs[u].bit_count())
 for u in order:
  for k,cc in enumerate(colors):
   if not (gs[u]&cc):colors[k]|=1<<u;break
  else:colors.append(1<<u)
 return len(colors)
def walk():
 G={};seen=set();hist=Counter();vis=Counter()
 def go(ids,cand):
  t=len(ids);vis[t]+=1
  if t>=2:
   ids2=[j for j in ii(cand)if psd(gmat(ids+[j],[3]*t+[2]))];n=len(ids2);gs=[0]*n
   for u in range(n):
    for v in range(u):
     i,j=ids2[u],ids2[v]
     if int(D[i][j])in sgn and psd(gmat(ids+[i,j],[3]*t+[2,2])):
      gs[u]|=1<<v;gs[v]|=1<<u
   cap=color(n,gs);G[t]=max(cap,G.get(t,-1));hist[t,cap]+=1
  if t==3:return
  for k in reps(ids,cand):
   if psd(gmat(ids+[k],[3]*(t+1))):go(ids+[k],cand&A[k])
 go([0],A[0]);print('orbit visits; largest compatible doubletons per t',vis,G);assert dict(vis)=={1:1,2:3,3:9} and G=={2:28,3:10};return G
if __name__=='__main__':walk()
