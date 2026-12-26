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
@lru_cache(None)
def fixed_row(x,Q,heavy):
 FF=sum(1<<j for j,y in enumerate(Q)if (x&y).bit_count()>=2)
 if FF.bit_count()>14:return None
 if any((FF&sum(1<<j for j,y in enumerate(Q)if y>>i&1)).bit_count()>(4 if x>>i&1 else 1)for i in range(9)):return None
 for y in Q:
  t=[k for k in range(9)if y&x&(1<<k)]
  if any(all(not (heavy[i]>>j&1)for i,j in itertools.combinations(C,2))for C in itertools.combinations(t,3)):return None
 return FF
def fixed(P,Q,h):
 heavy=tuple(sum(1<<j for j,v in enumerate(line)if v)for line in h)
 FF=[fixed_row(x,Q,heavy)for x in P]
 if None in FF:return False
 return all((a&b).bit_count()<=2 for a,b in itertools.combinations(FF,2))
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
def price(P,Q,pr,cert,extra=False):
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
 if extra:
  for i,j in combinations(range(9),2):
   for V in [range(0,N),range(N,n)]:
    new([(E.get((a,b)),1)for a in V if x[a]>>i&1 for b in V if x[b]>>j&1],0,5)
 rows=ub+eq;rhs=bv+be;co=[0]*idx;total=0;gap,vs=cert
 assert gap>0 and len({j for j,k in vs})==len(vs)
 for j,k in vs:
  assert 0<=j<len(rows) and (j>=len(ub) or k>=0)
  total+=k*rhs[j]
  for v,a in rows[j]:co[v]+=k*a
 assert sum(v*bdst[j][0 if v>0 else 1]for j,v in enumerate(co))-total==gap
 return gap

def inv(m):
 n=len(m); a=[[F(v) for v in row]+[F(j==i) for j in range(n)]for i,row in enumerate(m)]
 for i in range(n):
  k=next(j for j in range(i,n)if a[j][i]);a[i],a[k]=a[k],a[i]
  t=a[i][i];a[i]=[z/t for z in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[n:] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,x):return [dot(r,x)for r in M]



def last_direct(P,Q):
 w=W[7];n=9
 M=[[7*int(i==j)for j in range(n)]for i in range(n)]
 for (i,j),k in zip(((i,j)for i in range(n)for j in range(i)),w):M[i][j]=M[j][i]=1 if k=='a'else 2
 assert any(510 in X and any((510&y).bit_count()>=2 and y&1 for y in Y)for X,Y in [(P,Q),(Q,P)])
 b=inv([[2*u for u in r]for r in M]);g=inv([[35 if i==j else -10 if M[i][j]==2 else -1 for j in range(n)]for i in range(n)])
 v=[0]+[1]*8;t=[9*x-4 for x in v];pr=dot(v,mv(b,v))+dot(t,mv(g,t))/126
 assert pr-F(4,9)==F(3634,65945)>0

def read(s):return json.loads(zlib.decompress(base64.b64decode(s)))
a=read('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');b=read('eNpl1EuSJCEIANC71NqKkJ9AX6WiTtIxdx8UJBe98oW/JBX5fZG9fj6s4/MBnAP5Oz4gUlAerBtGBccEYQ3RWgkhKPBMGEkCZ3wgxYa5d4iHJWS8s08ihCbksCyvtUuuFPFKYLwzkBkb5uKgPFyj5FSCvchS2KIWD1gpuTK9o2Ytv/J55zmUyDOw73e8YHIcMsQZC/uAfUZi2S7NNo5lt2jMBcuZ6CgHNOPI3ymiK8arNUuANAorwZK7k0zbk05M4DumKfvmKeKfsu+X/IrtKlYLbSyqLjSA7AtFLJf8UHp8tfQZtodejEyKI9sfOPHxTsz44icu2XdanNPQSEDCFLW4JSWPAK/uCqfV0pZfac9TatXONEFb1vKryNuSdZ93n0OrvkGREgOw8s3q7wgWNzWuPWWz1X1++5gr2JC0tHXC2QeKLJWEuBef3/PKrExGqsRBnZC5hArzilfJ41mXtObRihd1oFNvhqFQfPBcoIzzJvg0EfA62RTneIqMZhsPNVs/Ld1VUVfo1JdcLmTZeo4jaUSW2s/+SKJUvCnLR7z6hFTX2j+18kcfwegkyS6PQN95bVRLaUoGG7CKEq1mIfoVzVYUxQQWtOefInUUaZGKZ5zTIlUK1GNELW7JnXYXyqpj0/o34tg0wt93QjhvEphUgTGXSgetejGpEgOWXOhTQfJ6o2z3Vr5qB6pCM6Fq0ORZcP6zlZ+t/v0HOIF97A==')
assert len(a)==182 and len(b)==8 and not set(a)&set(b)
m=boards(7);assert len(m)==1030;counts=[0]*4;used=set()
for j,(P,Q) in enumerate(m):
 if j==181:last_direct(P,Q);counts[3]+=1;continue
 d=propagate(P,Q)
 if d is None:counts[0]+=1;continue
 j=str(j)
 if j in a:assert price(P,Q,d,a[j]);counts[1]+=1
 else:assert price(P,Q,d,b[j],True);counts[2]+=1
 used.add(j)
assert set(a)|set(b)==used and counts==[839,182,8,1];print('PASS all 1030 real mother boards:',counts)
