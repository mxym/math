# Exact Python standard-library replay of the four-cycle pair decks.
from itertools import *
from collections import Counter
from functools import lru_cache
PAIR=tuple(combinations(range(4),2))
BITS=tuple(product(range(2),repeat=4))
def encpair(i,j,a,b):
 if i>j:i,j,a,b=j,i,b,a
 return 4*PAIR.index((i,j))+2*a+b
def Fdeck(xs,as0,as1):
 # N_i misses P_i,P_(i+1). x_i touches N_i and N_(i-1);
 # xs_i is its seat at N_i; its seat at N_(i-1) is derived separately by
 # taking these endpoint allocations for each N, one per x, from degree.
 r=[[sum(a==i for a in as0),sum(a==i for a in as1)]for i in range(4)]
 if any(sum(a)!=2 for a in r):return
 # choose bits of x_i own N and x_(i+1) at same N with required counts
 for ys in BITS:
  if any(sum(t==0 for t in (xs[i],ys[i]))!=2-r[i][0]for i in range(4)):continue
  L=[2]*24;zt=[0]*6
  for i,j in PAIR:
   if (j-i)%2:
    L[encpair(i,j,0,0)]-=1;L[encpair(i,j,1,1)]-=1
  for i in range(4):L[encpair((i-1)%4,i,ys[(i-1)%4],xs[i])]-=1
  for b,ass in enumerate((as0,as1)):
   for i,j in ((0,2),(1,3)):
    k,l=sorted((ass[i],ass[j]))
    if k==l:raise AssertionError()
    L[encpair(k,l,b,b)]-=1;zt[PAIR.index((k,l))]+=1
  if min(L)>=0:yield tuple(L),tuple(zt)

@lru_cache(None)
def profiles(zt):
 G=[(2 if (j-i)%2==0 else -1)-t for(i,j),t in zip(PAIR,zt)]
 found=[]
 def step(vec,m):
  i=len(vec)
  if i==4:
   d=tuple(tuple(1+int(a==r)-int(b==r)for a,b in vec)for r in range(6))
   if all(sum(u)==4 for u in d):found.append(tuple(sorted(d)))
   return
  for a,b in permutations(range(min(m+2,6)),2):
   k=m
   for r in (a,b):
    if r>k:break
    if r==k:k+=1
   else:
    if any((int(a==x)+int(b==y)-int(a==y)-int(b==x))!=G[PAIR.index((j,i))] for j,(x,y) in enumerate(vec)):continue
    step(vec+[(a,b)],k)
 step([(0,1)],2)
 return tuple(sorted(set(found)))

@lru_cache(None)
def opts(d):
 r=[]
 for col in product(*[tuple(combinations((0,1),t))for t in d]):
  out=tuple(encpair(i,j,a,b)for i,j in PAIR for a in col[i]for b in col[j])
  r.append(out)
 return tuple(r)
def passlp(L,zt):
 for rows in profiles(zt):
  os=sorted(tuple(opts(row)for row in rows),key=len)
  def go(i,r):
   if i==6:return not any(r)
   for col in os[i]:
    if all(r[k]>0 for k in col):
     U=r.copy()
     for k in col:U[k]-=1
     if go(i+1,U):return True
   return False
  if go(0,list(L)):return True
 return False
def main():
 # derive all possible raw decks
 ds=set()
 inst=0
 for aa in product((1,2),repeat=4):
  a=tuple((i+t)%4 for i,t in enumerate(aa))
  for bb in product((1,2),repeat=4):
   b=tuple((i+t)%4 for i,t in enumerate(bb))
   for x in BITS:
    for u in Fdeck(x,a,b):
     inst+=1;ds.add(u)
 hit=[(L,zt)for L,zt in ds if passlp(L,zt)]
 print('instances',inst,'unique decks',len(ds),'viable',len(hit))
 print('Z allocations',Counter(zt for L,zt in ds),'hit allocations',Counter(zt for L,zt in hit))
 print('example',hit[:8])
 assert inst==114 and len(ds)==59 and not hit
if __name__=='__main__':main()

