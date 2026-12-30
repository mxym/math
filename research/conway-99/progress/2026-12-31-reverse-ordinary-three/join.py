from itertools import combinations,permutations,product
from functools import lru_cache
@lru_cache(None)
def ids(k):return tuple(j for j in range(k.bit_length())if k>>j&1)
def mask(lst):return sum(1<<x for x in lst)
C8=[v<<8 for v in [53,77,83,106,154,166,169,212]]
C8+=[mask(i for i in range(8)if C8[i]>>(j+8)&1)for j in range(8)]
def emb(g,m):
 # tuples (sorted list of (footprint to m, internal labels of exterior)) canonical up to within-shore permutations
 F=511;A=ids(m&~F);B=ids(m&F); assert len(A)==len(B)==4
 found=set()
 for ra in combinations(range(8),4):
  for rb in combinations(range(8,16),4):
   defp=tuple(i for i in range(8)if i not in ra);defm=tuple(i for i in range(8,16)if i not in rb)
   ex=defp+defm
   if sum((C8[i]&mask(rb)).bit_count()for i in ra)!=sum((g[i]&m).bit_count()for i in A):continue
   for pp in permutations(ra):
    for nn in permutations(rb):
     order=pp+nn
     if any(bool(C8[p]>>q&1)!=bool(g[i]>>j&1)for p,i in zip(pp,A)for q,j in zip(nn,B)):continue
     base=tuple(mask(j for p,j in zip(order,A+B)if C8[x]>>p&1)for x in ex)
     adj=tuple(mask(y for y,z in enumerate(ex)if C8[x]>>z&1)for x in ex)
     # lex footprints used to relabel ex; keep any uncertain twins (later sorting optional)
     sortex=sorted(range(4),key=lambda j:(base[j],j))+sorted(range(4,8),key=lambda j:(base[j],j))
     hit=tuple(base[j]for j in sortex);E=tuple(mask(k for k,ix in enumerate(sortex)if adj[j]>>ix&1)for j in sortex);found.add((hit,E))
 return found
def sols(hit,ind,g,m,which):
 # add omitted w- if ex f+, else omitted w+
 poss=range(9,18)if which==0 else range(9)
 Rem=tuple(i for i in poss if not(m>>i&1))
 goals=tuple((g[i]&m).bit_count()for i in Rem)
 assert sum(goals)==sum(hit[j].bit_count()for j in ind)
 lists=[[list(c)for c in combinations(range(5),hit[j].bit_count())]for j in ind]
 ans=[]
 def search(k,cap,out):
  if k==4:
   if all(c==0 for c in cap):ans.append(tuple(out))
   return
  if max(cap)>4-k:return
  for c in lists[k]:
   if any(cap[i]<=0 for i in c):continue
   f=hit[ind[k]]|mask(Rem[i]for i in c)
   if any((f&g[i]).bit_count()>2-(f>>i&1) for i in range(18)):continue
   left=tuple(h-int(i in c)for i,h in enumerate(cap))
   search(k+1,left,out+[f])
 search(0,goals,[]);return ans
def code(g):
 return all((g[i]&g[j]).bit_count()<=2-(g[i]>>j&1) for i,j in combinations(range(len(g)),2))
def one(g,m):
 found=set(); ps=emb(g,m);raw=0;cut=0
 for hit,e in ps:
  a=sols(hit,range(4),g,m,0);b=sols(hit,range(4,8),g,m,1)
  for x,y in product(a,b):
   ex=x+y;raw+=1
   if any((ex[i]&ex[j]).bit_count()+(e[i]&e[j]).bit_count()>2-(e[i]>>j&1)for i,j in combinations(range(8),2)):continue
   g2=tuple(g[i]|mask(18+j for j,h in enumerate(ex)if h>>i&1)for i in range(18))+tuple(z|(u<<18)for z,u in zip(ex,e))
   if not code(g2):continue
   ws=(1<<18)-1;F=511;pp=(ws&F&~m)|(15<<18);mm=(ws&~F&~m)|(240<<18)
   # h=w+f known all 9+9; remaining named sites have equal height, with height3 at most one
   assert pp.bit_count()==mm.bit_count()==9
   if any((g2[i]&pp).bit_count()!=((g2[i]&mm).bit_count()+4*((mm>>i&1)-(pp>>i&1)))for i in range(26)):continue
   if sum((g2[i]&pp).bit_count()>=3 for i in range(26)if not ((pp|mm)>>i&1))>1:continue
   cut+=1
   xx=sorted(range(4),key=lambda i:(ex[i],i))+sorted(range(4,8),key=lambda i:(ex[i],i))
   found.add((tuple(ex[i]for i in xx),tuple(mask(j for j,k in enumerate(xx)if e[i]>>k&1)for i in xx)))
 return len(ps),raw,cut,sorted(found)

def join(g,m,n,A,B):
 out=set();pair=m&n;assert pair.bit_count()==4
 for (ex,e),(fx,f) in product(A,B):
  neg=[(i,j)for i in range(4)for j in range(4,8)if ex[i]==fx[j]and not ex[i]&pair]
  pos=[(i,j)for i in range(4,8)for j in range(4)if ex[i]==fx[j]and not ex[i]&pair]
  for (i,j),(k,l) in product(neg,pos):
   if (e[i]>>k&1)!=(f[j]>>l&1):continue
   # unknown cross-private nonedges left free; common mapped pair fixes both entries
   mp=[-1]*8;mp[j]=18+i;mp[l]=18+k;N=26
   for h in range(8):
    if mp[h]<0:mp[h]=N;N+=1
   assert N==32
   foot=ex+tuple(fx[h] for h in range(8)if h not in (j,l))
   gg=[v for v in g]+[v for v in foot];cand=[(18+x,18+y)for x in range(8)for y in range(x+1,8)if e[x]>>y&1]+[(mp[x],mp[y])for x in range(8)for y in range(x+1,8)if f[x]>>y&1]
   for x,y in cand:gg[x]|=1<<y;gg[y]|=1<<x
   for x in range(18):gg[x]|=mask(18+s for s,a in enumerate(foot)if a>>x&1)
   if not code(gg):continue
   out.add(tuple(sorted(foot)))
 return sorted(out)

def outer(g,P,Q):
 p=list(combinations(range(18),2));B=[2-(g[i]>>j&1)-(g[i]&g[j]).bit_count()for i,j in p];hits=lambda f:tuple(sum(1 for z in f if z>>i&1 and z>>j&1)for i,j in p)
 X={f:hits(f)for f in P};Y={f:hits(f)for f in Q}
 return sorted(set(tuple(sorted(x+y))for x,s in X.items()for y,t in Y.items()if all(e+h<=b for e,h,b in zip(s,t,B))and all((a&b).bit_count()<=2 for a in x for b in y)))
