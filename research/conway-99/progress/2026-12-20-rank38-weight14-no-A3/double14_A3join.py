from collections import defaultdict,Counter
from itertools import permutations,product
from pathlib import Path
from functools import lru_cache
lines=[list(map(int,l.split()))for l in Path("double14-A2forms.tsv").read_text().splitlines()]
R={l[0]:(l[1:22],l[22:])for l in lines if l[0]not in [7,28,29,30,31,43]}
P=list(permutations(range(3)));PER=list(permutations(range(7)))
def inner(g,i,p):return tuple(sum(1<<k for k,v in enumerate(p)if g[x]>>v&1)for x in p)
EG=[(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,6),(1,5),(3,5),(2,6),(4,6)]
R0=tuple(sum(1<<k for k in range(7)if (j,k)in EG or (k,j)in EG)for j in range(7))
@lru_cache(None)
def order(no,i,j,sg):
 c,g=R[no];pp=[q for q in range(21)if c[q]//2 in[i,j]]
 ss=lambda q:(1 if c[q]%2 else -1)*(1 if c[q]//2==i else -1)*sg
 pos=[x for x in pp if ss(x)==1]; neg=[x for x in pp if ss(x)==-1]
 def sort7(points):
  deg=[sum(g[j]>>k&1 for k in points)for j in points];target=[z.bit_count()for z in R0];cand=[[a for a,n in zip(points,deg)if n==t]for t in target]
  def dfs(P,U):
   j=len(P)
   if j==7:yield tuple(P);return
   for a in cand[j]:
    if not(U>>a&1)and all((R0[j]>>i&1)==(g[a]>>b&1)for i,b in enumerate(P)):
     yield from dfs(P+[a],U|1<<a)
  return list(dfs([],0))
 p0=sort7(pos);n0=sort7(neg)
 return [a+b for a in p0 for b in n0 if g[a[0]]>>b[0]&1]
def make(x,i,j):
 k=3-i-j;c,g=R[x];x0=order(x,i,j,1)[0];M=defaultdict(set)
 for y,(d,f)in R.items():
  for ii,jj,kk in P:
   third=list(range(7*kk,7*kk+7))
   for sg in(-1,1):
    for y0 in order(y,ii,jj,sg):
     # x0[l] -> y0[l]. selected iff root minority moved to other label
     sx=sum(1<<(q%7) for q,b in zip(x0,y0)if q//7==i and b//7==jj)
     sy=sum(1<<(q%7) for q,b in zip(x0,y0)if q//7==j and b//7==ii)
     if sx.bit_count()!=sy.bit_count():continue
     rr=[]
     for z in third:
      adj=sum(1<<q for q,b in zip(x0,y0)if (f[z]>>b)&1)
      sig=sg*(1 if d[z]%2 else -1)
      inner0=f[z]>>(7*kk)&127
      rr.append((sig,adj,inner0))
     M[sx,sy].add(tuple(rr))
 return M
def embed(x,ij,t,rows):
 i,j=ij;k=3-i-j;c,g=R[x];mask=(127<<(7*i))|(127<<(7*j));old=[7*k+a for a in range(7)if t>>a&1]
 opts=[[u for u,(sg,adj,inn)in enumerate(rows)if sg==(1 if c[q]%2 else -1)and adj==(g[q]&mask)]for q in old]
 if any(not a for a in opts):return
 def choose(k0,used,pi):
  if k0==len(old):
   missing=[a for a in range(7)if not used>>a&1];b=[]
   for u in missing:
    sg,adj,f=rows[u];adj|=sum((1<<old[j])for j,a in enumerate(pi)if f>>a&1)
    nb=sum(1<<t for t,v in enumerate(missing)if f>>v&1)
    b.append((sg,adj,nb))
   yield tuple(b);return
  q=old[k0]
  for a in opts[k0]:
   if used>>a&1 or any((g[q]>>old[j]&1)!=(rows[a][2]>>v&1)for j,v in enumerate(pi)):continue
   yield from choose(k0+1,used|1<<a,pi+[a])
 yield from choose(0,0,[])
def signature(r,mask):
 return tuple(sorted((s,a&mask,h.bit_count())for s,a,h in r))
def combine(A,B,ma,mb):
 mm=ma&mb
 if signature(A,mm)!=signature(B,mm):return
 op=[[j for j,(u,b,k)in enumerate(B)if u==s and a&mm==b&mm and h.bit_count()==k.bit_count()]for s,a,h in A]
 def dfs(p,used):
  i=len(p)
  if i==len(A):
   yield tuple((s,a|B[p[j]][1],h)for j,(s,a,h) in enumerate(A));return
  for j in op[i]:
   if not used>>j&1 and all((A[i][2]>>t&1)==(B[j][2]>>k&1)for t,k in enumerate(p)):yield from dfs(p+[j],used|1<<j)
 yield from dfs([],0)
def strong(x,masks,r):
 c,g0=R[x];g=g0.copy();n=21+len(r);heights=[]
 for i,co in enumerate(c):
  h=1 if co%2 else -1
  heights.append(tuple(h*int(a==co//2 or a==3 and masks[co//2]>>(i%7)&1)for a in range(4)))
 for j,(s,adj,e)in enumerate(r):
  for i in range(21):
   if adj>>i&1:g[i]|=1<<(21+j)
  g.append(adj|(e<<21));heights.append((0,0,0,s))
 for i in range(n):
  if g[i].bit_count()>14:return False
  if any((g[i]&g[j]).bit_count()+(g[i]>>j&1)>2 for j in range(i)):return False
  z=[sum(heights[j][a]for j in range(n)if g[i]>>j&1)-3*heights[i][a]for a in range(4)]
  if len(set(z))!=1:return False
 return True
def run():
 pairs=[(0,1),(0,2),(1,2)];import sys
 for x in R:
  if sys.argv[1:] and x not in list(map(int,sys.argv[1:])):continue
  Path("double14-A3true-"+str(x)+".txt").write_text("");c,g=R[x];M=[make(x,*ij)for ij in pairs]
  left=defaultdict(set)
  for u,w in M[1]:left[u].add(w)
  I=Counter();J=Counter();K=Counter();L=Counter();NN=Counter()
  cs=[]
  for (u,v),tt in M[0].items():
   for w in left[u]:
    if (v,w)not in M[2]:continue
    a=7-u.bit_count();I[a]+=1
    conf=[];masks=(u,v,w)
    for h,(i,j)in enumerate(pairs):
     rows=set()
     for r0 in M[h][masks[i],masks[j]]:rows.update(embed(x,(i,j),masks[3-i-j],r0))
     if not rows:break
     conf.append(rows)
    if len(conf)<3:continue
    J[a]+=1;cs.append((masks,conf))
    full=(1<<21)-1
    mm=[full^((127^masks[3-i-j])<<(7*(3-i-j)))for i,j in pairs]
    d0,d1,d2=sorted(range(3),key=lambda t:len(conf[t]));parts=set()
    gb=defaultdict(list)
    for r2 in conf[d1]:gb[signature(r2,mm[d0]&mm[d1])].append(r2)
    for r1 in conf[d0]:
     z=signature(r1,mm[d0]&mm[d1])
     for r2 in gb[z]:parts.update(combine(r1,r2,mm[d0],mm[d1]))
    gb=defaultdict(list)
    for r2 in conf[d2]:gb[signature(r2,mm[d2])].append(r2)
    seen=set();old=0
    for r1 in parts:
     for r2 in gb[signature(r1,mm[d2])]:seen.update(combine(r1,r2,full,mm[d2]))
    if seen:K[a]+=1
    for core in seen:
     if strong(x,masks,core):
      L[a]+=1
      with open("double14-A3true-"+str(x)+".txt","a")as out:out.write(repr((masks,core))+"\n")
  print("A3",x,"marginal",dict(sorted(I.items())),"embed",dict(sorted(J.items())),"join",dict(sorted(K.items())),"pass",dict(sorted(L.items())),"max shapes",max((max(map(len,z))for _,z in cs),default=0),flush=True)
if __name__=="__main__":run()
