"""Exact nine-Fano core shore boards. Standard library."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
import base64,zlib,json
WORD="aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa"
def matr(w,n):
 h=[[7 if i==j else 0 for j in range(n)]for i in range(n)]
 for (i,j),k in zip(((i,j)for i in range(n)for j in range(i)),w):h[i][j]=h[j][i]={'a':1,'c':2}[k]
 return h
import sys
import itertools,collections
def cores(wi):
 words=["aaaaaaaaaaaaaccaacacaaaccaaaccaaaaaa","aaaaaaaaaaaaaccaacacaaaccaaaccaaaccc","aaaaaaaaaaaaaccaacacaacacaacaccaacaa","aaaaaaaaaaaaaccaacacaacacaaccacaacac","aaaaaaaaaaaaaccaacacaccaaaaaccccaaac","aaaaaaaaaaaacacacaacacaacaccaaaccaaa","aaaaaaaaaaaacacacacaccccccaaaaaccaaa","aaaaaaaaacaaaacaaccaaacaaaccaacaacaa","aaaaaaaaacaacaaaaaaccccccaaaacaaaaca","aaaaaaaaacaacaaaaaaccccccaacacaaaaca","aaaaaaaaacaacaaacaaaaaaaaccccaaaaaac","aaaaaaaaacaacaaacaaccacccaaacaaaaacc","aaaaaaaaacaacaaacaaccacccaaacaaaccac","aaaaaaaaacaaccaaccacaccaaccacaacaaca","aaaaaaaaacacacaaccacacacaccaaaccaaaa","aaaaaaacacaccaacaacaccacacaaaaccaaaa","baaaaaaaaaaaaaaccaaacccaacaaccacaaaa","baaaaaaaaaccaaaccaacaccacaaacccaaaaa"];H=matr(words[wi],9);comp={0:[2,3,4,5,6,7],2:[1,2,3,4,5,6,7,8],7:[1,2,3,4,5,6,7,8]}[wi];hc=[[H[i][j]for j in comp]for i in comp];n=len(hc);ids=range(n);ed=list(combinations(ids,2));ng=[tuple(j for j in ids if hc[i][j]==2)for i in ids];high=[i for i in ids if len(ng[i])==3]
 # A rank-free local check of the three possible triangles of squares in Fano.
 ff=[{(i+j)%7 for j in (0,1,2,4)}for i in range(7)]
 squares=[(set(k),ff[k[0]]&ff[k[1]])for k in combinations(range(7),2)]
 shapes=Counter()
 for ss in combinations(squares,3):
  if not all(a[0]&b[0]and a[1]&b[1]for a,b in combinations(ss,2)):continue
  shapes[tuple(len(set.intersection(*(s[sh]for s in ss)))for sh in (0,1))]+=1
 print('square triads',shapes);assert shapes=={(1,1):28,(1,0):28,(0,1):28}
 def mask_has(m,i):return (m>>i)&1
 def all_shores(bits):
  types=[]
  for m in range(1,1<<n):
   if m.bit_count()<2:continue
   if any(mask_has(m,i)and mask_has(m,j)and not mask_has(m,k)for i,j in ed if hc[i][j]==1 for k in set(ng[i])&set(ng[j])):continue
   if any(mask_has(m,i) and sum(mask_has(m,j)for j in ng[i]) not in ((0,1,3)if b else (0,2))for i,b in zip(high,bits)):continue
   types.append(m)
  pair=[tuple(k for k,(i,j) in enumerate(ed)if mask_has(m,i)and mask_has(m,j))for m in types];foot=[tuple(i for i in ids if mask_has(m,i))for m in types];ad=[[k for k,p in enumerate(pair)if l in p]for l in range(len(ed))]
  result=[];stats=[0]
  def search(d,left,path,used):
   stats[0]+=1
   if not any(d):
    result.append(tuple(sorted(path+[1<<i for i,c in enumerate(left)for _ in range(c)])));return
   best=None
   for j,c in enumerate(d):
    if c==0:continue
    opts=[k for k in ad[j]if k not in used and all(d[p]>0 for p in pair[k])and all(left[i]>0 for i in foot[k])]
    if not opts:return
    score=(len(opts),-c,j)
    if best is None or score<best[0]:best=(score,opts)
   (_,_,j),opts=best;us=used|set(opts)
   # Choose simultaneously the entire remaining multiset of station masks covering pair j.
   for ss in combinations_with_replacement(opts,d[j]):
    dd=d[:];ll=left[:]
    for k in ss:
     for h in pair[k]:dd[h]-=1
     for i in foot[k]:ll[i]-=1
    if min(dd)<0 or min(ll)<0:continue
    search(dd,ll,path+[types[k]for k in ss],us)
  search([hc[i][j]for i,j in ed],[7]*n,[],set())
  return sorted(set(result)),stats[0]
 
 ALL={};total=0
 for bits in product((0,1),repeat=len(high)):
  sols,nodes=all_shores(bits);ALL[bits]=sols;total+=nodes
  print('GO',wi,bits,len(sols),nodes,flush=True)
 OK=[z for z in ALL if ALL[z] and ALL[tuple(1-x for x in z)]]
 cases=[]
 for bits in OK:
  for P in ALL[bits]:
   for M in ALL[tuple(1-x for x in bits)]:
    if P>M:continue
    if any(4*p.bit_count()-sum(max(0,(p&m).bit_count()-1)for m in M)>14 for p in P) or any(4*m.bit_count()-sum(max(0,(p&m).bit_count()-1)for p in P)>14 for m in M):continue
    cases.append((bits,P,M))
 print('COMP',wi,total,len(OK),len(cases),collections.Counter()if False else Counter((len(P),len(M))for _,P,M in cases),flush=True)
 return cases
W=["aaaaaaaaaaaaaccaacacaaaccaaaccaaaaaa","aaaaaaaaaaaaaccaacacaaaccaaaccaaaccc","aaaaaaaaaaaaaccaacacaacacaacaccaacaa","aaaaaaaaaaaaaccaacacaacacaaccacaacac","aaaaaaaaaaaaaccaacacaccaaaaaccccaaac","aaaaaaaaaaaacacacaacacaacaccaaaccaaa","aaaaaaaaaaaacacacacaccccccaaaaaccaaa","aaaaaaaaacaaaacaaccaaacaaaccaacaacaa","aaaaaaaaacaacaaaaaaccccccaaaacaaaaca","aaaaaaaaacaacaaaaaaccccccaacacaaaaca","aaaaaaaaacaacaaacaaaaaaaaccccaaaaaac","aaaaaaaaacaacaaacaaccacccaaacaaaaacc","aaaaaaaaacaacaaacaaccacccaaacaaaccac","aaaaaaaaacaaccaaccacaccaaccacaacaaca","aaaaaaaaacacacaaccacacacaccaaaccaaaa","aaaaaaacacaccaacaacaccacacaaaaccaaaa","baaaaaaaaaaaaaaccaaacccaacaaccacaaaa","baaaaaaaaaccaaaccaacaccacaaacccaaaaa"]
def en(sites):
 groups=sorted(set(sites));output=[]
 def rec(rest,cur):
  if not rest:
   marked=set(cur);new=[];ss=marked.copy()
   for a in sites:
    v=bool(a in ss);ss.discard(a);new.append((a<<1)+v)
   new += [1]*(7-len(cur));output.append(tuple(sorted(new)));return
  if len(cur)>=7:return
  low=rest&(-rest)
  for a in groups:
   if (a&low)and (a&rest)==a:rec(rest^a,cur+[a])
 rec(255,[]);return output
def fixed(P,Q,h):
 N=len(P);M=len(Q); p=[s.bit_count()for s in P]; 
 FF=[sum(1<<k for k,y in enumerate(Q)if (x&y).bit_count()>=2)for x in P]
 for x,b in zip(P,FF):
  if b.bit_count()>14:return False
  for j in range(9):
   deg=sum(bool(b>>k&1 and y>>j&1)for k,y in enumerate(Q))
   if deg>(4 if x>>j&1 else 1):return False
  if any(all(not h[i][j] for i,j in itertools.combinations(t,2)) for y in Q for t in itertools.combinations([j for j in range(9)if y&x&(1<<j)],3)):return False
 if any((a&b).bit_count()>2 for a,b in itertools.combinations(FF,2)):return False
 return True
def boards(wi):
 h=[[False]*9 for i in range(9)]
 for (i,j),t in zip(((i,j)for i in range(9)for j in range(i)),W[wi]):h[i][j]=h[j][i]=bool(t=='c')
 cases=cores(wi)
 use=range(len(cases))
 allsol=[];g=collections.Counter()
 for i in use:
  _,P,Q=cases[i];P0=en(P);Q0=en(Q);vc=[]
  for pa in P0:
   for qa in Q0:
    g['all']+=1
    if not fixed(pa,qa,h) or not fixed(qa,pa,h):continue
    g['good']+=1;vc.append([pa,qa])
  print('CASE',wi,i,len(P0),len(Q0),len(vc),flush=True);allsol+=vc
 ii=range(9);n=9;dd=[sum(h[i])for i in ii];order=sorted(ii,key=lambda i:dd.count(dd[i]));gr=[]
 def aut(part,m):
  if len(part)==n:gr.append([m[i]for i in ii]);return
  i=order[len(part)]
  for j in ii:
   if dd[j]==dd[i] and j not in m.values()and all(h[i][k]==h[j][l]for k,l in m.items()):
    m[i]=j;aut(part+[j],m);del m[i]
 aut([],{})
 atm=range(1<<n)
 ptab=[[sum(1<<p[i]for i in ii if (m>>i)&1) for m in atm]for p in gr]
 def canonical(P,Q):
  opts=[]
  for tr in ptab:
   a,b=tuple(sorted(tr[k]for k in P)),tuple(sorted(tr[k]for k in Q));opts.append(min((a,b),(b,a)))
  return min(opts)
 reps=sorted({canonical(P,Q)for P,Q in allsol});print('REPS',wi,len(gr),len(allsol),len(reps),flush=True)

 return reps

"""Exact common real Fano incidences: standard library, no graph/LP library."""
from itertools import permutations,combinations
from collections import defaultdict
from functools import reduce
from operator import or_
import json,sys,zlib,base64
def sets(k):return (j for j in range(7)if k>>j&1)
def make_designs():
 planes={tuple(sorted(sum(1<<pi[i] for i in range(7) if (i-j)%7 in (0,1,2,4))for j in range(7)))for pi in permutations(range(7))}
 assert len(planes)==30
 tt=[p for d in sorted(planes)for p in permutations(d)];n=len(tt);assert n==151200
 pats=[k for k in range(128)if k.bit_count()==4]
 row=[{k:bytearray(n//8)for k in pats}for j in range(7)];col=[{k:bytearray(n//8)for k in pats}for j in range(7)]
 slots=[tuple(sets(v))for v in range(128)]
 for v,rs in enumerate(tt):
  rb=v>>3;bb=1<<(v%8);cs=[0]*7
  for i,k in enumerate(rs):
   row[i][k][rb]|=bb
   for j in slots[k]:cs[j]|=1<<i
  for j,k in enumerate(cs):col[j][k][rb]|=bb
 rr=[{k:int.from_bytes(x,'little')for k,x in r.items()}for r in row]
 cc=[{k:int.from_bytes(x,'little')for k,x in r.items()}for r in col]
 cell=[[reduce(or_,[b for k,b in rr[i].items()if k>>j&1],0)for j in range(7)]for i in range(7)]
 return tt,rr,cc,cell,(1<<n)-1
TT,ROW,COL,CELL,ALL=make_designs()
def propagate(P,Q):
 N=len(P);M=len(Q);A=[[0 if not x&y else 2 if (x&y).bit_count()>=2 else 1 for y in Q]for x in P]
 ds=[ALL]*9;pi=[[k for k,x in enumerate(P)if x>>i&1]for i in range(9)];qi=[[k for k,x in enumerate(Q)if x>>i&1]for i in range(9)]
 assert all(len(v)==7 for v in pi+qi)
 while True:
  old=[r[:]for r in A]
  for shore,(XX,YY)in enumerate([(P,Q),(Q,P)]):
   R=A if not shore else list(map(list,zip(*A)));nx=len(XX);ny=len(YY)
   fx=[{v for v,z in enumerate(row)if z==2}for row in R];bx=[{i for i in range(nx)if j in fx[i]}for j in range(ny)]
   ov=[[len(a&b)for b in fx]for a in fx]
   if any(ov[i][j]>2 for i in range(nx)for j in range(i)):return None
   for k,(x,fs) in enumerate(zip(XX,fx)):
    if len(fs)>14:return None
    used=[sum(YY[j]>>i&1 for j in fs)for i in range(9)];lims=[4 if x>>i&1 else 1 for i in range(9)]
    if any(a>b for a,b in zip(used,lims)):return None
    ban=sum(1<<i for i in range(9)if used[i]==lims[i])
    for j in range(ny):
     if R[k][j]==1 and (YY[j]&ban or any(ov[k][r]>=2 for r in bx[j])):R[k][j]=0
   if shore:A=list(map(list,zip(*R)))
  for i in range(9):
   r,c=pi[i],qi[i];b=ds[i]
   for ai,u in enumerate(r):
    for bi,v in enumerate(c):
     if A[u][v]!=1:b &= CELL[ai][bi] if A[u][v]==2 else ALL^CELL[ai][bi]
   if not b:return None
   for sh,(X,Y,rr,ss,rt)in enumerate([(P,Q,r,c,ROW),(Q,P,c,r,COL)]):
    for ai,u in enumerate(rr):
     o=[v for v in range(len(Y))if v not in ss and (A[v][u]if sh else A[u][v])==2]
     counts=[sum(Y[v]>>k&1 for v in o)for k in range(9)];lims=[(4 if X[u]>>k&1 else 1)-counts[k]for k in range(9)]
     dd=[sum(1<<j for j,v in enumerate(ss)if Y[v]>>k&1)for k in range(9)]
     for pat,bb in rt[ai].items():
      if any((pat&d).bit_count()>l for d,l in zip(dd,lims)):b &= ALL^bb
   if not b:return None
   ds[i]=b
   for ai,u in enumerate(r):
    for bi,v in enumerate(c):
     if A[u][v]==1:
      w=b&CELL[ai][bi]
      if not w:A[u][v]=0
      elif w==b:A[u][v]=2
  if old==A:return A,ds
def price(P,Q,pr,cert):
 A,ds=pr
 x=P+Q; n=len(x); N=len(P); E={}; fixed=[set()for _ in x]
 for k in range(N):
  for l in range(len(Q)):
   if A[k][l]==2:fixed[k].add(l+N);fixed[l+N].add(k)
 bdst=[];idx=0
 for a in range(n):
  for b in range(a):
   isc=(a>=N)!=(b>=N);cap=1
   if isc:
    if x[a]&x[b] and not A[b][a-N]:cap=0
   elif x[a]&x[b]:cap=0
   if len(fixed[a]&fixed[b])>=2:cap=0
   if b in fixed[a]:
    if not cap:return False
    cap=2
   if cap:E[a,b]=E[b,a]=idx;idx+=1;bdst.append((1 if cap==2 else 0,1))
 ub=[];eq=[];bv=[];be=[]
 def new(row,sign,c):
  row=[(j,v) for j,v in row if j is not None and v]
  if sign:ub.append(row);bv.append(c)
  else:eq.append(row);be.append(c)
 for a in range(n):
  new([(E.get((a,b)),1)for b in range(n)],1,14)
  for i in range(9):
   Pk=[b for b in range(N)if x[b]>>i&1];Qk=[b for b in range(N,n)if x[b]>>i&1]
   s=(1 if a<N else -1) if x[a]>>i&1 else 0
   new([(E.get((a,b)),1)for b in Pk]+[(E.get((a,b)),-1)for b in Qk],0,-4*s)
   if not s:new([(E.get((a,b)),1)for b in Pk],1,1)
 for a in range(n):
  for b in range(a):
   if not fixed[a] and not fixed[b]:continue
   row=[(E.get((a,b)),1)]+[(E.get((b,w)),1)for w in fixed[a]]+[(E.get((a,w)),1)for w in fixed[b]-fixed[a]]
   new(row,1,2)
 for i in range(9):
  r=[k for k in range(N)if P[k]>>i&1];q=[k for k in range(len(Q))if Q[k]>>i&1]
  d=ds[i];num=[];weights=[]
  while d:lb=d&-d; d^=lb;num.append(lb.bit_length()-1);weights.append(idx);idx+=1;bdst.append((0,1))
  new([(j,1)for j in weights],0,1);m=[TT[q]for q in num]
  for ai,a in enumerate(r):
   for bi,b in enumerate(q):
    if A[a][b]!=1:continue
    new([(E.get((a,b+N)),-1)]+[(weights[j],1)for j in range(len(m))if m[j][ai]>>bi&1],0,0)
 rows=ub+eq;rhs=bv+be;co=[0]*idx;total=0;gap,vs=cert
 assert gap>0 and len({j for j,k in vs})==len(vs)
 for j,k in vs:
  assert 0<=j<len(rows) and (j>=len(ub) or k>=0)
  total+=k*rhs[j]
  for v,a in rows[j]:co[v]+=k*a
 assert sum(v*bdst[j][0 if v>0 else 1]for j,v in enumerate(co))-total==gap
 return gap

wi=2; expected="eNq9lE2uHCEMhO/y1h0J/wAmVxnNSaLcPQZcNcpT1ln1J0Nj4yrz66t//XzJ83qZ2yPv56WjdcAATEA8P4oWSBpJaptowvv9fM3vh0/vgAGY9f/0IOH02Vtt61JnrjpzhJ4lk+aAfn9LGqRJCtICofgkIemmnUraf8wllUtXXXmEoLOhJCM5tkGvgF4BvSIAi3kMmoh4tVT8HzEaQ2dDbH5ikBquEZQjnX4YJG5HQUL/KP2jkFgi81jmyRtZLkmu7G8ffr9znu9QPV+V1S/o0kcvZPITMl03p5lWyL1a7GjZ7FFra7fqHLFSCJCQ9PELdsCaQv6mkxSkdeqxZu2CGG1gtIEpybDNCwaNNmi0QaONwLad6DRvfRcpugDgo+hGciwOhiYpShKFPcfEKAhGQVihsEJhhcJREI6CsgfKHihHQf1v+VVLXW91Ed/Td0LdP1Q6b2lOyFqOXMEsCCoTqKatRpJSq2xkSiXTUSAqqFb702TVfR0cJdpZg4ooXkbdKvmZ97ydtHZNW7T2i3tjvh9ToGdicDxjXlqIngv8OOFzBaI9dq+/UjNg38Fdi++a1bMWyYfGb8tHQTrgQNcCtf0uAbO4Mw+ey6CFZR/ywf7ouqOWil2M0T446v+YwuD0yhlzMJjpa2fUsrXj3TuPx7yFcXMmLQYzZwV3syq4mwW0Dzq3VvWpKgpJnB+s2yctkDUu51TfQsVOF9/v338AG7a1Jw==";cert=json.loads(zlib.decompress(base64.b64decode(expected)));m=boards(wi);hist=[0,0];used=set();
for j,(P,Q) in enumerate(m):
 prop=propagate(P,Q)
 if prop is None:hist[0]+=1;continue
 assert price(P,Q,prop,cert[str(j)]);hist[1]+=1;used.add(str(j))
assert set(cert)==used and len(m)==47 and hist==[30,17];print('PASS host 2',hist)