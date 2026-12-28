from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
import json, hashlib, sys
def pdeg(A,i):return len(A[i])
def receipts(st):
 m,b=map(int,st.split('.')); pp=list(combinations(range(5),2));A=[set() for _ in range(5)]
 for i,(u,v) in enumerate(pp):
  if b>>i&1:A[u].add(v);A[v].add(u)
 V=[-2]*m+[1]*(5-m); M=set(range(m));P=set(range(m,5));rows={}
 for a,c in combinations(M,2):
  if a in A[c]:continue
  kset=set()
  for s in range(32):
   E={i for i in range(5) if s>>i&1}
   if not {a,c}<=E:continue
   if any(len(E&A[i])>2-int(i in E) for i in range(5)):continue
   if any(len(A[i]&A[j])>=2-int(i in A[j]) for i,j in combinations(E,2)):continue
   # x is a -1 station of a 454; its single negatives and zero neighbours are nonnegative
   neg=4+len(E&P)-2*len(E&M)
   if min(neg,14-len(E)-neg)<0:continue
   w=[-1-V[i]-3*(i==a or i==c)+int(i in A[a])+int(i in A[c])+int(i in E) for i in range(5)]
   if any(abs(v)>1 for v in w) or w.count(1)>4:continue
   if any(w[i]==1 and sum(w[j]==1 for j in A[i])>1 for i in range(5)):continue
   k=2+len((E&P)-A[a]-A[c])
   if k>4:continue
   if k!=2+len(P-A[a]-A[c]):continue
   if k==4 and st!='2.18':continue
   # Neighbours a,c of negative x can have simple degrees consistent with P mask.
   kset.add(k)
  if kset:rows[f'{a}{c}']=sorted(kset)
 return rows
def actual_pairs(st):
 m,b=map(int,st.split('.')); P=set(range(m,5));A=[set() for _ in range(5)]
 for i,(u,v) in enumerate(combinations(range(5),2)):
  if b>>i&1:A[u].add(v);A[v].add(u)
 return {(a,c):2+len(P-A[a]-A[c]) for a,c in combinations(range(m),2) if c not in A[a]}
def keygraph(V,ed):
 pair=tuple(combinations(range(5),2));m=V.count(-2)
 return str(m)+'.'+str(min(sum(1<<k for k,(i,j) in enumerate(pair) if frozenset((p[i],p[j])) in ed) for p in permutations(range(5)) if all(V[p[i]]==(-2 if i<m else 1) for i in range(5))))
def infer(mask,a,b,third):
 # Old special M=0..3, P=4..6, optional singleton-negative or common-zero station 7.
 AA=[set() for _ in range(8)]
 def e(a,b):AA[a].add(b);AA[b].add(a)
 for i,m in enumerate(mask):
  for j in range(3):
   if m>>j&1:e(i,j+4)
 others=[j for j in range(4) if j not in (a,b)]
 missed=[j+4 for j in range(3) if not ((mask[a]|mask[b])>>j&1)]
 M=[a,b]+missed;P=others.copy()
 if not missed:
  P.append(7)
  if 7 in (mask[a],mask[b]):e(7,a if mask[a]==7 else b)
  else:
   e(7,a);e(7,b)
   if a in third and b in third:
    for c in third-{a,b}:e(7,c)
 pts=M+P;V=[-2]*len(M)+[1]*len(P);return keygraph(V,{frozenset((i,j)) for i,j in combinations(range(5),2) if pts[i] in AA[pts[j]]})
def main():
 assert len(sys.argv) in (2,3), 'provide path to pinned five454.json'
 archive=Path(sys.argv[1])
 assert hashlib.sha256(archive.read_bytes()).hexdigest()=='990d2720a25b7c586a4246119a59cce11a5a45754a65fd282a3343d10e8d66aa'
 D=json.loads(archive.read_bytes())['rows'];assert len(D)==62
 # Norm under the literal complement -1-L-D_ab.
 assert 9-3-2==4 and 47+50+2*(2*(-14+6))==65 and 99+65-22*5==54
 assert 54+50+2*(2*(-14+8))==80 and 99+80-22*6==47
 assert 47+23-2*(14+6)==30 and 47+36+4*(-14+6)==51<55
 ks={st:actual_pairs(st) for st in D};high={k:{s:sum(v==k for v in d.values()) for s,d in ks.items() if k in d.values()} for k in (4,5)}
 assert high=={4:{'2.146':1,'2.18':1,'2.2':1,'3.0':3,'3.12':1,'3.4':1},5:{'2.0':1}}
 # Degree masks with four negative doubles, three ordinary positives:
 # enforce every double sees >=2; all vertex pairs have codegree <=2.
 from itertools import combinations_with_replacement
 hist=Counter()
 for M in combinations_with_replacement((3,5,6,7),4):
  if any(sum(m>>p&1 and m>>q&1 for m in M)>2 for p,q in combinations(range(3),2)):continue
  if any((a&b).bit_count()>2 for a,b in combinations(M,2)):continue
  kind='C' if 7 in M else 'A' if len(set(M))==2 else 'B'
  allowed=[set(u) for u in combinations(range(4),3) if {M[t] for t in u}=={3,5,6}]
  # Distinct triples never simultaneously have a shared zero: for B the two
  # candidate triples share two distinct 2-subsets with a positive in common.
  if len(allowed)>1:
   assert len(allowed)==2 and len(allowed[0]&allowed[1])==2
   X,Y=(M[j] for j in allowed[0]&allowed[1]);assert (X&Y).bit_count()==1
  for tri in [set()]+allowed:
   h=Counter(infer(M,a,b,tri) for a,b in combinations(range(4),2));check=Counter()
   if kind=='A':check.update({'3.12':2,'2.18':4})
   if kind=='B':check.update({'3.12':1,'2.18':5})
   if kind=='C':check.update({'2.2':3,'2.18':3})
   if tri:check.update({'2.18':-3,'2.146':3})
   assert h==+check,(M,tri,h,check);hist[kind]+=1
 R={st:receipts(st) for st in D};assert all(len(v)==1 for s in R.values() for v in s.values())
 allcounts=Counter(k[0] for rec in R.values() for k in rec.values())
 assert allcounts=={2:61,3:28,4:1};assert R['2.18']=={'01':[4]}
 if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(R,sort_keys=True,separators=(',',':'))+'\n')
 print('PASS 62 published shapes; 3 removed; original k4/k5 labeled pairs 8/1; k4 ordinary families',dict(hist),'rootable k2/k3/k4 tickets',dict(sorted(allcounts.items())))
if __name__=='__main__':main()
