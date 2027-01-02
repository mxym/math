"""Rebuild exceptional frames directly from the two public, pinned upstream sources."""
from pathlib import Path
import sys,collections,hashlib
base=Path(__file__).resolve().parent.parent
up=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else base/'2027-01-02-native339-five-matched-fork'
prior=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/'2027-01-02-native339-pure-quartet'
assert hashlib.sha256((prior/'verify.py').read_bytes()).hexdigest()=='e9c34339cd043410ba9e7d9d0e8a7c10b844e8e926f03911bac478cec5a4c122'
sys.argv=[str(prior/'verify.py'),str(up)]
import importlib.util
sp=importlib.util.spec_from_file_location('pure',prior/'verify.py');P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
def build():
 out=[]
 for idx,g,M,b,A,ne,F,sg in P.corebanks():
  sel=[M.index(34),M.index(20)];gs=list(g)+[34,20]
  for i in range(2):
   for j in range(18):gs[j]|=(1<<(18+i)) if gs[18+i]>>j&1 else 0
  ee=[];ks=[]
  for t,m in enumerate(M):
   if any(F[c][1][t]==-2 for c in (P.X,P.Y)):continue
   for bits in range(4):
    if any((F[c][1][t]==1 and not(bits>>i&1))or(F[c][1][t]==-1 and(bits>>i&1)) for i,c in enumerate([P.X,P.Y])):continue
    a=m|bits<<18
    if any((a&v).bit_count()>2-(a>>i&1) for i,v in enumerate(gs)):continue
    ee.append(a);ks.append(t)
  for z in (1,5,2,4):
   cs=list(zip(*(F[c][0]+tuple(F[c][1][t]for t in sel+ks)for c in ([P.X,P.Y,P.Z[z-1]] if z%2 else [P.Y,P.X,P.Z[z-1]]))))
   masks=gs+ee;labels=list(map(tuple,sg))+[P.E.C(k&63)for k in (gs[18:]+ee)]
   colors=[(c,int(i==18+int(not(z%2))),int(i==19-int(not(z%2))),(v>>(18+int(not(z%2))))&1,(v>>(19-int(not(z%2))))&1) for i,(c,v)in enumerate(zip(cs,masks))]
   assert len(labels)==len(masks)==len(colors)
   out.append((idx,z,masks,colors,labels))
 return out
def color(ds,tag=False):
 D=[]
 for _,z,a,c,l in ds:
  D.append([(t,int(tag and i==0),int(tag and(v&1))) for i,(v,t)in enumerate(zip(a,c))])
 hist=[]
 while True:
  palette={t for c in D for t in c[:20]}-{t for c in D for t in c[20:]};nd=[]
  for (_,z,m,_,_),c in zip(ds,D):
   sets=collections.defaultdict(int)
   for j,v in enumerate(c[:20]):
    if v in palette:sets[v]|=1<<j
   nd.append([(t,tuple(sorted((s,k)for s,h in sets.items()if(k:=(v&h).bit_count()))))for t,v in zip(c,m)])
  keys={t for c in nd for t in c};old=len({t for c in D for t in c});k={t:i for i,t in enumerate(sorted(keys))}
  D=[[k[t]for t in c]for c in nd];hist.append((old,len(keys)))
  if old==len(keys):break
 return D,hist
def rc(a,j,u):return 2 if j==u else int(a>>u&1)
def join(A,B,ca,cb,ident):
 ms=(A[2],B[2]);cs=(ca,cb);dm=[]
 for k in range(2):
  l=[]
  for i in range(20):
   d=[j for j,t in enumerate(cs[1-k]) if cs[k][i]==t and (ident or i!=0 or j!=0)]
   if not d:return False
   l.append(d)
  dm.append(l)
 while True:
  ch=0
  for k in range(2):
   for i in range(20):
    av=[{rc(ms[k][j],j,i)for j in dm[1-k][u]}for u in range(20)]
    prev=dm[k][i];new=[j for j in prev if all(rc(ms[1-k][j],j,u)in av[u]for u in range(20))]
    if not new:return False
    ch+=len(prev)-len(new);dm[k][i]=new
  if not ch:return True
def main():
 ds=build();print('boards',[(i,z,len(a))for i,z,a,_,_ in ds],flush=True)
 d,h=color(ds,True);fn=collections.defaultdict(set)
 for c,(_,_,_,_,v)in zip(d,ds):
  for s,t in zip(c,v):fn[s].add(t)
 assert len(ds)==20 and len(fn)==10213 and all(len(x)==1 for x in fn.values())
 print('with root0',h,'ambiguous',sum(len(v)>1 for v in fn.values()),flush=True)
 d,h=color(ds,False);print('without',h,flush=True)
 ok=sum(join(a,a,c,c,True)for a,c in zip(ds,d));live=[(i,j)for i,a in enumerate(ds)for j,b in enumerate(ds)if join(a,b,d[i],d[j],False)]
 assert ok==20 and not live and len(h)==3 and h[-1]==(66,66)
 print('self',ok,'different root0',len(live),'of',len(ds)**2,live[:6],flush=True)
if __name__=='__main__':main()

