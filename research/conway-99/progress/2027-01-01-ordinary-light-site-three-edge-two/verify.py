from itertools import combinations,product
from collections import Counter
from pathlib import Path
rows=(43,86,89,101,149,172,178,202)
A=[sum(((rows[q]>>x)&1)<<(8+q)for q in range(8))for x in range(8)]+list(rows)
V=list(range(16));S=[]
for p in combinations(range(8),2):
 m=tuple(j for j in range(8,16)if all(A[i]>>j&1 for i in p))
 if len(m)!=2:continue
 s=sum(1<<i for i in p+m);bp=[i for i in range(8)if not(A[i]&s or s>>i&1)];bm=[i for i in range(8,16)if not(A[i]&s or s>>i&1)]
 for u,v in product(bp,bm):
  ps=sum(1<<i for i in p)+(1<<v);ns=sum(1<<i for i in m)+(1<<u)
  S.append((s,u,v,ps,ns))
assert len(S)==80
def ok(g,h):
 s,u,v,p,n=g;t,a,b,q,m=h
 if s==t and (u==a or v==b):return False
 I=p&q;J=n&m;L=p&m;M=n&q
 for i,j,k,l in ((I,J,L,M),(J,I,M,L),(L,M,I,J),(M,L,J,I)):
  if max(i.bit_count(),j.bit_count())>2:return False
  if i.bit_count()==2:
   if k.bit_count()>1 or l.bit_count()>1:return False # oppositions <=1 of each orientation for product positive
   r,w=[x for x in V if i>>x&1];f=A[r]&A[w]
   if f&~j:return False # existing common neighbours cannot be omitted on this 16-site core
   if any(A[x]&i !=i for x in V if j>>x&1):return False
 return True
adj=[sum(1<<j for j,h in enumerate(S)if i!=j and ok(g,h))for i,g in enumerate(S)]

import itertools,collections,tempfile,subprocess,shutil
from itertools import permutations
def loc(k):return [i for i in V if k>>i&1]
def cards(f):return frozenset(f.items())
def decks(x):
 s,u,v,p,n=x;mark=loc(p|n);sg=[i in loc(p)for i in mark]
 # All embeddings of this named 3+3 signature into the ordinary graph
 plus=[i for i in mark if p>>i&1];minus=[i for i in mark if n>>i&1];names=plus+minus
 adj=tuple(tuple(bool(A[t]>>w&1)for w in minus)for t in plus);de=set();em=0
 for l in itertools.permutations(range(8),3):
  cand=[[w for w in range(8,16)if tuple(bool(A[t]>>w&1)for t in l)==tuple(row[j]for row in adj)]for j in range(3)]
  for rr in itertools.product(*cand):
   if len(set(rr))<3:continue
   G=l+rr;em+=1;out=collections.Counter()
   for j in V:
    if j not in G:out[sum(1<<i for u0,i in zip(G,names)if A[j]>>u0&1),int(j<8)]+=1
   de.add(cards(out))
 return tuple(sorted(tuple(sorted(ooo))for ooo in de))
B1=[m for m in range(1<<8) if m.bit_count()==2 and (A[loc(m)[0]]&A[loc(m)[1]]).bit_count()==1]
B2=[m<<8 for m in range(1<<8) if m.bit_count()==2 and (A[8+loc(m)[0]]&A[8+loc(m)[1]]).bit_count()==1]
def hosts():
 for P in itertools.permutations(B2):
  H=[a+b for a,b in zip(B1,P)];B=collections.Counter()
  if any((A[v]&h).bit_count()>1 for h in H for v in loc(h)):continue
  for h in H:
   for a in loc(h&255):
    for b in loc(h&~255):B[(1<<a)+(1<<b)]+=1
  for a in range(8):
   for b in range(8,16):B[(1<<a)+(1<<b)]-=2-(A[a]>>b&1)
  if max(B.values())>0:continue
  X=collections.Counter({k:-v for k,v in B.items()if v});X[0]=11;X.update(H);assert sum(X.values())==83
  yield H,X
def force(x,y):
 # shared cells with at least 2 same-sign; all actual common neighbours of such pair
 # have known opposite sign for both. Return external masks predicate tuple (m,signX,signY) all physical neighbors of m.
 p,n=x[-2:];q,m=y[-2:];out=[]
 for a,r in [(p,1),(n,-1)]:
  for b,t in [(q,1),(m,-1)]:
   z=a&b
   if z.bit_count()==2:out.append((z,-r,-t))
 return out

