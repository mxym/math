deep=None # set from the preceding pinned two-sphere package
from itertools import combinations_with_replacement,combinations
from collections import Counter,defaultdict
def sr(x,gg,i,u,mother):
 eq,iq,cap=deep(x,gg,i,u,mother); ids,_,_=mother;n0=len(ids);cols=tuple(c for c,v in enumerate(x)if v);near=tuple(c for c,v in enumerate(u)if v)
 fc=[v-u[c]-(c==i)for c,v in enumerate(x)];far=tuple(c for c in cols if fc[c]>0)
 y=[(a,b,w)for a in near for b in near if u[b]>(a==b) for w in sorted(gg[a])if all(0<=w[c]-(c==i)-(c==b)<=fc[c]for c in cols)]
 z=[(a,b,c,w)for a,b in combinations_with_replacement(near,2)if u[a]>(a==b)for c in far for w in sorted(gg[c])if all(0<=w[k]-(k==a)-(k==b)<=fc[k]-(k==c)for k in cols)]
 assert n0+len(y)+len(z)==len(cap)
 Y=list(enumerate(y,n0));Z=list(enumerate(z,n0+len(y)))
 def add(lst,dd,b=0):
  rr={j:v for j,v in dd.items()if v}
  if rr or b:lst.append((rr,b))
 # Distances from each far vertex Y to each near point k force 1+1+1+1+2*10=24 parent incidences for Y's 12 far neighbors.
 # 2u_p minus actual parents of color p and minus their mates of color p.
 for c in far:
  for p in near:
   d=Counter()
   for j,(a,b,h,w)in Z:
    np=(a==p)+(b==p);d[j]+=np*(w[c]-(a==c)-(b==c)+(h==c))
   for j,(a,b,w)in Y:
    if b==p:d[j]+=w[c]-(i==c)-(b==c)
   add(eq,d,2*u[p]*fc[c])
 ht={};tt={}
 for a in near:
  for c,d in combinations_with_replacement(far,2):
   if fc[c] <=(d==c):continue
   ht[a,c,d]=len(cap);cap.append(6*u[a])
 for T in combinations_with_replacement(far,3):
  if any(T.count(c)>fc[c] for c in set(T)):continue
  tt[T]=len(cap);cap.append(140)
 # recover mother unordered triangle identifiers (from the whole-field matrix)
 tid={v:j for j,v in enumerate(ids)if len(v)==3}
 for T,jj in tid.items():
  rr=Counter({jj:-2})
  if T in tt:rr[tt[T]]+=2
  for j,(a,b,w)in Y:
   if tuple(sorted((i,a,b)))==T:rr[j]+=1
  for (a,c,d),j in ht.items():
   if tuple(sorted((a,c,d)))==T:rr[j]+=2
  add(eq,rr)
 # every near-color site has its twelve far neighbors paired by six triangles.
 for a in near:
  for c in far:
   r=Counter()
   for j,(p,b,w)in Y:
    if p==a:r[j]+=w[c]-(c==i)-(c==b)
   for (p,b,d),j in ht.items():
    if p==a:r[j]-=(b==c)+(d==c)
   add(eq,r)
 # the 12 far neighbors give ordered far-to-far edges of each color; unique cap has near/far layer.
 for c in far:
  for d in far:
   r=Counter()
   for j,(a,b,h,w)in Z:
    if h==c:r[j]+=w[d]-(d==a)-(d==b)
   for (a,k,l),j in ht.items():r[j]-=(k==c and l==d)+(k==d and l==c)
   for T,j in tt.items():r[j]-=T.count(c)*(T.count(d)-(c==d))
   add(eq,r)
 # Crossing match counts of the six near-root far pairs, by actual near vertex signature.
 for a in near:
  for sz in range(1,len(far)):
   for A in combinations(far,sz):
    if far[0]not in A:continue
    rlo,rhi=Counter(),Counter()
    for j,(p,b,w)in Y:
     if p!=a:continue
     m=sum(w[c]-(c==i)-(c==b)for c in A);rlo[j]+=m%2;rhi[j]-=min(m,12-m)
    for (p,c,d),j in ht.items():
     if p==a and ((c in A)!=(d in A)):rlo[j]-=1;rhi[j]+=1
    add(iq,rlo);add(iq,rhi)
 return eq,iq,cap
