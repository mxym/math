"""Zhang, Yongxian. Fano and 016 common-extension inventory. Exact, stdlib."""
from itertools import product,combinations
from math import isqrt,lcm,gcd
from functools import reduce
from collections import Counter
from pathlib import Path
import json
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mp(N):
 def search(R,P,X):
  if not P and not X:yield tuple(sorted(R));return
  a=min(P|X,key=lambda i:(-len(N[i]&P),i))
  for i in sorted(P-N[a]):
   yield from search(R+[i],P&N[i],X&N[i]);P.remove(i);X.add(i)
 return sorted(search([],set(range(len(N))),set()))
def stats(f,a,b):
 A,B=a+7,b+7;den=lcm(9,A,B);mu=14*A*B
 ell=set()
 for s in range(a+1):
  for t in range(b+1):
   u=56*(den//9)+s*s*(den//A)+t*t*(den//B)
   for h in range(s+t,min(43,u//den)+1):
    zz=mu*14*den*(u-den*h);rt=isqrt(zz)
    if rt**2!=zz: continue
    for j in range(min(4,f)+1):
     if (h-j-s-t)%2 or h<j+s+t:continue
     for k in range(s,a-(a-s)%2+1,2):
      l=h-j-k
      if t<=l<=b and not (l-t)%2:ell.add((s,t,rt,j,k,l))
 if not ell:return 'no',[],0
 g=reduce(gcd,[e[2] for e in ell]);N0=mu*(14*den)**2
 if not g or N0%(g*g):return 'trace',[],0
 N=N0//(g*g);ell=sorted((s,t,rt//g,j,k,l)for s,t,rt,j,k,l in ell)
 return 'types',ell,N
def cases(split):
 cnt=Counter();clcounts=[];nf=0
 for f in range(29):
  for b in range((43-f)//2+1):
   a=43-f-b; A,B=a+7,b+7;key=f'{f},{a},{b}';nf+=1
   status,L,N=stats(f,a,b);cnt[status]+=1
   if not L:continue
   R=[99,14*f,16*a,16*b,a*(14+2*a),b*(14+2*b),N]
   if key not in split:
    X=[[1,j,k,l,s*s,t*t,y*y]for s,t,y,j,k,l in L]
    yield key,X,R
    continue
   rows={}
   for s,t,y,j,k,l in L:
    for p in product({s,-s},{t,-t},{y,-y}):rows.setdefault(p,set()).add((j,k,l))
   V=sorted(rows);n=len(V);H=[set()for _ in V];den=lcm(9,A,B,N)
   def compat(p,q):
    s,t,y=p;S,T,Y=q
    return (2*(den//9)+s*S*(den//A)+t*T*(den//B)-14*y*Y*(den//N))%den==0
   assert all(compat(v,v)for v in V)
   for i,j in combinations(range(n),2):
    if compat(V[i],V[j]):H[i].add(j);H[j].add(i)
   cs=mp(H);clcounts.append(len(cs))
   for z,c in enumerate(cs):
    X=[]
    for i in c:
     s,t,y=V[i]
     X.extend([1,j,k,l,s*s,t*t,y*y,s,t,y,s*t,s*y,t*y]for j,k,l in rows[V[i]])
    yield key+';'+str(z),X,R+[0]*6
 assert nf==442 and cnt=={'no':292,'trace':52,'types':98}
 assert len(clcounts)==7
if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('prices.json').read_text())
 split=set(d['split']);assert len(split)==7
 pr=d['certificates'];used=set();nc=0
 for key,X,R in cases(split):
  p=pr[key];assert len(p)==len(R) and all(type(x)is int for x in p)
  assert all(dot(row,p)>=0 for row in X) and dot(R,p)<0,key
  used.add(key);nc+=(';') in key
 assert used==set(pr)
 print('PASS: 442 root/Fano inventories; 292 empty, 52 trace divisibility, 91 local certificates,',nc,'pairwise-clique certificates; F+a+b<=42.')
