from itertools import permutations,combinations
from collections import Counter
def dot(i,j):return (i&j).bit_count()%2
# points x=1, others=2,...,7; negative =1,...,7. Edges dot=1.
def make():
 auto=[]
 for a,b in permutations(range(2,8),2):
  M=lambda k: (1 if k&1 else 0)^(a if k&2 else 0)^(b if k&4 else 0)
  p=tuple(M(k)for k in range(8))
  if len(set(p))<8:continue
  n=tuple(next(h for h in range(8)if all(dot(i,k)==dot(p[i],h) for i in range(8))) for k in range(8));auto.append((p,n))
 assert len(auto)==24
 t=[];nn=[2,4,6]
 for P in combinations(range(2,8),3):
  for u in permutations(nn):
   assoc=tuple(zip(P,u))
   if assoc==min(tuple(sorted((p[i],n[j])for i,j in assoc))for p,n in auto):t.append(assoc)
 return t
def boards(l,r,pi,fn):
 # 0 common positive, 1..6 left private positive, 7..13 left negatives; +13 right.
 E=set()
 def ed(i,j):assert i!=j;E.add((min(i,j),max(i,j)))
 def pp(i,w):return 0 if i==1 else i-1+w
 def nn(j,w):return 6+j+w
 for i in range(1,8):
  for j in range(1,8):
   if dot(i,j):
    ed(pp(i,0),nn(j,0));ed(pp(i,13),nn(j,13))
 for i,j in enumerate(fn,1):ed(nn(i,0),nn(j,13))
 for i,j in enumerate(pi):
  p,n=l[i];q,u=r[j]
  ed(pp(p,0),pp(q,13));ed(pp(p,0),nn(u,13));ed(nn(n,0),pp(q,13))
 return sorted(E)

import json,hashlib
from pathlib import Path
from functools import lru_cache
X=range(27);pc=int.bit_count;pairs=list(combinations(X,2))
def vals(y,g,Q,base):
 return [3*((Q>>i)&1)-pc(g[i]&Q)-base[i] for i in X]
def native(g):
 y=[0]+[1]*6+[-1]*7+[-1]*6+[1]*7
 f=[1]*7+[-1]*7+[0]*13;h=[1]+[0]*13+[1]*6+[-1]*7
 marks=[(1<<i|1<<j,y[i])for i,j in pairs if y[i] and y[i]==y[j] and g[i]>>j&1];assert len(marks)==6
 fields=[]
 for Q,s in marks:
  Z=vals(y,g,Q,[s*v for v in y]);assert all(abs(z)<=1 for z in Z)
  # true marked Z may have additional positives outside f,g? outside y=0 => Z=-m_Q<=0, so all six positives named!
  pos=sum(1<<i for i in X if Z[i]==1);assert pc(pos)==6
  eds=[1<<i|1<<j for i,j in pairs if ((pos>>i)&(pos>>j)&(g[i]>>j))&1]
  assert Q in eds
  for E in eds:
   D=vals(y,g,E,Z);assert all(abs(z)<=1 for z in D) # condition true if edge isolated (all are matched)
   fields.append((E,Q,tuple(D),len(eds)))
  if len(eds)>=2:
   for E,F in combinations(eds,2):
    Q2=E|F;zz=vals(y,g,Q2,Z)
    if max(map(abs,zz))>1:return None
 return y,marks,fields
