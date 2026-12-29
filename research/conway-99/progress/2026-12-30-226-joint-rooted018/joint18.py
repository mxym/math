from fold16 import *
from functools import lru_cache
def transpose(P,N):
 a,perms=canon(P,N);out=[]
 for pi in perms:
  gp=[pi.index(j)for j in range(14)];F=sorted(tuple(sorted((gp[v],gp[v+1])))for v in range(0,14,2));flat=sum(map(list,F),[]);gp=[flat.index(j)for j in gp];out.append((gp,[0]+[j+1 for j in gp]+[ix[tuple(sorted((gp[u],gp[v])))]for u,v in pairs]))
 return a,out
def both():
 srcs=defaultdict(set);keys=defaultdict(set);nr=Counter();ng=Counter();ws=Counter();k2=json.loads(Path('k2-16.json').read_text());ss2=json.loads(Path('can16-ids.json').read_text());ss0=json.loads(Path('k0-20.json').read_text())
 for tag,src in [(0,ss0),(2,[k2[i]for i,*_ in ss2])]:
  for b,c,t,P,N,m in src:
   b,c,P,N=map(int,(b,c,P,N))
   for Pos,Neg in ([(P,N),(N,P)]if tag==0 else [(P,N)]):
    a,gps=transpose(Pos,Neg)
    for gp,g in gps:
     p,q,l=gp[0],gp[2],gp[t];bb,cc=tr(b,g),tr(c,g)
     if tag==0 and q>l:q,l,bb,cc=l,q,cc,bb
     key=(tag,p,q,l);keys[a].add(key);srcs[a].add((*key,bb,cc))
    nr[tag]+=m
   ng[tag]+=1
 return srcs,keys
def signfs(ss):return [((1<<(ss[1]+1))|(1<<(ss[j]+1)),ss[j+2])for j in (2,3)]
def cross(u,v,retain=True):
 for (p,b)in signfs(u):
  for (q,c)in signfs(v):
   if retain and p==q and b!=c:return 'repeated'
   bad=cmp((p,b),(q,c))
   if bad:return bad
 return None
def maxcl(g,n):
 best=0
 def rec(s,k):
  nonlocal best
  if k+s.bit_count()<=best:return
  if not s:best=max(k,best);return
  while s:
   h=s&-s;i=h.bit_length()-1;s^=h;rec(s&g[i],k+1)
   if k+s.bit_count()<=best:return
  best=max(best,k)
 rec((1<<n)-1,0);return best
def main():
 srcs,keys=both();H=Counter();HH=Counter();HG=Counter();mix=0;pairs=Counter();ret=[]
 for i,(a,ss)in enumerate(srcs.items()):
  ks=keys[a];k0=sum(k[0]==0 for k in ks);k2=len(ks)-k0;H[k0,k2]+=1
  if not k0:continue
  if k2:mix+=1
  ar=sorted(ss);n=len(ar);gg=[0]*n; 
  for j,u in enumerate(ar):
   for l,v in enumerate(ar[:j]):
    if u[:4]==v[:4]:continue
    bad=cross(u,v)
    if bad:pairs[bad]+=1;continue
    gg[j]|=1<<l;gg[l]|=1<<j
  m=maxcl(gg,n);m0=maxcl([h&sum(1<<i for i,x in enumerate(ar)if x[0]==0) if ar[j][0]==0 else 0 for j,h in enumerate(gg)],n)
  HH[m0,m]+=1; HG[(a[0],m0,m)]+=1
  if m>1:ret.append((i,ar,gg))
 print('SHAPES',H,'with both',mix,'exact comb caps',HH,'clashes',pairs,'ret',len(ret),flush=True);Path('joint18-surv.json').write_text(json.dumps(ret,separators=(',',':')))
if __name__=='__main__':main()
