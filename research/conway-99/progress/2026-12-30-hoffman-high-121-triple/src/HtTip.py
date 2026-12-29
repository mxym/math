from HtMixMom import *
from collections import Counter
def matchings(data,a,lim=100000):
 ix,n,L,H,fs,it=data;R=list(map(int,np.flatnonzero(L[a])));assert len(R)==14 and np.array_equal(L[a],H[a])
 def twin(i,j):
  if i<n or j<n:return False
  am=np.ones(99,bool);am[[i,j]]=False
  return (L[i,am]==L[j,am]).all()and (H[i,am]==H[j,am]).all()and (fs[:,i]==fs[:,j]).all()
 group=[];cls={}
 for v in R:
  gg=next((i for i,g in enumerate(group)if twin(v,g[0])),len(group))
  if gg==len(group):group.append([])
  group[gg].append(v);cls[v]=gg
 allows={}
 for v in R:
  aa=set(x for x in R if H[v,x] and np.sum(L[v]&L[x])<=1)
  req=[x for x in R if L[v,x]]
  if len(req)>1:return [],()
  if req:aa&=set(req)
  allows[v]=aa
 seen=set();out=[]
 def rec(rr,pairs):
  if len(out)>lim:return
  if not rr:
   h=tuple(sorted(tuple(sorted((cls[u],cls[v])))for u,v in pairs))
   if h not in seen:seen.add(h);out.append(pairs)
   return
  u=min(rr,key=lambda x:(len(allows[x]&rr),-len(group[cls[x]]),x));z=set()
  for v in sorted(allows[u]&rr):
   if u not in allows[v]or cls[v]in z:continue
   z.add(cls[v]);rec(rr-{u,v},pairs+[(u,v)])
 rec(set(R),[])
 return out,tuple(map(len,group))
if __name__=='__main__':
 for q in open('HtMixOut.txt'):
  d=read(q);print(d[0],*[len(matchings(d,a)[0])for a in range(3)],flush=True)
