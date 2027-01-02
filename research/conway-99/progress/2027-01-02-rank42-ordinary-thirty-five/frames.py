"""Zhang, Yongxian. Exact sign-pattern and positive-definite Gram enumeration."""
from itertools import product,combinations_with_replacement
from math import isqrt
def gramframes(r):
 from itertools import permutations
 perms=[[ ((i&1)*2+(i>>1)if flip else i)^z for i in range(4)]for flip in(0,1)for z in range(4)]
 frames=[]
 for typ in combinations_with_replacement(range(4),r):
  v=tuple(typ.count(i)for i in range(4))
  if max(tuple(v[j]for j in w)for w in perms)!=v:continue
  P=tuple(a for a in sorted(range(4),key=lambda a:(-v[a],a))for j in range(v[a]))
  def loop(B,C,d,masks):
   k=len(B)
   if k==r:
    if r!=8 or isqrt(d)**2==d:frames.append((r,*P,*(B[i][j]for i in range(r)for j in range(i)),d))
    return
   ix=[j for j in range(k)if P[j]!=P[k]]
   for mask in range(masks[-1]if k and P[k]==P[k-1]else 0,1<<len(ix)):
    a=[-13]*k
    for u,j in enumerate(ix):
     o=(P[k]^P[j])==3;a[j]=(-112 if o else 50)+(225 if o else -225)*((mask>>u)&1)
    c=[sum(w*z for w,z in zip(row,a))for row in C];nd=212*d-sum(w*z for w,z in zip(a,c))
    if nd<=0:continue
    F=[[(nd*C[i][j]+c[i]*c[j])//d for j in range(k)]+[-c[i]]for i in range(k)]+[[-z for z in c]+[d]]
    loop([row+[x]for row,x in zip(B,a)]+[a+[212]],F,nd,masks+[mask])
  loop([],[],1,[])
 return sorted(frames)
