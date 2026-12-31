import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from fn6positive_clique import *
def templ(G,H):
 p,n,a,b=H;ta=(a&p,a&n);tb=(b&p,b&n);out=set()
 for node in SQ:
  if node==fx:continue
  for perm in it.product(it.permutations(vertices(fx[0])),it.permutations(vertices(fx[1])),it.permutations(vertices(node[0])),it.permutations(vertices(node[1]))):
   mp={};ok=True
   for src,targ in zip(perm,[vertices(ta[0]),vertices(ta[1]),vertices(tb[0]),vertices(tb[1])]):
    for s,d in zip(src,targ):
     if s in mp and mp[s]!=d:ok=False
     mp[s]=d
   if not ok or len(set(mp.values()))!=len(mp):continue
   if any(((G[u]>>v)&1)!=((F[x]>>y)&1) for x,u in mp.items()for y,v in mp.items()):continue
   rem=[x for x in vertices(P) if x not in mp]+[x for x in vertices(N) if x not in mp]
   rows={x:mark(u for y,u in mp.items()if (F[x]>>y)&1) for x in rem}
   rem.sort(key=lambda x:(not(P>>x&1),rows[x],x))
   a0=tuple(rows[x]for x in rem);a1=tuple(mark(j for j,y in enumerate(rem)if F[x]>>y&1)for x in rem);npl=sum(bool(P>>i&1)for i in rem);out.add((npl,len(rem),*a0,*a1))
 return sorted(out)
if __name__=='__main__':
 with open('fn6ptraces.bin.txt','w')as o,open('fn6proles.txt','w')as p:
  idx=0;ct=Counter()
  for t in (0,1):
   for ab in core.canon(t):
    g=core.board(t,ab);h=cand(g)
    for j,H in enumerate(h):
     print(idx,j,*H,file=p);v=templ(g,H)
     for w in v:print(idx,j,H[0],H[1],*w,file=o)
     ct[len(v)]+=1
    idx+=1
 print(ct,flush=True)
