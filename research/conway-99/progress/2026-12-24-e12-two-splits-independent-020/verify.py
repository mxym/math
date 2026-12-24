
from itertools import permutations,product,combinations,combinations_with_replacement
from collections import Counter
def midsets(i,j,e):
 # rows Ci, columns Cj; row degrees H+extra_e at i, col at j. 
 r=[1,1,1,1,0];c=r.copy()
 if e:r[i]+=1;c[j]+=1
 def f(k,vec,rem):
  if k==5:
   if not any(rem):yield tuple(vec)
   return
  for ss in combinations([l for l,n in enumerate(rem)if n],r[k]):
   d=rem.copy()
   for l in ss:d[l]-=1
   yield from f(k+1,vec+[sum(1<<l for l in ss)],d)
 return list(f(0,[],c))
def pvt():
 # C(k) sees D[k],D[k-1], blindD(s_idx9); C4=p sees all D0..3.
 B=[(1<<k)|(1<<((k-1)%4))|16 for k in range(4)]+[15]
 return [v<<5 for v in B]+[sum(1<<k for k,v in enumerate(B)if v>>j&1)for j in range(5)]
X=pvt()
def cc_basic(e):
 if e: reps=[(4,4),(4,0),(0,4),(0,0),(0,1)]
 else: reps=[(-1,-1)]
 # canonical special edge (ind C_i,ind D_j) and (ind D_i,ind C_j) each with one per side 
 def partial(i,di,j,dj,C,D):
  x=X.copy()+[v<<10 for v in X]
  def add(u,v):x[u]|=1<<v;x[v]|=1<<u
  for k,m in enumerate(C):
   for l in range(5):
    if m>>l&1:add(k,10+l)
  for k,m in enumerate(D):
   for l in range(5):
    if m>>l&1:add(k+5,15+l)
  if e:add(i,15+dj);add(5+di,10+j)
  return x
 for i,di in reps:
  for j,dj in reps:
   c=Counter();surv=[]
   for C,D in product(midsets(i,j,e),midsets(di,dj,e)):
    c['raw']+=1;x=partial(i,di,j,dj,C,D)
    if any((xu&x[v]).bit_count()+((xu>>v)&1)>2 for u,xu in enumerate(x)for v in range(u)):continue
    c['codeg']+=1;surv.append(x)
   yield ((i,di),(j,dj)),surv,c

if __name__=='__main__':
 res=list(cc_basic(1))
 assert len(res)==25
 assert [ (k,len(s)) for k,s,c in res if s]==[(((4,4),(4,4)),5184)]
 freq=Counter(((x[4]>>14)&1,(x[9]>>19)&1)for x in res[0][1])
 assert freq=={(1,0):2304,(0,1):2304,(1,1):576}
 print('PASS',sum(c['raw']for k,s,c in res),'complete marked matrices, 25 endpoint profiles;',dict(freq))