def keyperm(k,p):return sum(1<<p[i]for i in V if k>>i&1)
def autos():
 rr=[t&255 for t in A[8:]]
 for L in permutations(range(8)):
  sub=[sum(1<<L[i]for i in range(8) if r>>i&1)for r in rr]
  if sorted(sub)==sorted(rr):yield tuple(L)+tuple(8+rr.index(v)for v in sub)
  tar=[A[i]>>8 for i in range(8)]
  if sorted(sub)==sorted(tar):yield tuple(x+8 for x in L)+tuple(tar.index(v)for v in sub)

from collections import defaultdict
from itertools import permutations
def boards(x):
 _,_,_,p,n=x;plus=loc(p);minus=loc(n);names=plus+minus;ans=defaultdict(set)
 adj=tuple(tuple(bool(A[t]>>w&1)for w in minus)for t in plus)
 for l in permutations(range(8),3):
  cand=[[w for w in range(8,16)if tuple(bool(A[t]>>w&1)for t in l)==tuple(row[j]for row in adj)]for j in range(3)]
  for rr in product(*cand):
   if len(set(rr))<3:continue
   G=l+rr;d=defaultdict(list)
   for j in range(16):
    if j not in G:d[sum(1<<i for z,i in zip(G,names)if A[j]>>z&1),int(j>=8)].append(j)
   keys=sorted(d);pat=tuple((k,n,len(d[k,n])) for k,n in keys)
   for blocks in product(*(permutations(d[k])for k in keys)):
    seq=sum((list(b)for b in blocks),[]);mat=tuple(sum(1<<i for i,z in enumerate(seq)if A[j]>>z&1)for j in seq);ans[pat].add(mat)
 return ans

def labelled_boards(x):
 _,_,_,p,n=x;plus=loc(p);minus=loc(n);names=plus+minus;ans=defaultdict(dict)
 adj=tuple(tuple(bool(A[t]>>w&1)for w in minus)for t in plus)
 for l in permutations(range(8),3):
  cand=[[w for w in range(8,16)if tuple(bool(A[t]>>w&1)for t in l)==tuple(row[j]for row in adj)]for j in range(3)]
  for rr in product(*cand):
   if len(set(rr))<3:continue
   G=l+rr;d=defaultdict(list)
   for j in range(16):
    if j not in G:d[sum(1<<i for z,i in zip(G,names)if A[j]>>z&1),int(j>=8)].append(j)
   keys=sorted(d);pat=tuple((k,n,len(d[k,n])) for k,n in keys)
   for blocks in product(*(permutations(d[k])for k in keys)):
    seq=sum((list(b)for b in blocks),[]);mat=tuple(sum(1<<i for i,z in enumerate(seq)if A[j]>>z&1)for j in seq);ans[pat][mat]=tuple(G)+tuple(seq)
 return ans

