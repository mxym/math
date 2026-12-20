from itertools import permutations,product
from collections import Counter
from pathlib import Path
def iso(g,h,c,e):
 n=len(g); cols=set(c)
 def split(a,d,k):return tuple(sum(1 for j in range(n)if d[j]==z and k>>j&1)for z in range(6))
 si=[(c[i],split(g,c,v))for i,v in enumerate(g)];sj=[(e[i],split(h,e,v))for i,v in enumerate(h)]
 if Counter(si)!=Counter(sj):return None
 opts=[[j for j in range(n)if sj[j]==v]for v in si];src=sorted(range(n),key=lambda i:len(opts[i]));P=[-1]*n
 def dfs(k,used):
  if k==n:return list(P)
  i=src[k]
  for j in opts[i]:
   if used>>j&1:continue
   if any((g[i]>>x&1)!=(h[j]>>P[x]&1)for x in src[:k]):continue
   P[i]=j;r=dfs(k+1,used|1<<j)
   if r:return r
  return None
 return dfs(0,0)
bs=[]
for l in open('double14-A2reduce.log'):
 if not l.startswith('canonical '):continue
 a=list(map(int,l.split()[1:]));sz=a[1:4];g=a[4:];c=[2*(i//7)+int((i%7<sz[i//7])^(i//7!=0))for i in range(21)];bs.append((g,c))
orbs=[];fd=[]
for i,(g,c)in enumerate(bs):
 found=False
 for k in orbs:
  q,e=bs[k]
  for sg in range(2):
   for p in permutations(range(3)):
    u=[2*p[x//2]+((x%2)^sg)for x in c];s=iso(g,q,u,e)
    if s:fd.append((i,k,sg,*p,*s));found=True;break
   if found:break
  if found:break
 if not found:orbs.append(i);fd.append((i,i,0,0,1,2,*range(21)))
print('orbits',len(orbs),orbs, 'sizes',Counter(q[1]for q in fd),flush=True)
Path('double14-A2isocert.tsv').write_text(''.join(' '.join(map(str,q))+'\n'for q in fd))
Path('double14-A2forms.tsv').write_text(''.join(' '.join(map(str,[i]+bs[i][1]+bs[i][0]))+'\n'for i in orbs))