def system(g):
 res=native(g)
 if res is None:return None
 y,marks,fields=res
 av=[2-(g[i]>>j&1)-pc(g[i]&g[j]) for i,j in pairs];assert min(av)>=0
 sat=[0]*27
 for (i,j),v in zip(pairs,av):
  if v==0:sat[i]|=1<<j;sat[j]|=1<<i
 def cols():
  def get(k):return [0]+[(1<<p)|(1<<n)for p in ([0]+list(range(1+k,7+k))) for n in range(7+k,14+k)]
  for l in get(0):
   for r in get(13):
    if (l^r)&1:continue
    m=l|r;rows=[i for i in X if m>>i&1]
    if any(sat[i]&m for i in rows):continue
    if any(pc(x&m)>2-((m>>i)&1)for i,x in enumerate(g)):continue
    ok=True
    for E,Q,D,_ in fields:
     val=pc(m&Q)-pc(m&E)
     if abs(val)>1:ok=False;break
     same=[i for i in rows if D[i]==val!=0]
     if len(same)>1 or any(any(D[i]==D[j] for j in X if g[i]>>j&1)for i in same):ok=False;break
     if any(D[i]==D[j]!=0 and val!=-D[i] and g[i]>>j&1 for i,j in combinations(rows,2)):ok=False;break
    if ok:yield m
 M=list(cols());R=[(tuple([-1]),72)]
 R.extend(((i,),14-pc(ng))for i,ng in enumerate(g))
 R.extend(((i,j),v)for(i,j),v in zip(pairs,av) if v)
 A=[[1 if seq==(-1,) else int(all((m>>i)&1 for i in seq))for (seq,w)in R]for m in M]
 return R,A,M

def census():
 types=make();assert len(types)==9
 c=[0,0,0];sing=Counter()
 for l in range(9):
  for r in range(l,9):
   for pi in permutations(range(3)):
    # build all fixed edges without the unknown negative-to-negative permutation
    g=[0]*27;left=[];right=[]
    for q,k in enumerate(pi):
     ap,an=types[l][q];bp,bn=types[r][k]
     left.append((ap-1,bn+19));right.append((an+6,bp+12))
    ee=boards(types[l],types[r],pi,())
    for a,b in ee:g[a]|=1<<b;g[b]|=1<<a
    y=[0]+[1]*6+[-1]*7+[-1]*6+[1]*7
    mm=left+right;op=[((g[a]&g[b]),y[a])for a,b in mm]
    for fn0 in permutations(range(7)):
     c[0]+=1;iv=[0]*7
     for i,j in enumerate(fn0):iv[j]=i
     for (a,b),(cm,sg) in zip(mm,op):
      add=(g[a]&(1<<(7+iv[b-20]))) if a<=6 else (g[b]&(1<<(20+fn0[a-7])))
      hit=cm|add
      if pc(hit)!=1 or y[hit.bit_length()-1]!=-sg:break
     else:
      c[1]+=1;gg=g.copy()
      for i,j in enumerate(fn0):gg[7+i]|=1<<(20+j);gg[20+j]|=1<<(7+i)
      if any(pc(gg[i]&gg[j])>2-(gg[i]>>j&1) for i,j in pairs):continue
      idx=c[2];c[2]+=1
      y,marks,fields=native(gg)
      h=tuple(sorted(sum(q==Q for e,q,d,j in fields)for Q,v in marks));sing[h]+=1
      if sum(h)>6:yield idx,gg
 assert c==[1360800,34446,1100] and sing=={(1,)*6:1092,(1,1,1,1,2,2):8}
 print('labelled domain',c,'payable-edge degrees',dict(sing))
def main():
 P=Path(__file__).resolve().parent;pr=dict(json.loads((P/'prices.json').read_text()));ms=0;gaps=[]
 for idx,g in census():
  r,c,m=system(g);cert=pr.pop(idx)
  assert len({j for j,z in cert})==len(cert) and all(0<=j<len(r) and type(z) is int for j,z in cert)
  dot=lambda row:sum(z*row[j]for j,z in cert)
  goal=dot([b for key,b in r]);assert goal<0 and min(map(dot,c))>=0
  ms+=len(m);gaps.append(-goal)
  print('exception',idx,len(m),-goal)
 assert not pr and len(gaps)==8
 print('all exterior integer prices PASS',ms,'minimum',min(gaps))
if __name__=='__main__':main()
