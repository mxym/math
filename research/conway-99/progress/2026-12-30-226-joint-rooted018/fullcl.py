from joint18 import *
import itertools as it
from pathlib import Path
def uv(s):
 k,p,q,t,bb,cc=s;X,Y=signfs(s);a,b=X;c,d=Y;ds=lambda i,v:3*int(i==v)-int(v in bits(ad[i]))
 w=[sum(ds(j,v)for j in [0,1+p,1+q,1+t])-((a>>v&1)-(b>>v&1)+(c>>v&1)-(d>>v&1)) if k==0 else (a>>v&1)-(b>>v&1)-(c>>v&1)+(d>>v&1)-ds(q+1,v)+ds(t+1,v)for v in range(99)]
 return intset(i for i,h in enumerate(w)if h==1),intset(i for i,h in enumerate(w)if h==-1)
def intset(xs):return sum(1<<j for j in xs)
def b2(n):return [n&((1<<64)-1),n>>64]
DO=[];rr=json.loads(Path('joint18-surv.json').read_text())
for i,s,g in rr:
 for n in range(2,maxcl(g,len(s))+1):
  for e in it.combinations(range(len(s)),n):
   if not all(g[a]>>b&1 for a,b in it.combinations(e,2)):continue
   ff=tuple(sorted(set(v for j in e for v in signfs(s[j]))));P,N=uv(s[e[0]])
   DO.append((i,e,P,N,ff))
with open('fullcl.in','w') as f:
 print(len(DO),file=f)
 for id,(i,e,P,N,ff)in enumerate(DO):
  print(id,len(e),len(ff),*b2(P),*b2(N),*[vv for pp,nn in ff for vv in [*[i-1 for i in bits(pp)],*b2(nn)]],file=f)
Path('fullcl.map').write_text(json.dumps([[i,e]for i,e,P,N,ff in DO]))
print(len(DO),Counter(len(d[1])for d in DO))
