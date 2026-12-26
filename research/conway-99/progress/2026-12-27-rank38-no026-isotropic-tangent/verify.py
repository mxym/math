from itertools import product,combinations
from collections import Counter,defaultdict
inv=[0,1,4,5,2,3,6]
def bad(a,b,c):return a*b*c<0 and sum(abs(x)==2 for x in (a,b,c))==1
signed=[0,1,2,0,0,-2,-1]
def search(a,b,c):
 C=[[0,a,b],[a,0,c],[b,c,0]]
 h=2*a*b*c%7
 J=[[(-c*c*inv[h])%7,(b*c*inv[h])%7,(a*c*inv[h])%7],[(b*c*inv[h])%7,(-b*b*inv[h])%7,(a*b*inv[h])%7],[(a*c*inv[h])%7,(a*b*inv[h])%7,(-a*a*inv[h])%7]]
 # inverse off(0,1)=bc/det, off(0,2)=ac/det, off(1,2)=ab/det.
 lam=3 if h in (1,2,4)else 1
 def dp(x,y):return (sum(x[i]*J[i][j]*y[j]for i in range(3)for j in range(3))+lam*x[3]*y[3])%7
 ps=[(*s,z)for s in product((1,2),(1,-1,2,-2),(1,-1,2,-2)) if not any(bad(C[i][j],s[i],s[j])for i,j in combinations(range(3),2)) for z in range(7)if not dp((*s,z),(*s,z))]
 cp=[[signed[dp(x,y)]for y in ps]for x in ps]; hist=Counter(); mats=defaultdict(list)
 def go(cl,pool):
  n=len(cl)+3;G=[row+[ps[x][i]for x in cl]for i,row in enumerate(C)]+[[*ps[x][:3],*[cp[x][y]for y in cl]]for x in cl]
  m=sum(abs(G[i][j])==2 for i,j in combinations(range(n),2))
  hist[n,m]+=1;
  if n>=7:mats[n].append(G)
  for i,x in enumerate(pool):
   go(cl+[x],[y for y in pool[i+1:]if cp[x][y] and all(not bad(u,v,cp[x][y])for u,v in zip(ps[x][:3],ps[y][:3])) and all(not bad(cp[x][z],cp[y][z],cp[x][y])for z in cl)])
 go([],list(range(len(ps))));return hist,mats
H=Counter(); M=defaultdict(list)
for e in range(4):
 a,b,c=[2]*e+[1]*(3-e)
 for sign in (1,-1):
  if bad(a,b,sign*c):continue
  h,m=search(a,b,c*sign);H.update(h)
  for n,rows in m.items():M[n]+=rows
  print(e,sign,max(n for n,k in h),[(x,v)for x,v in h.items()if x[0]>=7])
assert max(n for n,m in H)==6
assert len([1 for n,m in H if n>=7])==0
print('PASS: seven anchors; no seven-label clique')
