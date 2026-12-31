"""Regenerate all necessary 032 inverse-shore and double-touch domains. Standard library."""
import sys, subprocess
from functools import lru_cache
from collections import Counter,defaultdict
from itertools import permutations,combinations,product
V=range(16); bits=range(4); two=tuple(combinations(bits,2))
ip=tuple(tuple(2*(v>>i&1)-1 for i in bits)for v in V)
mom=tuple(row+tuple(row[i]*row[j]for i,j in two)for row in ip)
def sig(seq):return tuple(sum(mom[v][i]for v in seq)for i in range(10))
group=[tuple(sum((v>>p[k]&1)<<k for k in bits)^a for v in V)for p in permutations(bits)for a in V]
def mapcodes(g,a):return tuple(sorted(g[v]for v in a))

@lru_cache(None)
def shores(n,m):
 out=defaultdict(list)
 for word in range(65536):
  dup=[v for v in V if word>>v&1];left=n-2*len(dup)
  if left<0 or any(word>>(v^(1<<i))&1 for v in dup for i in bits):continue
  rest=[v for v in V if v not in dup and all((v^(1<<i))not in dup for i in bits)]
  if len(rest)<left:continue
  for s in combinations(rest,left):
   a=tuple(sorted(dup+dup+list(s)));k=sig(a)
   if max(map(abs,k[:4]))<=m:out[k].append(a)
 return out
@lru_cache(None)
def balanced(pop,size):
 return tuple(sum(1<<i for i in ids)for ids in combinations(range(len(pop)),size)if all(sum(ip[pop[i]][j]for i in ids)==0 for j in bits))
@lru_cache(None)
def labeled(pop,roots,links):
 if not roots:return {tuple((v,0)for v in pop)}
 out=set()
 for t in product(*[balanced(pop,8-2*links[r].bit_count())for r in roots]):
  if any((v&w).bit_count()+(links[roots[i]]&links[roots[j]]).bit_count()>2 for (i,v),(j,w)in combinations(enumerate(t),2)):continue
  out.add(tuple(sorted((v,sum(1<<r for u,r in zip(t,roots)if u>>j&1))for j,v in enumerate(pop))))
 return out

def iso(a,g,p):
 return tuple(sorted((g[v],sum(1<<pk for k,pk in enumerate(p)if m>>k&1))for v,m in a))
def cases(p,m):
 nd=p+m;l=16-2*nd-p+m;r=32-4*nd-l
 A,B=shores(l,2+nd),shores(r,2+nd)
 pairs={(a,b)for k in A for a in A[k]for b in B.get(k[:4]+tuple(-v for v in k[4:]),())if max(Counter(a+b).values())<=2}
 count=len(pairs);allp=[a+tuple(p+j for j in b)for a in permutations(range(p))for b in permutations(range(m))]
 links=[];seen=set()
 for w in range(1<<(p*m)):
  E=frozenset((i,p+j)for i in range(p)for j in range(m)if w>>(i*m+j)&1)
  if E in seen:continue
  if p==2 and any(all((i,j)not in E for i in range(p))for j in range(p,nd)):continue
  if m==2 and any(all((i,j)not in E for j in range(p,nd))for i in range(p)):continue
  seen|={frozenset((g[i],g[j])for i,j in E)for g in allp}
  links.append(tuple(sum(1<<v for v in range(nd)if (u,v)in E or(v,u)in E)for u in range(nd)))
 nrep=0;nn=Counter();inputs=[];opp_parity=0
 while pairs:
  a,b=min(pairs);orb={(mapcodes(g,a),mapcodes(g,b))for g in group}
  if p==m:orb|={(y,x)for x,y in orb}
  pairs-=orb;nrep+=1
  if nd==0 and len(set(a))==8 and len(set(b))==8:
   assert {v.bit_count()%2 for v in a}!={v.bit_count()%2 for v in b};opp_parity+=1;continue
  autos=[g for g in group if mapcodes(g,a)==a and mapcodes(g,b)==b]
  for conn in links:
   xl=labeled(a,tuple(range(p,nd)),conn);xr=labeled(b,tuple(range(p)),conn)
   perms=[h for h in allp if all((conn[i]>>j&1)==(conn[h[i]]>>h[j]&1)for i in range(nd)for j in range(nd))]
   marks=set(product(xl,xr));edges=sum(u.bit_count()for u in conn)//2;correct=int((p,m,edges)==(1,1,0))
   while marks:
    x,y=min(marks);marks-=set((iso(x,g,h),iso(y,g,h))for g in autos for h in perms)
    nn['marked',edges]+=1
    if correct and any(sum((s^t).bit_count()>=3 for t,d in bb if not d)<2 for aa,bb in ((x,y),(y,x))for s,u in aa if not u):continue
    nn['submitted',edges]+=1
    inputs.append([len(inputs),l,r,nd,correct,*conn,*(u for vv in x+y for u in vv)])
 data=''.join(' '.join(map(str,row))+'\n'for row in inputs)
 ret=subprocess.run([sys.argv[1]],input=data,text=True,capture_output=True,check=True)
 matches=[list(map(int,line.split()))for line in ret.stdout.splitlines()]
 assert len(inputs)==len(matches) and [a[0]for a in matches]==list(range(len(inputs)))
 assert all(gone==0 for _,gone,nodes in matches)
 nr=sum(row[2] for row in matches)
 print((p,m),': ordered',count,'orbits',nrep,'marks',dict(sorted(nn.items())),'strict zero cases',len(inputs),'nodes',nr,'analytic',opp_parity,flush=True)
 return count,nrep,len(inputs),nr,opp_parity

if __name__=='__main__':
 expected={(0,0):(3,2,1,12,1),(1,0):(32,2,15,15,0),(1,1):(1300,20,1080,1080,0),(2,0):(392,10,59,59,0),(2,1):(8224,52,98,98,0),(2,2):(29292,120,62,438,0)}
 for (p,m),target in expected.items():assert cases(p,m)==target
 print('PASS: all 1315 submitted types empty; the remaining unit-parity type is impossible by the cube argument.')
