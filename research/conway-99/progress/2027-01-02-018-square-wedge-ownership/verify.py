from itertools import combinations,product
from collections import Counter
def mask(x):return sum(1<<i for i in x)
def loc(x):return [i for i in range(x.bit_length())if x>>i&1]
Q=[43,86,89,101,149,172,178,202]
A=[sum(1<<(j+8)for j,m in enumerate(Q)if m>>i&1)for i in range(8)]+Q
P=255;ALL=65535
S={mask([i,j])|(A[i]&A[j])for i,j in combinations(range(8),2)if int.bit_count(A[i]&A[j])==2}
assert len(S)==20
H={}
for u,v in product(combinations(range(8),4),combinations(range(8,16),4)):
 h=mask(u+v);e=sum((A[i]&h).bit_count()for i in u)
 if e not in (11,12)or any((A[i]&h).bit_count()>3 for i in loc(h))or any((A[i]&(ALL^h)).bit_count()>3 for i in loc(ALL^h)):continue
 H[h]=e
assert Counter(H.values())=={11:16,12:2}
top=Counter();sides=[]
for s in sorted(S):
 F=[f for f,e in H.items()if e==11 and f&s==s];pairs=sum(f&g==s for f,g in combinations(F,2));top[len(F),pairs]+=1
 blind=[i for i in range(16)if not s&(1<<i)and not A[i]&s]
 for u,v in product([i for i in blind if i<8],[i for i in blind if i>=8]):
  if not(A[u]>>v&1):continue
  mask0=mask([u,v]);G=[(f,e)for f,e in H.items()if f&s==s and not f&mask0]
  sides.append((s,G))
print('dark slots and disjoint pairs',top)
assert top=={(0,0):4,(3,0):8,(5,1):8}
def sig(s,G):
 n=len(G);cap=tuple(1 if e==12 else 2 for _,e in G)
 oks=frozenset((i,j)for i,j in combinations(range(n),2)if G[i][0]&G[j][0]==s)
 return cap,oks
T=set(sig(s,g)for s,g in sides)
def best(a,b):
 ca,Ea=a;cb,Eb=b;adj=[[]for _ in cb];bestval=0
 def dfs(i,e):
  nonlocal bestval
  if i==len(ca):bestval=max(bestval,e);return
  for idx in [()]+[(j,)for j in range(len(cb))]+(list(Eb)if ca[i]==2 else []):
   if any(len(adj[j])>=cb[j]or adj[j]and (adj[j][0],i)not in Ea for j in idx):continue
   for j in idx:adj[j].append(i)
   dfs(i+1,e+len(idx))
   for j in idx:adj[j].pop()
 dfs(0,0);return bestval
near=Counter((sum(e==11 for _,e in g),sum(e==12 for _,e in g),len(sig(s,g)[1]))for s,g in sides)
M=max(best(a,b)for a,b in product(T,repeat=2))
print('light signed sides',near,'named types',len(T),'maximum',M)
assert near=={(2,1,2):16,(3,0,0):8,(5,0,1):8,(3,1,3):8,(0,1,0):8} and M==7
print('PASS')

