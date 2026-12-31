from frames import *
from scipy.sparse import coo_matrix
def model(frame,useB=False,strong=False,strict=False,fix=()):
 K=adj(frame); iw=np.array([2,3,3,3,3,4,4]+[-2,-1,-1,-1,-1,0,0]*2+[1,1,1,1,1,1,2]);
 if strict:assert not ((27*np.eye(28,dtype=int)-9*K[:28,:28]+1)@iw).any() and sum(iw)==18
 for x,y in fix:K[28+x,28+y]=K[28+y,28+x]=1
 bdeg=K[28:,21:28].sum(axis=1);left=bdeg-K[28:,28:].sum(axis=1);assert min(left)>=0
 N=39 if useB else 28
 # First 28 have known full incidence to the known 39-core, even when we select only 28 rows in this model.
 need=(2*np.ones((39,39),dtype=int)-K+12*np.eye(39,dtype=int))-K@K
 assert (need[:28]>=0).all()
 pairs=list(combinations(range(N),2))+[(i,i) for i in range(N)]
 idx={p:i for i,p in enumerate(pairs)}
 rhs=np.array([need[i,j] for i,j in pairs],dtype=int)
 eq=len(rhs);br={};tridx={};extra={}
 def triprow(t):
  if t not in tridx:tridx[t]=len(rhs)+len(tridx)
  return tridx[t]
 if useB:
  for i in range(28,39):br[i]=len(rhs);rhs=np.append(rhs,left[i-28])
 col=[];ubs=[];row=[];val=[]
 def put(vals,ub=1):
  j=len(ubs);ubs.append(ub)
  for i,v in vals:row.append(i);col.append(j);val.append(v)
 def sites(L):
  rst=[(i,i) for i in L]+list(combinations(L,2));return [(idx[x],1) for x in rst]
 for a,b,c in product(range(7),repeat=3):
  q=[a,7+b,14+c];cent=(a==0)+(b==0)+(c==0)
  if cent>1:continue
  for d in [-1]+list(range(7)):
   pts=q+([21+d] if d>=0 else [])
   if any(need[i,j]<1 for i,j in combinations(pts,2)):continue
   if strong and any(sum(K[z,i] for i in pts)>2-(z in pts) for z in range(28)):continue
   if strict and sum(iw[z] for z in pts)!=2:continue
   trw=[(triprow(t),1) for t in combinations(pts,3)] if strong else []
   if useB:
    avail=[i for i in range(28,39) if all(need[i,j]>=1 for j in pts)]
    for L in combinations(avail,1+cent+(d>=0)):
     if any(need[i,j]<1 for i,j in combinations(L,2)):continue
     vec=pts+list(L)
     if strict and any(sum(K[z,i] for i in vec)>2-(z in vec) for z in range(39)):continue
     put(sites(vec),min(need[i,j] for i,j in combinations(vec,2)))
   else:put(sites(pts)+trw,min(need[i,j] for i,j in combinations(pts,2)))
 if useB:
  for x,y in combinations(range(28,39),2):
   # primitive sym adjacency source: B_x/B_y and impacts on their D-pair common count
   if K[x,y] or not(left[x-28] and left[y-28]):continue
   v=[(idx[x,y],1),(br[x],1),(br[y],1)]
   for z in range(28,39):
    if z==x or z==y:continue
    if K[z,y]:v.append((idx[tuple(sorted((z,x)))],1))
    if K[z,x]:v.append((idx[tuple(sorted((z,y)))],1))
   for i in range(28):
    if K[i,y]:v.append((idx[i,x],1))
    if K[i,x]:v.append((idx[i,y],1))
   put(v,int(need[x,y]>0))
  for x in range(28,39):
   # diag residual includes B_graph incident edges, exactly degree d_D(x)
   rhs[idx[x,x]]-=left[x-28]
  for x,y in combinations(range(28,39),2):
   # Unknown common B neighbours are nonnegative.
   if left[x-28] and left[y-28]:put([(idx[x,y],1)],max(0,int(need[x,y])))
 if strong:
  assert not useB
  rhs=np.append(rhs,np.ones(len(tridx),dtype=int))
  for ii in tridx.values():put([(ii,1)],1)
 H=coo_matrix((val,(row,col)),shape=(len(rhs),len(ubs))).tocsr()
 return H,rhs,np.array(ubs,dtype=int)