def main(mode):
 assert mode in ("site","edge"); k=4 if mode=="site" else 3
 D=Path(__file__).resolve().parent
 # Check explicitly that the native C8 input is a relabelling of the published incidence table.
 old=(53,77,83,106,154,166,169,212)
 assert any(sorted(sum(1<<L[i]for i in range(8)if r>>i&1)for r in old)==sorted(rows)for L in permutations(range(8)))
 pp=list(autos());B={tuple(sorted(h)):cnt for h,cnt in hosts()}
 R=sorted(k for k in B if k==min(tuple(sorted(keyperm(v,p)for v in k))for p in pp))
 assert (len(B),len(pp),len(R))==(1820,16,163)
 with tempfile.TemporaryDirectory() as wd:
  t=Path(wd)
  with (t/"light-registry.dat").open("w")as of:
   print(len(R),file=of);total=0
   for h in R:
    orb={tuple(sorted(keyperm(k,p)for k in h))for p in pp};assert orb<=B.keys();total+=len(orb)
    print(len(orb),*sorted(k for k,n in B[h].items()for _ in range(n)),file=of)
   assert total==1820;ds=[]
   for j,(s,u,v,p,n)in enumerate(S):
    dd=decks(S[j]);ds.append(len(dd))
    print(p,n,int(bool(A[u]>>v&1)),*((adj[j]>>i)&1 for i in range(80)),len(dd),file=of)
    for ve in dd:
     print(len(ve),*[z for ((m,sg),ct)in ve for z in (m,1 if sg else -1,ct)],file=of)
   assert collections.Counter(ds)=={4:32,9:48}

  with (t/"light-board-registry.dat").open("w") as of:
   for i,ss in enumerate(S):
    dd=boards(ss);print(len(dd),file=of)
    for pat,rs in sorted(dd.items()):
     print(len(pat),*[v for triple in pat for v in triple],len(rs),file=of)
     for r in sorted(rs):print(*r,file=of)
  with (t/"light-hosts-all.dat").open("w")as of:
   for _,cnt in hosts():print(*sorted(k for k,n in cnt.items()for _ in range(n)),file=of)
  with (t/"light-board-maps.dat").open("w")as of:
   for ss in S:
    dd=labelled_boards(ss)
    assert {p:set(v) for p,v in dd.items()}==boards(ss)
    print(len(dd),file=of)
    for pat,rows0 in sorted(dd.items()):
     print(len(pat),*[z for triple in pat for z in triple],len(rows0),file=of)
     for row,mapping in sorted(rows0.items()):
      assert sorted(mapping)==list(range(16))
      print(*row,*mapping,file=of)
  cc=shutil.which("g++")or shutil.which("c++");assert cc
  for prog in ["enumerate","simultaneous","edges"]:
   subprocess.run([cc,"-O3","-std=c++17",str(D/(prog+".cpp")),"-o",str(t/prog)],cwd=t,check=True)
  def parse(line):
   v=line.split();assert v and v[0]=='C'
   h,*a=map(int,v[1:]);assert 0<=h<163 and len(set(a))==len(a) and all(0<=i<80 for i in a)
   return h,tuple(sorted(a))
  def pieces(seq):return {(h,a)for h,a in seq}
  def fmt(key):h,a=key;return 'C '+str(h)+' '+' '.join(map(str,a))
  def check(seq,prog="simultaneous"):
   (t/"targets.dat").write_text(''.join(fmt(k)+'\n'for k in sorted(seq)))
   ans=subprocess.run([str(t/prog),"targets.dat"],cwd=t,text=True,capture_output=True,check=True)
   live=pieces(parse(l)for l in ans.stdout.splitlines());assert live<=seq
   assert ans.stderr.startswith(f'{len(seq)} checked; {len(live)} survive; nodes ')
   return live,ans.stderr.strip()
  def checkfront():
   out=subprocess.check_output([str(t/"enumerate"),('3' if mode=='site' else '4'),str(k)],cwd=t,text=True);records=out.splitlines();mem=[parse(l) for l in records if l.startswith('C ')]
   hh=[tuple(map(int,l.split()[1:]))for l in records if l.startswith('H ')]
   ct=Counter(h for h,_ in mem);assert hh==[(h,ct[h])for h in range(163)] and len(records)==163+len(mem)
   assert len(mem)==len(set(mem)) and all(len(a)==k for _,a in mem);return set(mem)
  def partition(G,U):
   kept={}
   for h,a in sorted(U):
    if (h,a) in kept:continue
    orb={(h,tuple(sorted(q[i] for i in a)))for q in G[h]};assert orb<=U
    rep=min(orb)
    for k in orb:kept[k]=rep
   assert set(kept)==U;return kept
  K={(s,u,v):j for j,(s,u,v,p,n) in enumerate(S)};G=[]
  actions=[]
  for perm in pp:
   vv=[]
   for s,u,v,_,_ in S:
    a,b=perm[u],perm[v]
    if a>=8:a,b=b,a
    vv.append(K[keyperm(s,perm),a,b])
   assert sorted(vv)==list(range(80));actions.append(vv)
  for h in R:
   H=set(h);G.append([ac for ac,perm in zip(actions,pp)if {keyperm(k,perm)for k in H}==H])
  U=checkfront();singles={(h,(i,))for h,aa in U for i in aa}
  singmap=partition(G,singles);L,lsig=check(set(singmap.values()))
  Spos={key for key,rep in singmap.items()if rep in L}
  V={key for key in U if all((key[0],(i,))in Spos for i in key[1])};ctx=partition(G,V)
  print('front/singles/single-orbits/admitted-labelled:',len(U),len(singles),len(set(singmap.values())),len(Spos),flush=True)
  print(lsig,flush=True)
  print('joint labelled/orbits:',len(V),len(set(ctx.values())),flush=True)
  leaves,jstat=check(set(ctx.values()));print(jstat,flush=True)
  last,log=check(leaves,'edges');print(log,flush=True);assert not last
  print('all 163 hosts (weight 1820), '+('at most three light partners through one marked site'if mode=='site' else 'at most two light partners through one marked edge')+'; PASS',flush=True)
if __name__=='__main__':
 import sys
 for m in sys.argv[1:] or ['site','edge']:main(m)