# Regenerate the four-centre square census, without using a five-fan cache.
import hashlib, json, subprocess, sys, tempfile
from pathlib import Path
up=Path(sys.argv[1]).resolve()
src=(up/'verify.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
env={}
exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'),env)
with tempfile.TemporaryDirectory() as wd:
 subprocess.run(['node',str(up/'cat18.cjs')],cwd=wd,check=True)
 boards=json.loads((Path(wd)/'core18.json').read_text());assert len(boards)==26
from itertools import permutations
def form(B,l,r,s):
 # Four signed native sites on each shore, with the two square roots first.
 def order(i):return [p for p in permutations(i) if all(bool((s>>a)&1)==(k<2) for k,a in enumerate(p))]
 return min(sum(((B[i]>>j)&1)<<(a*4+b)for a,i in enumerate(x)for b,j in enumerate(y)) for x in order(l) for y in order(r))
def marks(B,h,s,j):return form(B,loc(h&((1<<j)-1)),loc(h>>j) and [i+j for i in loc(h>>j)],s)
def tr(F):return min(sum(((F>>(i*4+j))&1)<<(a*4+b)for a,j in enumerate(x)for b,i in enumerate(y))for x in perms for y in perms)
perms=[l+r for l in permutations([0,1])for r in permutations([2,3])]
cnt=Counter();five=[]
for k,rr in enumerate(boards):
 A2=env['core'](rr);U=env['halves'](A2)
 def F(ch,fr):
  if len(ch)>=4:
   old=[]
   for u,v in combinations(ch,2):
    s=U[u][0]&U[v][0]
    if s.bit_count()==4:
     assert all((A2[x]&s).bit_count()==2 for x in loc(s))
     old.append((u,v,s))
   if len(ch)==4:cnt[len(old)]+=1
   if k==13 and len(ch)==5:
    assert list(ch)==[0,1,3,4,5] and len(old)==6
    five.extend((u,v,marks(A2,U[u][0],s,9),marks(A2,U[v][0],s,9))for u,v,s in old)
    assert sum(3 in i[:2]for i in five)==4
   if len(ch)==5:return
  for p,j in enumerate(fr):
   if any(any(not(A2[x]>>y&1)for x in loc(I&511)for y in [b+9 for b in loc(I>>9)])for u,v in combinations(ch,2)for I in [U[u][0]&U[v][0]&U[j][0]]):continue
   F(ch+(j,),[u for u in fr[p+1:]if env['compat'](A2,U[j],U[u])])
 F((),list(range(len(U))))
print('four fans and old squares',cnt, 'marked five-fan squares',five)
assert cnt=={2:27,3:54,4:30,5:4}
def bestrel(a,b,rel):
 ga,ea=a;gb,eb=b;adj=[[]for _ in gb];res=0
 def visit(i,total):
  nonlocal res
  if i==len(ga):res=max(res,total);return
  allowed={j for j in range(len(gb)) if (ga[i],gb[j])in rel}
  for take in [()]+[(j,)for j in allowed]+[ij for ij in eb if set(ij)<=allowed]:
   if any(len(adj[j])>=2 or adj[j] and (adj[j][0],i)not in ea for j in take):continue
   for j in take:adj[j].append(i)
   visit(i+1,total+len(take))
   for j in take:adj[j].pop()
 visit(0,0);return res
opts=[]
for s in sorted(S):
 g=sorted(h for h,e in H.items()if e==11 and h&s==s)
 opts.append((tuple(marks(A,h,s,8)for h in g),frozenset((i,j)for i,j in combinations(range(len(g)),2)if g[i]&g[j]==s)))
for allsix in [0,1]:
 rel=set()
 for i,j,a,b in five:
  if not allsix and i!=3 and j!=3:continue
  for p,q in [(a,b),(tr(a),tr(b))]:rel.update([(p,q),(q,p)])
 sup=max(bestrel(a,b,rel)for a in opts for b in opts)
 print('five first/all relation + square-board bound:',allsix,sorted(rel),sup)
def rooted(B,h,s,n,flip=0,sw=0):
 p=[i for i in loc(s)if i<n];m=[i for i in loc(s)if i>=n]
 if sw:p,m=m,p
 if flip&1:p=p[::-1]
 if flip&2:m=m[::-1]
 o=set(loc(h^s));x=sorted(i for i in o if (i<n)!=bool(sw));y=sorted(o-set(x))
 return min(sum(((B[i]>>j)&1)<<(4*t+u)for t,i in enumerate(p+list(g))for u,j in enumerate(m+list(k)))for g in permutations(x)for k in permutations(y))
B=env['core'](boards[13]);U=env['halves'](B)
rel=[set(),set()];pairscore=Counter()
for i,j,_,_ in five:
 h=U[i][0];g=U[j][0];s=h&g
 for fl,sw in product(range(4),range(2)):
  a,b=[rooted(B,v,s,9,fl,sw)for v in (h,g)];rel[1].update([(a,b),(b,a)])
  if i==3 or j==3:rel[0].update([(a,b),(b,a)])
def side(s,fl,opp):
 F=sorted(h for h,e in H.items()if e==11 and h&s==s and not h&opp)
 return (tuple(rooted(A,h,s,8,fl)for h in F),frozenset((i,j)for i,j in combinations(range(len(F)),2)if F[i]&F[j]==s))
def types(near,flip):
 ss=set()
 for s in S:
  opp=[0] if not near else [(1<<i)|(1<<j)for i in range(8)for j in range(8,16)if A[i]>>j&1 and not(s>>i&1 or s>>j&1 or (A[i]|A[j])&s)]
  for x in opp:
   for fl in flip:ss.add(side(s,fl,x))
 return ss
for near0,which in product(range(2),range(2)):
 ll=types(near0,[0]);rr=types(near0,range(4))
 v=max(bestrel(l,r,rel[which])for l in ll for r in rr)
 pairscore[near0,which]=v;print('root labelled bound',near0,which,v)
print('PASS fixed four true square stations and the two role classes',pairscore)
assert pairscore=={(0,0):4,(0,1):6,(1,0):4,(1,1):6}
