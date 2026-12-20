from itertools import combinations
from math import comb
import sys
from collections import Counter
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x-=b
fin=open('fourfree.dat');i=-1
while (l:=fin.readline()):
 i+=1
 a,b,c,orb,n=map(int,l.split());A=list(map(int,next(fin).split()));needs=tuple(map(int,next(fin).split()));D=[list(map(int,next(fin).split()))for k in range(n)];cols=[row[1:]for row in D];words=[row[0]for row in D];slots=[sum(1<<j for j,w in enumerate(cols)if s in w)for s in range(96)];conf=[sum(1<<j for j,y in enumerate(words)if(x&y).bit_count()>2)for x in words]
 if i==0: out=open('fourfree_20.txt','w')
 total=0
 cnt=0;ans=None
 def dfs(unused,need,sel):
  global cnt,ans,total
  cnt+=1

  if len(sel)==20:
   assert max(need)==0 and (a,b,c)==(7,7,16);print(*(words[j]for j in sorted(sel)),file=out);total+=1;return 0
  best=999999;ties=[]
  for k,r in enumerate(need):
   if not r:continue
   ss=unused&slots[k];q=ss.bit_count()
   if q<r:return 0
   h=comb(q,r)
   if h<best:best=h;score=(k,ss,r)
  k,ss,r=score;res=0
  for w in combinations(bits(ss),r):
   un=unused&~ss;nn=list(need);bad=False
   for j in w:
    if any(conf[j]>>l&1 for l in w if j!=l): bad=True;break
    un&=~conf[j]
    for x in cols[j]:
     nn[x]-=1
     if nn[x]==0:un&=~slots[x]
     if nn[x]<0:bad=True;break
    if bad:break
   if bad:continue
   res=dfs(un,nn,sel+w)
   if res:return res
  return 0
 v=dfs((1<<n)-1,needs,())
 print(i,a,b,c,orb,n,v,cnt,total,flush=True)

assert i==27;out.close();assert len(open('fourfree_20.txt').read().splitlines())==8
