from HtUnion import *
from collections import defaultdict
def cg(V,pre):
 cs={}
 for i,k in enumerate(pre):cs.setdefault(k,[]).append(i)
 rows=[sum(1<<j for j in np.flatnonzero(v).tolist())for v in V]
 def rec(parts):
  while True:
   masks=[sum(1<<i for i in g)for g in parts];np0=[]
   for g in parts:
    ss={}
    for i in g:ss.setdefault(tuple((rows[i]&m).bit_count()for m in masks),[]).append(i)
    np0.extend(ss[k]for k in sorted(ss))
   if len(np0)==len(parts):break
   parts=np0
  i0=next((i for i,g in enumerate(parts) if len(g)>1),-1)
  if i0<0:
   o=[g[0]for g in parts];return bytes(V[np.ix_(o,o)].flatten())
  g=parts[i0];mins=None;seen=[]
  for i in g:
   if any((rows[i]^rows[j])&~((1<<i)|(1<<j))==0 for j in seen):continue
   seen.append(i);v=rec(parts[:i0]+[[i],[j for j in g if i!=j]]+parts[i0+1:])
   if mins is None or v<mins:mins=v
  return mins
 return tuple((k,len(cs[k]))for k in sorted(cs)),rec([cs[k]for k in sorted(cs)])
# Bijective equivalence on the marked core graph, with an exact list of all outside X-fibres.
def equivalence(d,I,V,fr,can_swap=True):
 ix,n,L,H,fs,it=d
 reps=[]
 for sw in range(1+int(can_swap)):
  perm=([0,1,2,3,4,5,6] if not sw else [1,0,2,5,6,3,4])[:n];a,b=fs[sw],fs[1-sw];pos=fr^sw if fr>=0 else -1
  def key(x):return (int(a[x]),int(b[x]),tuple(int(L[x,y])for y in perm))
  O=np.setdiff1d(np.arange(99),I);colors=tuple(sorted(key(x)for x in O))
  signature=pos,colors,cg(V,[(perm.index(x)if x<n else -1,key(x))for x in I])
  if signature in store:return store[signature],sw
  reps.append(signature)
 for k in reps:store[k]=tag
 return tag,0
store=defaultdict(list);tag=None
if __name__=='__main__':
 if 'root'in sys.argv:
  for line in open('HtRoot.out'):
   s,inf=line.split(' Info ');d=read(s);ix,n,L,H,fs,it=d;fr,mid,idx=map(int,inf.split());I=np.unique(np.r_[np.arange(n),np.flatnonzero(L[fr]),np.flatnonzero(fs[fr]!=0)]);V=L[I[:,None],I];tag=(ix,fr,mid,idx);u,sw=equivalence(d,I,V,fr);print(*tag,*u,sw,flush=True)
 else:
  for s in open('HtMixOut.txt'):
   d=read(s);ix=d[0];p='Ht18board%d.json'%ix
   if os.path.isfile(p):
    for j,t in enumerate(json.load(open(p))):
     I,V=base(d,t);tag=(ix,j);u,sw=equivalence(d,I,V,-1);print(*tag,*u,sw,flush=True)
