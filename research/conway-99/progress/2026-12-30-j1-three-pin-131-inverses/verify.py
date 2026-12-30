from itertools import combinations,product,permutations
from functools import lru_cache
sp=(-7,-4,-3,-2,-1,0,1,2,3,4,7)
def sigs():
 R=set(range(t));Y=set(range(t,2*t-3));vv=[]
 for ii in combinations(R,2):
  for ee in combinations(Y,1):
   I,E=set(ii),set(ee);L=sorted(R-I);Y0=Y-E;S=tuple(int(i in I)-int(i in E)for i in range(2*t-3))
   cc=set()
   for size in (2,3):
    if t-size not in(2,3):continue
    for X in combinations(Y0,size-2):
     for Z in combinations(L,size-1):
      f=tuple(int(i in I|set(X))-int(i in E|set(Z)) for i in range(2*t-3))
      g=tuple(int(i in I|(Y0-set(X)))-int(i in E|(set(L)-set(Z)))for i in range(2*t-3))
      cc.add(tuple(sorted([f,g])))
   vv += [(S,f,g)for f,g in sorted(cc)]
 return vv
def dot(a,b):return sum(v*w for v,w in zip(a,b))
@lru_cache(None)
def globalA(T,U,a0,b0,c0,d0):
 pairs={(1,1):a0,(1,-1):b0,(-1,1):c0,(-1,-1):d0}; good=[]

 for j0 in sp:
  sg=1 if j0>=0 else -1; j=abs(j0);a,b,c,d=(pairs[1,sg],pairs[1,-sg],pairs[-1,sg],pairs[-1,-sg]);w=a+d-b-c
  if (3*j-7*w)**2>(54-14*T)*(54-14*U):continue
  if max(a,b,c,d)>2:continue # C native t3 triples unique
  if j==7 and b+c:continue
  if j==3 and b and c:continue # opposed double sites in C cannot neighbor, correct to neutral16
  if j<=1 and max(a,b,c,d)>1:continue # two C pins force oriented >=2
  if j>=2 and max(b,c)>1:continue
  # any matching pair of pins I with an opposed-sign aligned third C-site gives tau>=3
  if j==2 and (a==2 and d or d==2 and a):continue
  if (a==d==2) and j!=7:continue
  good.append(j0)
 return tuple(good)
@lru_cache(None)
def allowed(f,g):
 cnt=lambda v,w:sum(a==v and b==w for a,b in zip(f,g));return globalA(f.count(1),g.count(1),*[cnt(v,w)for v in (1,-1)for w in (1,-1)])
def relation(x,y):
 c,f,g=x;d,h,k=y
 r=dot(c,d);rs=21*r-13
 if abs(rs)>28 or c==d:return ()
 v=7*dot(f,d)+4;w=7*dot(h,c)+4
 opt=[list(allowed(p,q))for p,q in ((f,h),(f,k),(g,h),(g,k))]
 arr=[]
 for j in opt[0]:
  e=v-j;n=w-j;p=rs-v-w+j
  if e in opt[1]and n in opt[2]and p in opt[3]:arr.append((j,e,n,p))
 return tuple(arr)
def fan(p,q,v):
 if abs(v)!=4:return None
 e=1 if v>0 else -1;X=[i for i,(a,b)in enumerate(zip(p,q))if a==1 and e*b==-1];Y=[i for i,(a,b)in enumerate(zip(p,q))if a==-1 and e*b==1]
 if X and Y:return tuple(sorted((X[0],Y[0])))
 return None
def make(t0):
 global t,V
 t=t0;V=sigs();globalA.cache_clear();allowed.cache_clear()
 Edges=[]
 for i,j in combinations(range(len(V)),2):
  opt=relation(V[i],V[j]);p,q=V[i][1:];u,v=V[j][1:]
  opts=[]
  for ds in opt:
   F={fan(a,b,x)for (a,b),x in zip(((p,u),(p,v),(q,u),(q,v)),ds)}-{None}
   if len(F)<=1:opts.append((next(iter(F),None),ds))
  if opts:Edges.append((i,j,opts))
 return {(i,j):{d for f,d in r}for i,j,r in Edges}

def orbit(i,j):
 u=2*t-3; index={v:k for k,v in enumerate(V)};out=set()
 for a in permutations(range(t)):
  for b in permutations(range(t,u)):
   p=a+b
   def perm(v):
    s,f,g=(tuple(x[h]for h in p)for x in V[v])
    return index[s,*sorted((f,g))]
   out.add(tuple(sorted((perm(i),perm(j)))))
 return out
def outside(i,j,ds):
 s,F,G=V[i];r,H,K=V[j];fs=(F,G,H,K)
 angles=(7,ds[0],ds[1],ds[2],ds[3],7);pairs=tuple(combinations(range(4),2))
 cnt=0
 for n in range(5):
  for block in combinations(range(9),n):
   zz=[]
   for f in fs:
    p=sum(f[k]>0 for k in block);m=sum(f[k]<0 for k in block)
    if p+m>2:break
    zz.append(int(m==2)-int(p==2))
   if len(zz)<4:continue
   bad=False
   for (x,y),j0 in zip(pairs,angles):
    d=1 if j0>=0 else -1
    if zz[x]*zz[y]*d>=0:continue
    if abs(j0)==7 or (abs(j0)>=2 and any(fs[x][k]==zz[x] and fs[y][k]==zz[y]for k in range(9))):bad=True
   if bad:continue
   if sum(s[k]-r[k]for k in block)+zz[0]+zz[1]-zz[2]-zz[3]:continue
   cnt+=1
   if j==183:
    assert zz[2]*zz[3]<=int({2,4}<=set(block))+int({3,5,8}<=set(block))
   else:
    assert zz[0]*zz[1]<=int({0,1}<=set(block))
 q=2 if j==183 else 0
 assert 7-dot(fs[q],fs[q+1])==4
 assert cnt=={183:57,188:47}[j]
 return cnt
def main():
 for t0,num,ne in [(4,6,3),(5,60,0),(6,270,3240)]:
  E=make(t0);assert len(V)==num and len(E)==ne
  if t0==4:assert len({x for a in E for x in a})==2*len(E)
  if t0==6:
   covered=set()
   for j,d,r in ((183,(2,2,2,2),1080),(188,(-3,0,-7,-3),2160)):
    o=orbit(0,j);assert len(o)==r and not o&covered and o<=set(E) and E[0,j]=={d}
    covered.update(o);print('orbit',j,r,'feasible exterior columns',outside(0,j,d),'cover ceiling',3 if j==183 else 2,'vs 4 necessary')
   assert covered==set(E)
  print('trace mode',t0,'colored keys',num,'possible key pairs before block test',ne)
 print('PASS: per-131 key capacities 2,1,1')
if __name__=='__main__':main()
