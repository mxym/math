from itertools import product,combinations,permutations
from collections import Counter
def named(mask,ports):
 n=len(ports);P=list(combinations(range(n),2));np=3*n
 adj=[set() for _ in range(np)];rep=list(range(np))
 def ix(i,j):return 3*i+ports[i][j-(j>i)]
 def v(i):
  while rep[i]!=i:i=rep[i]
  return i
 for k,(i,j) in enumerate(P):
  if mask>>k&1:rep[v(ix(i,j))]=v(ix(j,i))
 L=[{v(3*i+j) for j in range(3)} for i in range(n)]
 if any(len(B)!=3 for B in L) or any(sum(t in B for B in L)>2 for t in range(np)):return
 U=sorted(set.union(*L))
 def edge(i,j):
  if i!=j:adj[i].add(j);adj[j].add(i)
 for R in L:
  for i,j in combinations(R,2):edge(i,j)
 for k,(i,j) in enumerate(P):
  if not mask>>k&1:edge(v(ix(i,j)),v(ix(j,i)))
 for k,(i,j) in enumerate(P):
  a,b=L[i],L[j];intr=len(a&b);cross=sum(len(adj[x]&b) for x in a)
  if (intr,cross)!=((1,4) if mask>>k&1 else (0,1)):return
 if any(len(adj[i]&adj[j])>2-(j in adj[i]) for i,j in combinations(U,2)):return
 A=[{U.index(v) for v in adj[u]} for u in U];ls=[{U.index(v) for v in r} for r in L]
 return A,ls
def relax(A):
 h=[2]*len(A)
 while True:
  g=[min(h[i],max(0,(sum(h[j] for j in z)-1)//3)) for i,z in enumerate(A)]
  if g==h:return h
  h=g

def isolate(n):
 P=list(combinations(range(n),2)); pp=[]
 def partitions(a):
  if len(a)==n-1:pp.append(tuple(a));return
  for j in range(max(a,default=-1)+2):partitions(a+[j])
 partitions([]);ct=Counter()
 for k in range(1<<len(P)):
  for ports in product(pp,repeat=n):
   ct['raw']+=1;d=named(k,ports)
   if d is None:continue
   g,lines=d;ct['boards']+=1
   if any(relax(g)):ct['nonzero']+=1
 return ct
def main():
 cases=[]
 for n in range(67):
  for v in range(n//2+1):
   u=n-2*v;D=192+2*n
   if 3*D>=594-6*n and D>=41*u+66*v:cases.append((u,v))
 assert cases==[(2,0),(0,1),(3,0),(1,1),(4,0),(2,1),(0,2),(3,1),(1,2),(0,3)]
 for r in range(1,5):
  assert 9+3*(6+r)+54==81+3*r<=93
 assert 2*(-6)+8+6<9 and 3*(-6)+3*8<9
 assert 2*3<10 and 14>2*3 and 2*2>3
 for n in (2,3,4):
  ct=isolate(n);print(n,dict(ct))
  assert ct['nonzero']==0
  if n==4:assert ct['raw']==40000 and ct['boards']==1492
 print('PASS all 122-grid inventories excluded')
if __name__=='__main__':main()
