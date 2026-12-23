from itertools import product,combinations

P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)]
T={(a,b):list(v)for a,b,v in [[0,1,[[4,0,2],[11,1,0],[18,0,0]]],[0,6,[[4,0,2],[11,1,0],[18,0,0]]],[1,0,[[35,0,0]]],[2,2,[[3,24,0],[10,14,0],[17,6,0],[24,0,0]]],[2,5,[[3,24,0],[10,14,0],[17,6,0],[24,0,0]]],[5,2,[[5,0,0],[12,8,0],[19,18,0]]],[5,5,[[5,0,0],[12,8,0],[19,18,0]]],[6,0,[[1,0,2],[8,11,0],[15,20,0],[22,27,0]]]]};out=[];sr=list(range(8))
def range0(w):return sorted(range(8),key=lambda i: (w[i],i))
for i in sr:
 def norm(p):x,y=P[i];a,b=p;return (a*x+b*y)%7,(-a*y+b*x)%7
 orders=[T[norm(p)]for p in P]
 rows=[]
 for zz in product(*orders):
  ds,fee,ic=zip(*zz)
  if sum(d*(1 if not(j%2)else -1)for j,d in enumerate(ds)):continue
  rows.append((ds,sum(fee),ic))
 out.append(rows)
assert {len(z)for z in out}=={510}
def joint(N,threshold):
 opts={i:[ds for ds,fee,c in out[i] if fee+sum(x*y for x,y in zip(c,N))<=442-24*N[i]]for i in sr}
 if not all(opts.values()):return
 def sel(opts,R):
  if not opts:
   M=tuple(R[i] for i in sr)
   if any(M[i][j]+M[j][k]-M[i][k]>35 for i in sr for j in sr for k in sr if len({i,j,k})==3):return
   return M
  i=min(opts,key=lambda i:len(opts[i]))
  for ds in opts[i]:
   new={j:[z for z in L if z[i]==ds[j]]for j,L in opts.items()if j!=i}
   if any(not v for v in new.values()):continue
   rr=sel(new,{**R,i:ds})
   if rr:return rr
  return
 return sel(opts,{})
def comps(m,k):
 if k<=1:yield (m,);return
 for j in range(m+1):
  for v in comps(m-j,k-1):yield (j,*v)
checked=[]
for deficit in range(5):
 ne=0
 for z in comps(deficit,8):
  if z!=min(tuple(z[(i+s*j)%8]for j in sr)for i in sr for s in(-1,1)):continue
  N=tuple(17-i for i in z);ne+=1;m=joint(N,deficit)
  if m:
   assert deficit==4 and checked==[1,1,5,10];print('VERIFIED',sum(N)-8,'genuine high incidences; relaxation still permits',sum(N),'with stations');quit()
 print('CLOSED',136-deficit,ne,flush=True);checked.append(ne)
