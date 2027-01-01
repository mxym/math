"""Reconstruct the whole 24-site signed attachment domain for the two four-arm all-red diagrams."""
from itertools import combinations,product,permutations
from pathlib import Path
import importlib.util,sys
def load(path):
 spec=importlib.util.spec_from_file_location('boards',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def coverage(book):
 H=range(14);X0=({0,1,9,13},{0,2,7,11},{1,2,8,12},{3,4,10,12},{5,6,8,10})
 A=lambda i,j:book.bb(i+1,j+1)
 Q=[frozenset((a,b,c,d))for (a,b),(c,d)in product(combinations(range(7),2),combinations(range(7,14),2))if all(A(i,j)for i,j in product((a,b),(c,d)))]
 packs={tuple(I)for I in combinations(range(21),4)if all(len(Q[i]&Q[j])<=1 for i,j in combinations(I,2))}
 allS=set();stats=[]
 for ids in ((3,0,1,2),(0,1,3,4)):
  S=[X0[j]for j in ids];orb=set()
  for a,b,e in permutations(range(1,8),3):
   g=[(a if i&1 else 0)^(b if i&2 else 0)^(e if i&4 else 0)for i in range(1,8)]
   if len(set(g))!=7:continue
   h=[next(t for t in range(1,8)if all(((t&gi).bit_count()-(j&i).bit_count())%2==0 for i,gi in enumerate(g,1)))for j in range(1,8)]
   for flip in (0,7):
    q=[(v+flip)%14 for v in ([u-1 for u in g]+[u+6 for u in h])]
    assert all(A(i,j)==A(q[i],q[j])for i,j in combinations(H,2))
    orb.add(tuple(sorted(Q.index(frozenset(q[x]for x in s))for s in S)))
  assert not(allS&orb);allS|=orb;stats.append(len(orb))
 assert len(Q)==21 and len(packs)==105 and allS==packs
 return stats

def charts(book,code,path):
 kind,word,ci=code.split(":");lab=(3,0,1,2)if kind=="p"else(0,1,3,4)
 vals={q:{"a":1,"b":-1,"c":2,"d":-2}[w]for q,w in zip(combinations(range(4),2),word)};assert len(word)==6
 I=range(4);P=list(combinations(I,2));H=range(14);H0=range(7);H1=range(7,14)
 X=[{0,1,9,13},{0,2,7,11},{1,2,8,12},{3,4,10,12},{5,6,8,10}]
 def A(i,j):return book.bb(i+1,j+1)
 def blinds(s):return [{a,b}for a,b in product(H0,H1)if not({a,b}&s)and all(not A(j,k) for j in(a,b)for k in s|{a,b})]
 X=[X[i]for i in lab]
 W=[];Bsign={}
 for x in X:
  v=blinds(x);assert len(v)==1;W+=v
 for i,j in permutations(I,2):
  phases={int(t>=7)for t in X[i]&(X[j]|W[j])};assert len(phases)==1;Bsign[i,j]=phases.pop()
 val=lambda i,j: vals[tuple(sorted((i,j)))];assert all(abs(val(i,j))==2 or val(i,j)==(1 if Bsign[i,j]==Bsign[j,i]else -1)for i,j in P)
 c=lab.index(int(ci));others=[j for j in I if j!=c];fixed={i-1 for i in book.f0}
 def gls():
  for a,b,e in permutations(range(1,8),3):
   g=[(a if i&1 else 0)^(b if i&2 else 0)^(e if i&4 else 0)for i in range(1,8)]
   if len(set(g))!=7:continue
   h=[next(t for t in range(1,8)if all(((t&gi).bit_count()-(j&i).bit_count())%2==0 for i,gi in enumerate(g,1)))for j in range(1,8)]
   yield [u-1 for u in g]+[u+6 for u in h]
 perm=next(q for q in gls()if {q[k]for k in fixed}==X[c]);assert all(A(i,j)==A(perm[i],perm[j])for i,j in combinations(H,2))
 banks=[]
 for j in others:
  v=val(c,j);old=[int(perm[i]>=7)if perm[i]in X[j]else 2 if perm[i]in W[j]else 3 for i in H];cand=[]
  if abs(v)==1:
   cs=[{i}for i in H if int(i>=7)==Bsign[c,j]]
  else:cs=[{i,j}for i,j in product(H0,H1)if A(i,j)]
  for ss in cs:
   ws=blinds(ss) if abs(v)==2 else combinations((set(H1 if Bsign[c,j]else H0)-ss),3)
   for ww in ws:
    private=[(int(i>=7)^(v<0))if i in ss else 2 if i in ww else 3 for i in H]; 
    if any(private[i]!=old[i]for i in fixed):continue
    row=old+[private[i-1]for i in book.xx]
    cand.append(tuple(sum(1<<i for i,s in enumerate(row)if s==t)for t in range(4)))
  banks.append(cand)
 def legal(g,R):
  if any((g[i]&b).bit_count()>n for t,q in enumerate(R)for i in range(24)if q>>i&1 for b,n in zip(R,book.cap[t])):return False
  return all(not(g[i]&g[j]&~R[1-t])for t in(0,1)for i,j in combinations(range(24),2)if R[t]>>i&1 and R[t]>>j&1)
 def join(i,j,r,s):
  v=val(i,j);p=book.pop(v,Bsign[i,j]if abs(v)==1 else 0)
  return all((x&y).bit_count()<=t for x,g in zip(r,p)for y,t in zip(s,g))
 if not hasattr(book,"prepared"):book.prepared=book.phys(book.central())
 _,boards,fields=book.prepared;assert len(boards)==576
 u=0;used=set();groups=0
 with open(path,'w')as out:
  def line(v):print(*v,file=out)
  line(t for r in book.cap for t in r);axes=[-1,c,*others]
  line(t for i,j in combinations(range(5),2)for p in [book.pop(4,0)if i==0 else book.pop(val(axes[i],axes[j]),Bsign[axes[i],axes[j]]if abs(val(axes[i],axes[j]))==1 else 0)]for row in p for t in row)
  for rn,g in enumerate(boards):
   tbl=[[r for r in rows if legal(g,r)]for rows in banks]
   if any(not w for w in tbl):continue
   tag=[sum(1<<perm[j]for j in H if g[k]>>j&1)for k in range(14,24)]
   sign=[int(x>7)for x in book.xx];assert len(set(zip(sign,tag)))==10
   q0=[perm.index(i)for i in H]+[14+i for i in sorted(range(10),key=lambda a:(sign[a],tag[a]))]
   def remap(x):return sum(1<<i for i,h in enumerate(q0)if x>>h&1)
   G=tuple(remap(g[j])for j in q0);locks=tuple(sum(1<<x for x,a in enumerate(q0)if row[a]==cl)for row in fields for cl in range(3))
   tbl0=[[tuple(remap(z)for z in r[:3])for r in U]for U in tbl]
   oks={(i,j):[[join(others[i],others[j],a,b)for b in tbl[j]]for a in tbl[i]]for i,j in combinations(range(3),2)}
   new=[]
   for indices in product(*(range(len(r))for r in tbl)):
    if not all(v[indices[i]][indices[j]]for (i,j),v in oks.items()):continue
    u+=1;m=tuple(t for i,k in enumerate(indices)for t in tbl0[i][k]);key=(G,locks,m)
    if key in used:continue
    used.add(key);new.append(m)
   if new:
    groups+=1;line((rn,len(new)));line(G);line(locks)
    for m in new:line(m)
  print('raw domains',code,groups,len(used),u,flush=True)
 return len(used)
if __name__=='__main__':charts(load(Path(sys.argv[1])/'boards.py'),sys.argv[2],Path(sys.argv[3]))
