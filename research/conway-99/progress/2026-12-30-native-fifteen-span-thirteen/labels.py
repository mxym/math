from pathlib import Path
from collections import Counter
import itertools as it,sys,json
def autom(g,n):
 adj=[sum(1<<j for j in range(n)if j!=i and g>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1)for i in range(n)]
 C=[0]*n
 while True:
  sig=[(C[i],tuple(sorted(C[j]for j in range(n)if adj[i]>>j&1)))for i in range(n)];cc=[sorted(set(sig)).index(s)for s in sig]
  if cc==C:break
  C=cc
 groups=[sum(1<<j for j in range(n)if C[i]==C[j])for i in range(n)];p=[-1]*n
 def dfs(free):
  if not free:yield p[:];return
  choices=[]
  for i in range(n):
   if p[i]<0:
    opts=groups[i]&free
    for j,y in enumerate(p):
     if y>=0:opts&=adj[y]if (adj[i]>>j&1)else ~adj[y]
    if not opts:return
    choices.append((opts.bit_count(),i,opts))
  _,i,opts=min(choices)
  while opts:
   b=opts&-opts;opts-=b;p[i]=b.bit_length()-1;yield from dfs(free^b)
  p[i]=-1
 return list(dfs((1<<n)-1))
def action(b,p):return sum(((b>>i)&1)<<j for i,j in enumerate(p))
